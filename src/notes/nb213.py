# Batch 210: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET54184', 'A Female Musician Charms an Antelope', 'A woman plays a stringed instrument beside a white tower while an antelope turns to listen on a bright yellow hillside.\nPainted in Kota, Rajasthan, around 1825, the page pictures a musical mood as a scene. Lively trees and drifting clouds surround the quiet moment of enchantment. Every detail repays patient looking.', [
    sp(0.645, 0.692, 0.08, 'Musician', 'Seated at the foot of the tower, she cradles her instrument and plays.'),
    sp(0.431, 0.689, 0.08, 'Antelope', 'The graceful animal pauses with its head turned toward the sound.'),
    sp(0.693, 0.188, 0.07, 'Rooftop figures', 'Two people watch from the top of the whitewashed building.'),
], ['Metropolitan Museum of Art: A Female Musician Charms an Antelope', 'https://www.metmuseum.org/art/collection/search/54184'])
A('MET38044', 'Maharaja Sardar Singh of Bikaner', 'A ruler with a magnificent white moustache faces us squarely, holding a black shield between striped curtains.\nThe painter Chotu made this likeness at Bikaner in the 1860s. Its flat colour, strict symmetry and careful jewellery give the sitter a commanding presence. Small touches give it lasting charm. The longer one looks, the more appears.', [
    sp(0.484, 0.397, 0.08, 'Face', 'A broad white moustache and direct gaze dominate the portrait.'),
    sp(0.484, 0.219, 0.08, 'Turban', 'Red and gold cloth is crowned with a jewelled ornament.'),
    sp(0.499, 0.835, 0.09, 'Shield', 'Both hands rest on the dark round shield with its metal bosses.'),
], ['Metropolitan Museum of Art: Maharaja Sardar Singh of Bikaner', 'https://www.metmuseum.org/art/collection/search/38044'])
A('MET54744', 'Fishes', 'Three fish glide through pale water that ripples in long soft bands.\nSeki Shuko painted this album leaf on silk around 1890. By leaving most of the surface nearly bare, he suggests depth and movement with only a few washes of grey. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.455, 0.624, 0.09, 'Large fish', 'The speckled swimmer noses upward with a round dark eye.'),
    sp(0.347, 0.411, 0.07, 'Small fish', 'Two slim companions cross the current above it in this painted scene.'),
    sp(0.846, 0.332, 0.07, "Painter's mark", "The artist's characters and red seals stand at the upper right."),
], ['Metropolitan Museum of Art: Fishes', 'https://www.metmuseum.org/art/collection/search/54744'])
A('MET49160', 'Chrysanthemums', 'Orange and lilac chrysanthemums rise beside columns of fine calligraphy.\nThe Chinese painter of this album leaf is unidentified. Autumn chrysanthemums were admired for blooming in the cold, and the poem and flowers are arranged to be enjoyed together. Every detail repays patient looking. It is a picture to linger over.', [
    sp(0.661, 0.163, 0.08, 'Golden bloom', 'Tightly curled petals form a full head at the top.'),
    sp(0.753, 0.548, 0.09, 'Lilac bloom', 'A broad pale purple flower opens above dark leaves on the painted surface.'),
    sp(0.285, 0.504, 0.09, 'Calligraphy', 'Brushed characters run down the left in even columns within the whole picture.'),
], ['Metropolitan Museum of Art: Chrysanthemums', 'https://www.metmuseum.org/art/collection/search/49160'])
A('MET37960', 'Hanuman Bearing the Mountaintop with Healing Herbs', 'The monkey hero Hanuman strides forward with a mountain peak in one hand and a banner in the other.\nHis enormous tail coils around him, filled with countless tiny figures. Painted in Rajasthan around 1800, it recalls his flight to bring healing herbs in the Ramayana. Small touches give it lasting charm.', [
    sp(0.462, 0.49, 0.08, 'Hanuman', 'Crowned and golden, he lunges ahead in red shorts in this painted scene.'),
    sp(0.393, 0.376, 0.07, 'Mountain', 'He carries the whole peak rather than search for the right plant.'),
    sp(0.497, 0.094, 0.07, 'Coiling tail', 'Rows of tiny figures fill the great loop that frames him.'),
], ['Metropolitan Museum of Art: Hanuman Bearing the Mountaintop with Healing Herbs', 'https://www.metmuseum.org/art/collection/search/37960'])
A('MET39486', 'Panel from a Ritual Crown Depicting Vairocana', 'A serene crowned Buddha sits on an ornate throne within a pointed panel.\nMade in Tibet around 1300, this was one of the leaves of a crown worn in Buddhist ceremonies. Vairocana, a cosmic Buddha, joins his hands before the chest in a teaching gesture. Its quiet design holds the eye.', [
    sp(0.5, 0.449, 0.09, 'Vairocana', 'The pale figure holds both hands together at the heart.'),
    sp(0.5, 0.188, 0.06, 'Peak of the panel', 'A small emblem sits in the arched tip above the halo.'),
    sp(0.5, 0.751, 0.09, 'Throne', 'Banded mouldings and small figures support the seated Buddha on the painted surface.'),
], ['Metropolitan Museum of Art: Panel from a Ritual Crown Depicting Vairocana', 'https://www.metmuseum.org/art/collection/search/39486'])
A('MET37911', 'Kama Aims His Bow at Radha', 'Krishna waits in a leafy arbour while a companion approaches and Radha sits on a terrace.\nThe page comes from a Mewar series of about 1695 illustrating the Gita Govinda. The love god crouches among the trees with his bow, turning longing into a visible force. Every detail repays patient looking.', [
    sp(0.193, 0.675, 0.08, 'Krishna', 'The blue god sits under an arch of green and speaks.'),
    sp(0.661, 0.46, 0.07, 'Love god', 'A small archer draws his bow from high among the leaves.'),
    sp(0.793, 0.66, 0.08, 'Terrace', 'Radha sits with a companion beneath a flat canopy within the whole picture.'),
], ['Metropolitan Museum of Art: Kama Aims His Bow at Radha', 'https://www.metmuseum.org/art/collection/search/37911'])
A('MET57200', 'Birds and Jutting Rocks', "Two small reddish birds dart past rugged golden rocks against a dark silver ground.\nShibata Zeshin was Japan's great master of lacquer, which he also used to paint pictures. The textured surface and sharp shapes make the little birds seem to fly through mist. Small touches give it lasting charm.", [
    sp(0.665, 0.605, 0.06, 'Upper bird', 'It tilts with wings spread as it turns in the air.'),
    sp(0.471, 0.814, 0.06, 'Lower bird', 'A second bird plunges toward the bottom of the leaf.'),
    sp(0.263, 0.313, 0.09, 'Jutting rocks', 'Jagged golden forms push in from the left edge in this painted scene.'),
], ['Metropolitan Museum of Art: Birds and Jutting Rocks', 'https://www.metmuseum.org/art/collection/search/57200'])
A('MET57187', 'Stack of Rice and Dragonflies', 'Sheaves of harvested rice hang to dry beside a field of stubble as dragonflies hover.\nShibata Zeshin made this leaf in 1882 using lacquer. Warm browns and golds capture the dry straw of autumn, while wooden rattles hang on cords to scare away birds. Its quiet design holds the eye.', [
    sp(0.705, 0.522, 0.1, 'Drying rice', 'Thick golden bundles are draped over the wooden frame on the painted surface.'),
    sp(0.756, 0.261, 0.07, 'Dragonflies', 'Delicate wings and thin bodies dart around the bare branch.'),
    sp(0.364, 0.574, 0.08, 'Bird rattles', 'Small boards strung on cords would clatter in the wind.'),
], ['Metropolitan Museum of Art: Stack of Rice and Dragonflies', 'https://www.metmuseum.org/art/collection/search/57187'])
A('MET57194', 'Butterflies', "Butterflies of many patterns drift diagonally across a plain warm ground.\nShibata Zeshin painted this leaf in lacquer in 1881, late in his long life. Glossy blacks, fine veining and touches of gold show a craftsman's delight in how each wing is made. Every detail repays patient looking. It is a picture to linger over.", [
    sp(0.664, 0.190, 0.09, 'Swallowtail', 'The largest wings spread in dark olive and black within the whole picture.'),
    sp(0.487, 0.601, 0.09, 'Patterned wings', 'Eye like spots and bands decorate the butterfly in the middle.'),
    sp(0.457, 0.812, 0.08, 'White butterfly', 'Pale wings are traced with thin dark veins in this painted scene.'),
], ['Metropolitan Museum of Art: Butterflies', 'https://www.metmuseum.org/art/collection/search/57194'])
A('MET54737', 'Visiting a Friend', 'A small figure in blue walks toward a house among trees, with misty peaks beyond.\nSeki Shuko painted this landscape on silk in 1892. The theme of a scholar going to call on a friend had a long history, and soft washes make the journey feel unhurried. Small touches give it lasting charm.', [
    sp(0.449, 0.198, 0.1, 'Peaks', 'Grey mountains rise from bands of drifting cloud on the painted surface.'),
    sp(0.272, 0.668, 0.08, 'House', 'Roofed rooms nestle among dark trees above the stream within the whole picture.'),
    sp(0.503, 0.897, 0.05, 'Traveller', 'A tiny walker climbs the path toward the dwelling in this painted scene.'),
], ['Metropolitan Museum of Art: Visiting a Friend', 'https://www.metmuseum.org/art/collection/search/54737'])
A('MET54741', 'Bottom of the Sea with Crayfish', 'A long bodied crustacean and a round fish move through softly striped water.\nSeki Shuko painted this album leaf around 1890. Pale tints and flowing lines evoke the quiet floor of the sea, where sparse weeds bend in the current. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.377, 0.605, 0.09, 'Crayfish', 'Its jointed body and long feelers are drawn with fine care.'),
    sp(0.628, 0.386, 0.08, 'Fish', 'A plump swimmer tips downward from above on the painted surface.'),
    sp(0.572, 0.741, 0.06, "Painter's mark", 'Columns of characters and seals sit at the lower right.'),
], ['Metropolitan Museum of Art: Bottom of the Sea with Crayfish', 'https://www.metmuseum.org/art/collection/search/54741'])
A('MET37860', 'Bangali Ragini', 'Women gather on a palace terrace beneath lines of Hindi verse.\nThe page was painted at Amber in Rajasthan in 1709 for a series that gave each musical mode a picture and a poem. Bright walls, niches and clipped trees form a neat and jewel like setting. Every detail repays patient looking.', [
    sp(0.552, 0.626, 0.08, 'Seated lady', 'She rests against a cushion while a companion sits opposite.'),
    sp(0.522, 0.198, 0.09, 'Verse', 'Black script describes the mood that the picture illustrates within the whole picture.'),
    sp(0.246, 0.501, 0.08, 'Painted wall', 'Yellow lattice and a red doorway brighten the left side.'),
], ['Metropolitan Museum of Art: Bangali Ragini', 'https://www.metmuseum.org/art/collection/search/37860'])
A('MET37926', 'Priests before Shri Nathji', 'Priests wave fans before a dark image of Krishna dressed in rich ornament.\nPainted at Kota around 1820, the page shows worship of Shri Nathji, the form of Krishna who lifts a hill. Below, a second shrine with a swinging cradle is attended by more devotees. Small touches give it lasting charm.', [
    sp(0.51, 0.282, 0.09, 'Shri Nathji', 'The deity raises one arm and wears garlands and jewels.'),
    sp(0.815, 0.334, 0.08, 'Attendant priest', 'He stands in white and holds up a ceremonial whisk.'),
    sp(0.484, 0.772, 0.09, 'Small shrine', 'A decorated frame holds a tiny image for the lower ceremony.'),
], ['Metropolitan Museum of Art: Priests before Shri Nathji', 'https://www.metmuseum.org/art/collection/search/37926'])
A('MET57206', "Flower Baskets and Farmer's Hat", 'Two woven baskets heaped with stems and a straw hat lie against a dark metallic ground.\nShibata Zeshin painted this leaf in lacquer around the 1880s. A red pole links the objects, and their warm colours glow against the speckled background. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.774, 0.459, 0.09, 'Upper basket', 'Red plumes of cut stems spill from the woven rim.'),
    sp(0.581, 0.605, 0.07, "Farmer's hat", 'A round straw hat is tied with a dark cord.'),
    sp(0.207, 0.741, 0.08, 'Lower basket', 'A second load balances the design at the bottom left.'),
], ["Metropolitan Museum of Art: Flower Baskets and Farmer's Hat", 'https://www.metmuseum.org/art/collection/search/57206'])
A('MET57223', 'Worm on a Green Leaved Plant', 'A caterpillar crawls among broad dark green leaves and thin dry grass.\nShibata Zeshin used thick lacquer to give the foliage a deep gloss. The small creature, easy to miss at first, rewards a close look at this quiet corner of the garden. Every detail repays patient looking. It is a picture to linger over.', [
    sp(0.33, 0.668, 0.1, 'Broad leaf', 'A great round leaf with fine veins fills the lower left.'),
    sp(0.660, 0.686, 0.07, 'Caterpillar', 'Its ringed body curls along the edge of the plant.'),
    sp(0.593, 0.271, 0.09, 'Upturned leaf', 'A second leaf rises like a little umbrella on its stalk.'),
], ['Metropolitan Museum of Art: Worm on a Green Leaved Plant', 'https://www.metmuseum.org/art/collection/search/57223'])
A('MET54699', 'Ducks in the Rushes', 'Mallards take to the air and settle among broken reeds.\nWatanabe Seitei painted this album leaf around 1887, combining loose ink wash with close observation of feathers. The crossing stems and beating wings give the scene a sense of sudden movement. Small touches give it lasting charm. The longer one looks, the more appears.', [
    sp(0.258, 0.47, 0.08, 'Flying drake', 'A green headed bird spreads its grey wings wide in this painted scene.'),
    sp(0.692, 0.762, 0.09, 'Landing bird', 'Its companion folds a blue patched wing near the water.'),
    sp(0.679, 0.146, 0.08, 'Reeds', 'Dark bent stems slash across the pale sky on the painted surface.'),
], ['Metropolitan Museum of Art: Ducks in the Rushes', 'https://www.metmuseum.org/art/collection/search/54699'])
A('MET37937', 'Three Polo Players', 'Three riders canter across a brilliant orange field framed by a border of flowers.\nPainted at Bikaner in Rajasthan, probably in the early seventeenth century, the page celebrates a game loved by Indian and Persian courts. The horses differ in colour and stride. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.458, 0.517, 0.08, 'Middle rider', 'A player on a brown horse turns in the saddle.'),
    sp(0.224, 0.48, 0.08, 'Blue horse', 'The rider at the left holds his mount in check.'),
    sp(0.61, 0.155, 0.06, 'Flower border', 'Blossoms and winding leaves surround the central panel within the whole picture.'),
], ['Metropolitan Museum of Art: Three Polo Players', 'https://www.metmuseum.org/art/collection/search/37937'])
A('MET61722', 'Initiation Card of Samantabhadra', 'A deep blue Buddha sits in meditation within bands of rainbow colour.\nThis small Tibetan card of the early fifteenth century was used in initiation ritual. It shows Samantabhadra, a figure standing for original awareness, with the hands resting calmly in the lap. Every detail repays patient looking. It is a picture to linger over.', [
    sp(0.503, 0.417, 0.1, 'Blue Buddha', 'The unclothed colour of the sky stands for boundless awareness.'),
    sp(0.503, 0.188, 0.08, 'Halo', 'Rings of green and red surround the crowned head in this painted scene.'),
    sp(0.494, 0.803, 0.09, 'Lotus throne', 'Coloured petals and mouldings support the seated figure on the painted surface.'),
], ['Metropolitan Museum of Art: Initiation Card of Samantabhadra', 'https://www.metmuseum.org/art/collection/search/61722'])
A('MET38016', 'Maharaja Sidh Sen Receiving an Embassy', "A large ruler and his guest sit on a patterned carpet beneath a leafy tree.\nThis Mandi painting of about 1710 records a courtly meeting, with horsemen and attendants below. The maharaja's great size in the picture marks his importance. Small touches give it lasting charm. The longer one looks, the more appears.", [
    sp(0.215, 0.340, 0.09, 'Maharaja', 'Dressed in white, he leans forward holding a red sword.'),
    sp(0.538, 0.113, 0.1, 'Tree', 'A dense canopy of leaves shades the gathering within the whole picture.'),
    sp(0.347, 0.792, 0.09, 'Horsemen', 'Riders and grooms wait in the lower band in this painted scene.'),
], ['Metropolitan Museum of Art: Maharaja Sidh Sen Receiving an Embassy', 'https://www.metmuseum.org/art/collection/search/38016'])
A('MET78194', 'White Tara and Green Tara', 'Two forms of the goddess Tara sit side by side on lotus thrones.\nThis painting from Guge in western Tibet dates to the second half of the fifteenth century. Small Buddhas and teachers line the top, while twining stems fill the space below. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.217, 0.334, 0.09, 'White Tara', 'The goddess at the left is golden pale and serene.'),
    sp(0.743, 0.334, 0.09, 'Green Tara', 'Her green companion reaches out one leg, ready to help.'),
    sp(0.457, 0.877, 0.1, 'Lotus stems', 'Curling vines and blossoms rise beneath the thrones on the painted surface.'),
], ['Metropolitan Museum of Art: White Tara and Green Tara', 'https://www.metmuseum.org/art/collection/search/78194'])
A('MET37958', 'The Creation of Durga', 'The goddess Durga appears on a lotus between two groups of gods on a pale green hill.\nThe page from Guler in the Punjab Hills was painted around 1810 for the Markandeya Purana. The gods have given her their weapons, and a lion waits to carry her. Every detail repays patient looking.', [
    sp(0.464, 0.446, 0.08, 'Durga', 'Many armed and crowned, she holds a trident among other gifts.'),
    sp(0.431, 0.743, 0.08, 'Lion', 'Her mount sits quietly on the grass below within the whole picture.'),
    sp(0.163, 0.689, 0.09, 'Gods', 'A crowd of crowned figures joins hands in reverence in this painted scene.'),
], ['Metropolitan Museum of Art: The Creation of Durga', 'https://www.metmuseum.org/art/collection/search/37958'])
A('MET54714', 'Fishes Swimming', 'Slender fish slip past wooden posts in swirling grey water.\nSeki Shuko dated this album leaf to the summer of 1891. The circling washes suggest ripples and depth, and the fish appear and fade as they would when seen from a bank. Small touches give it lasting charm. The longer one looks, the more appears.', [
    sp(0.343, 0.377, 0.08, 'Upper fish', 'Faint shapes drift toward the left through the current on the painted surface.'),
    sp(0.598, 0.747, 0.09, 'Lower fish', 'A nearer swimmer shows its scales and pointed head within the whole picture.'),
    sp(0.861, 0.433, 0.08, 'Inscription', 'The date, the name and red seals run down the right.'),
], ['Metropolitan Museum of Art: Fishes Swimming', 'https://www.metmuseum.org/art/collection/search/54714'])
A('MET37873', 'Lady Musician Playing a Sitar', 'A woman tunes or plays a long necked instrument as she sits against a great yellow cushion.\nPainted at Kota around 1800, the page sets her on a flowered cloth below a wide field of turquoise. The clean design makes the music feel like the only thing happening. Its quiet design holds the eye.', [
    sp(0.411, 0.547, 0.08, 'Musician', 'She lifts her face and supports the instrument against her shoulder.'),
    sp(0.58, 0.445, 0.06, 'Sitar', 'The slender neck with its pegs angles up to the right.'),
    sp(0.735, 0.755, 0.07, 'Vessels', 'Small containers rest on the patterned floor beside her in this painted scene.'),
], ['Metropolitan Museum of Art: Lady Musician Playing a Sitar', 'https://www.metmuseum.org/art/collection/search/37873'])
A('MET49461', 'Bird on a Rock by a Flowering Branch', 'A long tailed bird perches on a rock among pale pink blossoms on a folding fan.\nRen Xun, one of the painters who made Shanghai a centre of art, dated this fan to 1879. Crisp outlines and light colour fill the curved field with ease. Every detail repays patient looking.', [
    sp(0.417, 0.336, 0.07, 'Bird', 'It bends its head with the long tail hanging below.'),
    sp(0.58, 0.462, 0.08, 'Open flowers', 'Soft pink flowers open across the middle of the fan.'),
    sp(0.305, 0.713, 0.07, 'Rock', 'A grey stone gives the bird its resting place on the painted surface.'),
], ['Metropolitan Museum of Art: Bird on a Rock by a Flowering Branch', 'https://www.metmuseum.org/art/collection/search/49461'])
A('MET36039', 'Horse and Willow Tree', 'A dark horse lowers its head to graze beneath trailing willow branches.\nThe unidentified Chinese painter, perhaps of the early fifteenth century, sets the animal against plain silk. White hooves and a soft mane stand out in a study of complete calm. Small touches give it lasting charm. The longer one looks, the more appears.', [
    sp(0.773, 0.73, 0.07, 'Lowered head', 'The horse nuzzles the ground beside the trunk within the whole picture.'),
    sp(0.375, 0.553, 0.1, 'Glossy back', 'Smooth dark washes model the rounded body in this painted scene.'),
    sp(0.797, 0.167, 0.09, 'Willow', 'Thin leafy strands hang down from above on the painted surface.'),
], ['Metropolitan Museum of Art: Horse and Willow Tree', 'https://www.metmuseum.org/art/collection/search/36039'])
A('MET54634', 'Monkey Hanging from Grapevines', 'A monkey swings from a tangle of grapevines, its pink face turned aside.\nKawanabe Kyosai painted this album leaf around 1887. Wet grey ink gives the fur its softness, while quick strokes make the leaves and tendrils seem to sway with the weight. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.176, 0.407, 0.07, 'Face', 'A bright eyed pink face peers out to the left.'),
    sp(0.516, 0.198, 0.07, 'Gripping hands', 'Long fingers hold fast to the vine above within the whole picture.'),
    sp(0.304, 0.699, 0.08, 'Grapes', 'Clusters of fruit dangle among jagged leaves in this painted scene.'),
], ['Metropolitan Museum of Art: Monkey Hanging from Grapevines', 'https://www.metmuseum.org/art/collection/search/54634'])
A('MET54735', 'Jumping Fish', 'A broad flat fish leaps clear of the waves into empty grey air.\nWatanabe Seitei painted this album leaf around 1887. Seen from beneath, the body hangs for an instant above the foam, a lively moment caught with very little ink. Every detail repays patient looking. It is a picture to linger over.', [
    sp(0.411, 0.188, 0.09, 'Leaping fish', 'Its wide body twists as it rises from the sea.'),
    sp(0.466, 0.73, 0.1, 'Waves', 'Rolling washes and spray mark where it broke the surface.'),
    sp(0.822, 0.755, 0.04, "Painter's mark", 'A short signature with a red seal sits at the right.'),
], ['Metropolitan Museum of Art: Jumping Fish', 'https://www.metmuseum.org/art/collection/search/54735'])
A('MET51415', 'Mountain Retreat', 'Tall pinnacles tower over a small pavilion where a person sits indoors.\nThis Chinese scroll of the mid sixteenth century is by an unidentified painter. Snowy rocks and bare trees create a cold, remote world, and travellers on the path suggest visitors on their way. Small touches give it lasting charm.', [
    sp(0.486, 0.203, 0.1, 'Peaks', 'Steep pillars of rock rise toward the top on the painted surface.'),
    sp(0.687, 0.671, 0.07, 'Pavilion', 'A raised hall shelters its quiet occupant within the whole picture.'),
    sp(0.212, 0.885, 0.06, 'Travellers', 'Small figures make their way along the lower path in this painted scene.'),
], ['Metropolitan Museum of Art: Mountain Retreat', 'https://www.metmuseum.org/art/collection/search/51415'])
A('MET37940', 'Ragini Asavari', 'A woman stands among slender trees and holds up an offering as snakes coil around the trunks.\nThe page was painted at Mankot in the Punjab Hills around 1700. Its plain brown ground and strong red border make the figure and foliage stand out with great clarity. Its quiet design holds the eye.', [
    sp(0.497, 0.511, 0.08, 'Woman', 'In a red and white skirt, she raises a small flower.'),
    sp(0.246, 0.282, 0.1, 'Round tree', 'Layered leaves form a dense dark disc on the painted surface.'),
    sp(0.317, 0.595, 0.06, 'Snake', 'A blue serpent winds up the pale trunk within the whole picture.'),
], ['Metropolitan Museum of Art: Ragini Asavari', 'https://www.metmuseum.org/art/collection/search/37940'])
A('MET50939', 'Vasant Ragini', 'A crowned prince dances among women playing instruments beneath dark blossoming trees.\nPainted at Amber in the early seventeenth century, the page pictures the musical mode of spring. A drum, cymbals and swaying figures fill the clearing with celebration. Every detail repays patient looking. It is a picture to linger over.', [
    sp(0.499, 0.553, 0.08, 'Dancing prince', 'He wears a fan of peacock feathers around the waist.'),
    sp(0.249, 0.71, 0.08, 'Musicians', 'Women on the left keep time and offer vessels in this painted scene.'),
    sp(0.499, 0.209, 0.11, 'Blossoming trees', 'Dark crowns dotted with red flowers ring the scene on the painted surface.'),
], ['Metropolitan Museum of Art: Vasant Ragini', 'https://www.metmuseum.org/art/collection/search/50939'])
A('MET73148', 'Andhrayaki Ragini', 'A woman lies on a white bed while two others sit below a sky of coiling clouds.\nThis page from Bilaspur, about 1710, belongs to a series of musical modes. The rolling monsoon clouds set against the neat architecture suggest longing during the rains. Small touches give it lasting charm.', [
    sp(0.28, 0.25, 0.11, 'Storm clouds', 'Blue and white curls crowd the sky like waves within the whole picture.'),
    sp(0.659, 0.72, 0.08, 'Resting woman', 'She reclines in red on the white cushioned bed in this painted scene.'),
    sp(0.547, 0.282, 0.06, 'Dome', 'A small white cupola crowns the pavilion on the painted surface.'),
], ['Metropolitan Museum of Art: Andhrayaki Ragini', 'https://www.metmuseum.org/art/collection/search/73148'])
A('MET54675', 'Bird Catching Fish Among Reeds', 'A kingfisher hovers over still water with a small catch, framed by thin reeds.\nWatanabe Seitei painted this album leaf around 1887. The single patch of blue and orange stands out vividly against layers of grey stems that fade into mist. Its quiet design holds the eye. Nothing in it feels hurried.', [
    sp(0.377, 0.563, 0.08, 'Kingfisher', 'Wings beating, it holds its place just above the water.'),
    sp(0.167, 0.25, 0.08, 'Reeds', 'Sharp dark blades cross at the upper left within the whole picture.'),
    sp(0.673, 0.814, 0.08, 'Still water', 'Faint horizontal strokes are enough to suggest the pool in this painted scene.'),
], ['Metropolitan Museum of Art: Bird Catching Fish Among Reeds', 'https://www.metmuseum.org/art/collection/search/54675'])
A('MET54621', 'Crow on a Branch', 'A black crow leans forward from a gnarled trunk and opens its beak to call.\nKawanabe Kyosai was celebrated for his crows. In this leaf of about 1887, dense ink for the bird plays against pale washes of bark and slender bamboo leaves. Every detail repays patient looking. It is a picture to linger over.', [
    sp(0.488, 0.668, 0.1, 'Calling crow', 'The whole body stretches forward with the beak agape on the painted surface.'),
    sp(0.438, 0.136, 0.09, 'Bamboo leaves', 'Narrow leaves hang lightly from the upper stems within the whole picture.'),
    sp(0.918, 0.71, 0.05, 'Red seal', 'A square seal and signature glow at the right in this painted scene.'),
], ['Metropolitan Museum of Art: Crow on a Branch', 'https://www.metmuseum.org/art/collection/search/54621'])

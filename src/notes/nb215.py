# Batch 215: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET73300', 'Sakya Pandita', 'A great Tibetan scholar in red and orange robes sits enthroned amid green mountains, blossoms and bright skies.\nThis eighteenth century painting from eastern Tibet honours Sakya Pandita, who lived centuries earlier. Smaller teachers float around him and a fierce blue protector blazes below, so that the landscape becomes a map of a whole spiritual tradition.', [
    sp(0.515, 0.407, 0.08, 'Scholar', 'He sits calmly with hands raised in a gesture of teaching.'),
    sp(0.464, 0.835, 0.09, 'Protector', 'A dark blue guardian stands within a ring of red flames.'),
    sp(0.174, 0.157, 0.07, 'Teacher', 'One of the small figures sits on a throne of cloud.'),
], ['Metropolitan Museum of Art: Sakya Pandita', 'https://www.metmuseum.org/art/collection/search/73300'])
A('MET54739', 'Goldfish', 'Red and white goldfish drift with flowing tails through water suggested only by a few strands of weed.\nWatanabe Seitei painted this album leaf around 1887. Colour is allowed to bleed softly into damp silk, giving the fish a sense of weightlessness, while the large empty spaces become clear and quiet water around them.', [
    sp(0.599, 0.685, 0.09, 'Large goldfish', 'Its broad red tail spreads like a fan of thin gauze.'),
    sp(0.357, 0.404, 0.09, 'Pale goldfish', 'A fainter fish swims higher up, half lost in the water.'),
    sp(0.820, 0.790, 0.06, 'Signature seal', 'The brushed name and red seal sit near the right edge.'),
], ['Metropolitan Museum of Art: Goldfish', 'https://www.metmuseum.org/art/collection/search/54739'])
A('MET75162', 'A Bird on a Fan', 'A single black and white bird perches lightly on a pale fan shape laid against a field of speckled gold.\nShibata Zeshin painted this album leaf in the late nineteenth century. With very little drawing he gives the bird weight and alertness, and the generous bare paper around it shows his gift for elegant restraint.', [
    sp(0.641, 0.354, 0.07, 'Bird', 'The small bird stands in profile with its dark wings folded.'),
    sp(0.764, 0.547, 0.06, 'Red seals', "The painter's mark sits just below and right of the bird."),
    sp(0.233, 0.238, 0.09, 'Gold border', 'Fine flecks of gold surround the outline of the fan.'),
], ['Metropolitan Museum of Art: A Bird on a Fan', 'https://www.metmuseum.org/art/collection/search/75162'])
A('MET51678', 'Flower Study', 'Clusters of small red flowers and broad green leaves reach into a rounded fan of warm brown silk.\nThe Chinese painter of this work is unidentified. The plant is placed low and to one side, leaving the upper half open, a balance that lets each petal and leaf be enjoyed slowly, like something seen close up in a garden.', [
    sp(0.264, 0.445, 0.09, 'Red flowers', 'Tiny starry blooms gather in loose heads at the left.'),
    sp(0.671, 0.742, 0.09, 'Green leaves', 'Rounded leaves with fine veins spread along the lower edge.'),
    sp(0.671, 0.212, 0.1, 'Open silk', 'The empty upper field gives the flowering stems space to breathe.'),
], ['Metropolitan Museum of Art: Flower Study', 'https://www.metmuseum.org/art/collection/search/51678'])
A('MET45761', 'Beauties and Young Gallants', 'Two elegantly dressed figures walk towards one another across a pale ground scattered with gold.\nThis Japanese painting of the seventeenth century delights in fashion. Flowing hair, long trailing sleeves and bold patterns in red, black and green describe the style of the day, while a broad travelling hat hides part of one face.', [
    sp(0.285, 0.297, 0.07, 'Long hair', 'Black hair falls straight down the back of the walking figure.'),
    sp(0.264, 0.635, 0.09, 'Red robe', 'Scattered motifs decorate the robe that trails along the ground.'),
    sp(0.834, 0.216, 0.07, 'Broad hat', "A shallow white hat shades the second figure's face in this painted scene."),
], ['Metropolitan Museum of Art: Beauties and Young Gallants', 'https://www.metmuseum.org/art/collection/search/45761'])
A('MET37988', 'Hanuman Revives Rama and Lakshmana', 'Monkeys and bears gather in a ring on a green hill around the princes Rama and Lakshmana.\nA workshop descended from the painter Nainsukh made this Ramayana page around 1790. In the story Hanuman fetches healing herbs to save the wounded brothers. Gentle colour and tiny lively poses turn a moment of crisis into one of relief.', [
    sp(0.305, 0.59, 0.08, 'The princes', 'The brothers sit together at the centre of the anxious gathering.'),
    sp(0.437, 0.52, 0.06, 'Hanuman', 'The monkey hero bends forward to speak with his lord.'),
    sp(0.793, 0.197, 0.09, 'Fort', 'Golden walls crown the rocky hills in the far corner.'),
], ['Metropolitan Museum of Art: Hanuman Revives Rama and Lakshmana', 'https://www.metmuseum.org/art/collection/search/37988'])
A('MET45681', 'Misty Landscape', 'Mountains, trees and moored boats emerge from a bright band of mist on a round fan of silk.\nThis Chinese landscape of the fifteenth or sixteenth century is unsigned. The painter contrasts dense foliage in the foreground with softly fading slopes, and the vapour between them suggests a great distance within a very small circle.', [
    sp(0.203, 0.282, 0.09, 'Cliffs', 'Rugged dark slopes rise at the left above the haze.'),
    sp(0.641, 0.792, 0.07, 'Boats', 'Small vessels with tall masts rest near the wooded shore.'),
    sp(0.529, 0.412, 0.1, 'Mist', 'A luminous bank of cloud divides the near and far land.'),
], ['Metropolitan Museum of Art: Misty Landscape', 'https://www.metmuseum.org/art/collection/search/45681'])
A('MET54742', 'Fishes Swimming', 'Three dark fish glide diagonally through rippling water painted in the faintest washes of blue grey.\nSeki Shuko made this album leaf around 1890. The bodies are modelled with care, scale by scale, while the current is only hinted at by long soft strokes, so the fish seem to hang suspended just below the surface.', [
    sp(0.626, 0.704, 0.09, 'Lowest fish', 'The largest swimmer turns its head down toward the left.'),
    sp(0.634, 0.223, 0.07, 'Highest fish', 'A small fish angles down from the top of the group.'),
    sp(0.831, 0.843, 0.06, 'Seals', "Red seals follow the painter's signature at the lower right."),
], ['Metropolitan Museum of Art: Fishes Swimming', 'https://www.metmuseum.org/art/collection/search/54742'])
A('MET40071', "Gibbons Raiding an Egret's Nest", 'Black gibbons clamber along a rocky bough while a white egret flaps in alarm in the open sky above.\nThis Chinese fan painting of the late twelfth century is unsigned. It captures a sudden drama of nature on a tiny scale, with the dark animals weighted at lower left and the pale bird escaping to the upper right.', [
    sp(0.264, 0.513, 0.09, 'Gibbons', 'The long armed apes huddle together on the gnarled branch.'),
    sp(0.62, 0.203, 0.07, 'Egret', 'The white bird beats its wings and cries above the raiders.'),
    sp(0.692, 0.791, 0.08, 'Green foliage', 'Sprays of fine foliage grow from the rocks below on the painted surface.'),
], ["Metropolitan Museum of Art: Gibbons Raiding an Egret's Nest", 'https://www.metmuseum.org/art/collection/search/40071'])
A('MET44939', 'A Sleeper beside Shelves of Books', 'A woman dozes with her head on a red lacquer chest beside a black stand stacked with books and writing tools.\nThis Japanese folding screen dates to the early or middle seventeenth century. Against a shimmering gold ground, the crisp shelves and the soft curve of the sleeper make a quiet and intimate contrast.', [
    sp(0.617, 0.770, 0.08, 'Sleeper', 'Her long black hair falls as she rests upon the chest.'),
    sp(0.244, 0.256, 0.09, 'Books', 'Neat stacks of bound volumes fill the upper shelf within the whole picture.'),
    sp(0.833, 0.436, 0.1, 'Gold ground', 'The bare gilded panel leaves a calm space beside her.'),
], ['Metropolitan Museum of Art: A Sleeper beside Shelves of Books', 'https://www.metmuseum.org/art/collection/search/44939'])
A('MET37941', 'A Courtesan and Her Lover Estranged by a Quarrel', 'Two women talk on a carpet inside a red pavilion while a man waits outside with a sword on his shoulder.\nDevidasa of Nurpur painted this page in 1694 to 1695 for a Sanskrit work on types of lovers. Saturated red, orange and green, typical of Basohli painting, charge the quiet scene with feeling.', [
    sp(0.222, 0.550, 0.08, 'Speaking woman', 'She raises a hand as if to argue her point.'),
    sp(0.844, 0.53, 0.09, 'Waiting man', 'The bearded lover stands apart in a long red coat.'),
    sp(0.641, 0.468, 0.08, 'Doorway', 'A tall arched door separates the man from the women.'),
], ['Metropolitan Museum of Art: A Courtesan and Her Lover Estranged by a Quarrel', 'https://www.metmuseum.org/art/collection/search/37941'])
A('MET37894', 'Lalit Ragini', 'A couple lie asleep in a palace chamber as a man stands at the side holding a garland staff.\nMade in Malwa around 1680 to 1690, this page gives visual form to a melody associated with daybreak. White domes against a black sky and a row of bright arches frame the hush between night and parting.', [
    sp(0.503, 0.611, 0.09, 'Sleepers', 'The couple rest together on a long low bed in this painted scene.'),
    sp(0.888, 0.578, 0.07, 'Man with staff', 'A figure in yellow pauses in the narrow bay on the painted surface.'),
    sp(0.572, 0.215, 0.09, 'Domes', 'Striped and pink domes crowd the roofline against the dark.'),
], ['Metropolitan Museum of Art: Lalit Ragini', 'https://www.metmuseum.org/art/collection/search/37894'])
A('MET54636', 'Cranes in Marsh', 'A white egret stands tall with open beak while a speckled companion bends to feed among windblown reeds.\nKawanabe Kyosai painted this album leaf around 1887. A warm disc low on the horizon sits behind the birds, and swift dry strokes make the grasses sway, contrasting with the careful drawing of feathers.', [
    sp(0.443, 0.255, 0.07, 'White bird', 'Its long dark bill parts as it calls across the marsh.'),
    sp(0.415, 0.651, 0.09, 'Speckled bird', 'The darker bird lowers its head into the grass within the whole picture.'),
    sp(0.215, 0.373, 0.08, 'Low disc', 'A soft brown sun or moon rests behind the reeds.'),
], ['Metropolitan Museum of Art: Cranes in Marsh', 'https://www.metmuseum.org/art/collection/search/54636'])
A('MET670973', 'Young Woman on a Veranda', 'A young woman in a red patterned robe sits on a veranda beside a kettle, looking down at her work.\nFuruyama Moroshige painted this in the later seventeenth century, when Japanese artists were turning to scenes of everyday pleasure. Straight lines of screen and boards set off the rounded folds of her clothing.', [
    sp(0.420, 0.484, 0.07, 'Face', 'Her head tilts gently as she attends to something small.'),
    sp(0.372, 0.693, 0.09, 'Red robe', 'Bold circles and scrolls pattern the spreading garment in this painted scene.'),
    sp(0.873, 0.769, 0.08, 'Flowers', 'Delicate autumn blooms rise at the edge of the garden.'),
], ['Metropolitan Museum of Art: Young Woman on a Veranda', 'https://www.metmuseum.org/art/collection/search/670973'])
A('MET75161', 'Various Plants and Grasses', 'Broad green leaves, white flowers and fine grasses spread across a pale fan on a ground of speckled gold.\nShibata Zeshin painted this album leaf in the late nineteenth century. Flat clear colour and crisp edges give each plant its own character, and the curving fan shape gathers the humble weeds into a graceful whole.', [
    sp(0.467, 0.509, 0.09, 'Large leaf', 'A deep green leaf with pale veins anchors the design.'),
    sp(0.318, 0.648, 0.07, 'White flowers', 'Narrow petals open near the lower edge of the fan.'),
    sp(0.212, 0.409, 0.08, 'Round leaves', 'Scalloped leaves cluster at the left among thin stems on the painted surface.'),
], ['Metropolitan Museum of Art: Various Plants and Grasses', 'https://www.metmuseum.org/art/collection/search/75161'])
A('MET54614', 'Crow and Reeds by a Stream', 'A black crow crouches on the bank with its head drawn into its shoulders beside bare willow branches.\nKawanabe Kyosai was famous for his crows, and this album leaf of about 1887 shows why. A few loaded strokes of ink build the glossy bulk of the bird, while thin lines suggest water and winter twigs.', [
    sp(0.595, 0.436, 0.1, 'Crow', 'The hunched bird watches with one bright sharp eye within the whole picture.'),
    sp(0.849, 0.180, 0.06, 'Seal', 'A large red seal with a bird design hangs above.'),
    sp(0.197, 0.202, 0.09, 'Willow', 'Slender branches sweep down from the upper left corner in this painted scene.'),
], ['Metropolitan Museum of Art: Crow and Reeds by a Stream', 'https://www.metmuseum.org/art/collection/search/54614'])
A('MET904048', 'Green Mountains and Flowering Shore', "Vivid green peaks rise from a sea of white cloud and rushing water, with blossoming groves along the shore.\nShangrui, a Chinese monk painter, made this album leaf in 1672. Mineral green and blue recall an old manner associated with paradise lands, and the viewer's eye travels far back from crag to crag.", [
    sp(0.420, 0.179, 0.09, 'Peak', 'A steep green mountain juts up through the drifting cloud.'),
    sp(0.397, 0.698, 0.08, 'Open flowers', 'Pink flowering trees fill a sheltered cove below on the painted surface.'),
    sp(0.188, 0.826, 0.08, 'Waves', 'Curling white lines describe water breaking against the rocks within the whole picture.'),
], ['Metropolitan Museum of Art: Green Mountains and Flowering Shore', 'https://www.metmuseum.org/art/collection/search/904048'])
A('MET49176', 'Wilderness Colors', 'A pavilion perches on a cliff above a broad river while a line of geese passes into the pale distance.\nShitao, one of the most original Chinese painters of his age, made this leaf around 1700. Loose dots and washes of colour feel freshly seen, and a poem in bold characters fills the upper corner.', [
    sp(0.276, 0.616, 0.08, 'Pavilion', 'Dark curved roofs stand at the top of the bluff.'),
    sp(0.788, 0.616, 0.07, 'Geese', 'A thin flight of birds crosses the empty water in this painted scene.'),
    sp(0.63, 0.125, 0.1, 'Poem', 'Heavy brushed characters and red seals share the sky on the painted surface.'),
], ['Metropolitan Museum of Art: Wilderness Colors', 'https://www.metmuseum.org/art/collection/search/49176'])
A('MET712987', 'Vamana Blessed by King Bali', 'A small figure beneath a parasol meets a crowned king who holds a vessel against a flat green ground.\nThis page from southern India of about 1780 tells of Vamana, the god Vishnu as a dwarf, who asks King Bali for as much land as he can cross in three steps. The simple moment comes before a miracle.', [
    sp(0.398, 0.397, 0.06, 'Parasol', 'A golden umbrella marks the small visitor as honoured within the whole picture.'),
    sp(0.420, 0.565, 0.08, 'Vamana', 'The god in humble form holds out his hands in this painted scene.'),
    sp(0.662, 0.459, 0.06, 'The king', 'King Bali offers water to seal his promise on the painted surface.'),
], ['Metropolitan Museum of Art: Vamana Blessed by King Bali', 'https://www.metmuseum.org/art/collection/search/712987'])
A('MET54610', 'Mount Fuji', 'The snowy cone of Mount Fuji rises above mist, pine covered rocks and breaking waves.\nKawanabe Kyosai painted this album leaf around 1887. Working in ink on silk, he lets bare tone stand for snow and cloud, then drives heavy dark strokes into the foreground crags to push the mountain far away.', [
    sp(0.609, 0.257, 0.08, 'Summit', 'The pale peak stands quietly above the drifting haze within the whole picture.'),
    sp(0.431, 0.597, 0.09, 'Crag', 'A dark rock topped with pines juts from the sea.'),
    sp(0.627, 0.907, 0.08, 'Surf', 'Curling lines show waves churning around the rocks in this painted scene.'),
], ['Metropolitan Museum of Art: Mount Fuji', 'https://www.metmuseum.org/art/collection/search/54610'])
A('MET40077', 'Egrets in Water Reeds', 'Three white egrets fly over a dim marsh where tall reeds bend in the wind.\nThis unsigned Chinese fan painting dates to the late twelfth century. The birds are tiny points of light on darkened silk, and the reeds gathered at the lower corners open a wide, hushed space between them.', [
    sp(0.372, 0.460, 0.07, 'Egret', 'A small white bird glides with its wings outspread on the painted surface.'),
    sp(0.153, 0.742, 0.09, 'Reeds', 'Feathery heads lean together at the lower left within the whole picture.'),
    sp(0.814, 0.697, 0.08, 'Far bank', 'More grasses frame the right side of the circle in this painted scene.'),
], ['Metropolitan Museum of Art: Egrets in Water Reeds', 'https://www.metmuseum.org/art/collection/search/40077'])
A('MET37989', 'The Churning of the Ocean of Milk', 'Gods and demons pull a great serpent wound around a mountain while Vishnu sits above on a lotus.\nThis Punjab Hills page of about 1785 tells how the ocean was churned to win the nectar of immortality. Treasures that rose from the deep, among them a white horse and an elephant, float across the top.', [
    sp(0.494, 0.362, 0.08, 'Vishnu', 'The blue god sits upon a lotus holding his emblems.'),
    sp(0.504, 0.825, 0.07, 'Turtle', 'A tortoise below supports the mountain that serves as the churn.'),
    sp(0.789, 0.203, 0.07, 'White elephant', 'One of the marvels that emerged stands at the upper right.'),
], ['Metropolitan Museum of Art: The Churning of the Ocean of Milk', 'https://www.metmuseum.org/art/collection/search/37989'])
A('MET36047', 'Bamboo and Rock', 'A craggy rock and sprays of bamboo fill a small square leaf painted only in black ink.\nZhang Zongcang made these miniature landscapes for the Qing court in the early 1750s. Dry, textured strokes build the stone and sharp quick ones the leaves, so a very small page offers a complete and lively world.', [
    sp(0.356, 0.462, 0.1, 'Rock', 'Layered dry strokes give the boulder a rough surface on the painted surface.'),
    sp(0.61, 0.358, 0.08, 'Bamboo', 'Pointed leaves cluster in dark tufts on thin stems within the whole picture.'),
    sp(0.153, 0.658, 0.07, "Painter's mark", 'Small characters and two red seals stand at the left.'),
], ['Metropolitan Museum of Art: Bamboo and Rock', 'https://www.metmuseum.org/art/collection/search/36047'])
A('MET40457', 'Tiger Drinking from a Stream', "An orange tiger bends to drink beneath a twisting pine among blue and green rocks.\nThis Chinese fan painting is unsigned. Rich mineral colours glow against darkened silk, and the animal's striped body and curling tail are tucked into the foliage so that the eye enjoys discovering the powerful creature at rest.", [
    sp(0.254, 0.741, 0.08, "Tiger's head", 'The great cat lowers its face toward the water in this painted scene.'),
    sp(0.814, 0.258, 0.1, 'Pine trunk', 'A massive bent trunk sweeps across the upper right on the painted surface.'),
    sp(0.305, 0.365, 0.07, 'Tail', 'The banded tail curls up behind the crouching body within the whole picture.'),
], ['Metropolitan Museum of Art: Tiger Drinking from a Stream', 'https://www.metmuseum.org/art/collection/search/40457'])
A('MET54747', 'Cat Seen from Behind', 'A black and white cat sits with its back to us, turning its ears as if it has heard something.\nKawabata Gyokusho painted this album leaf around 1890. Wet washes of ink make the fur soft and rounded, a few fine lines give the whiskers, and the pale silk around it is left entirely empty.', [
    sp(0.483, 0.382, 0.08, 'Ears', 'Two tall dark ears stand alert above the small head.'),
    sp(0.590, 0.845, 0.08, 'Tail', 'The fluffy tail curls round the base in faint wash.'),
    sp(0.864, 0.275, 0.07, "Painter's mark", "The painter's name and seal stand at the upper right."),
], ['Metropolitan Museum of Art: Cat Seen from Behind', 'https://www.metmuseum.org/art/collection/search/54747'])
A('MET51790', 'Peonies and Hibiscus', 'Large white blooms and paler pink flowers open among soft green leaves on an album page.\nQian Weicheng was a scholar and official who painted for the Chinese court in the eighteenth century. Fine outlines and gentle colour give each petal clarity, and the seals in the corners show the leaf was treasured.', [
    sp(0.684, 0.376, 0.09, 'White bloom', 'A full head of ruffled petals crowns the composition in this painted scene.'),
    sp(0.477, 0.699, 0.08, 'Pink flower', 'A second blossom flushed with red opens lower down on the painted surface.'),
    sp(0.219, 0.616, 0.08, 'Green foliage', 'Lobed green leaves spread toward the left side within the whole picture.'),
], ['Metropolitan Museum of Art: Peonies and Hibiscus', 'https://www.metmuseum.org/art/collection/search/51790'])
A('MET44523', 'Birds and Flowers of the Four Seasons', 'Cranes stand among pines, bamboo and flowering plants beside a deep blue stream on a gold screen.\nThis late sixteenth century Japanese screen belongs to an age of bold castle decoration. Strong shapes and brilliant gold were made to carry across a large room, while small birds and blossoms reward a closer look.', [
    sp(0.569, 0.265, 0.06, 'Crane', 'A tall white bird stands with its long neck upright.'),
    sp(0.122, 0.394, 0.08, 'Bamboo', 'Upright stems and fans of leaves rise at the left.'),
    sp(0.905, 0.328, 0.08, 'Pine', 'Flat green clusters spread from a sturdy twisting trunk in this painted scene.'),
], ['Metropolitan Museum of Art: Birds and Flowers of the Four Seasons', 'https://www.metmuseum.org/art/collection/search/44523'])
A('MET735202', 'Bamboo Grove', 'Tall green bamboo stems rise beside a dark stream across a folding screen covered in gold.\nThis Japanese screen dates to the second half of the seventeenth century, and its painter is unknown. Repeated verticals and feathery leaves make a calm rhythm from panel to panel, with wide gold passages like sunlit mist.', [
    sp(0.612, 0.569, 0.09, 'Stems', 'Straight green canes climb past the top of the screen.'),
    sp(0.179, 0.426, 0.09, 'Green foliage', 'A dense spray of pointed leaves overhangs the water on the painted surface.'),
    sp(0.099, 0.857, 0.07, 'Stream', 'A deep blue band winds along the lower left within the whole picture.'),
], ['Metropolitan Museum of Art: Bamboo Grove', 'https://www.metmuseum.org/art/collection/search/735202'])
A('MET77169', 'Egrets and Crows', 'Black crows wheel through the air while two white egrets stand quietly on a branch under trailing willow.\nShibata Zeshin painted this two panel screen in the late nineteenth century. Black against white and movement against stillness are set on a warm gold ground, with plenty of open space between them.', [
    sp(0.234, 0.29, 0.09, 'Flying crows', 'Two dark birds sweep across the left panel with wings spread.'),
    sp(0.763, 0.422, 0.08, 'Egrets', 'The pale pair huddle together on their perch in this painted scene.'),
    sp(0.417, 0.712, 0.07, 'Lone crow', 'A third bird flies low near the bottom edge on the painted surface.'),
], ['Metropolitan Museum of Art: Egrets and Crows', 'https://www.metmuseum.org/art/collection/search/77169'])
A('MET51402', 'A Palace by a Waterfall', 'Tiered halls and covered walkways stand among pines below steep cliffs and thin falling water.\nThis round Chinese painting is unsigned. The buildings are ruled with fine exact lines, a specialist skill, and are tucked into the lower left so that rock, water and empty sky surround them with quiet grandeur.', [
    sp(0.29, 0.668, 0.1, 'Halls', 'Red pillars and sweeping roofs rise in layered storeys within the whole picture.'),
    sp(0.703, 0.25, 0.08, 'Waterfall', 'Narrow streams drop from the heights at the right in this painted scene.'),
    sp(0.29, 0.271, 0.05, 'Red seal', "A square collector's stamp sits in the open sky on the painted surface."),
], ['Metropolitan Museum of Art: A Palace by a Waterfall', 'https://www.metmuseum.org/art/collection/search/51402'])
A('MET54745', 'Small Birds and Bamboo', 'Two small birds dart through the air above broken stems of reed and soft drifting forms.\nKawabata Gyokusho painted this album leaf between 1887 and 1892. The birds are caught at different angles in mid flight, drawn crisply in ink, while pale washes behind them suggest mist, water or snow.', [
    sp(0.392, 0.559, 0.09, 'Lower bird', 'It opens its beak and spreads its wings in flight.'),
    sp(0.503, 0.312, 0.08, 'Upper bird', 'A companion tumbles downward from above within the whole picture.'),
    sp(0.755, 0.862, 0.08, 'Reeds', 'Thin angled stems cross the lower part of the leaf.'),
], ['Metropolitan Museum of Art: Small Birds and Bamboo', 'https://www.metmuseum.org/art/collection/search/54745'])

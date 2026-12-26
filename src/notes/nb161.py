# Batch 161: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA150068', 'Study of a Lion’s Head', "A lion raises its head with gleaming eyes and open jaws, its heavy mane spreading into the shadows.\nGiuseppe Baldrighi painted this lively sketch in short, quick brushstrokes. The mane is lightest around the face and melts into undefined dark planes at the edges, so that all the attention falls on the animal's expression.", [
    sp(0.410, 0.260, 0.09, 'Fierce eyes', 'Small points of light in the eyes make the beast seem alert and alive.'),
    sp(0.550, 0.400, 0.11, 'Open jaws', 'Long white fangs and a pink tongue show as the animal snarls upward.'),
    sp(0.170, 0.630, 0.13, 'Thick mane', 'Chestnut and black strokes build up the shaggy hair around the neck.'),
], ['Cleveland Museum of Art: Study of a Lion’s Head', 'https://clevelandart.org/art/1980.274'])
A('CMA150028', 'Still Life with Vegetables, Partridge, and a Jug', 'A cabbage, onions, a cauliflower and a partridge wait on a white cloth beside a tall metal jug.\nAdolphe-Félix Cals was among the nineteenth-century painters who made still life from everyday food. These are the makings of partridge with cabbage, and the jug holds the liquid in which the dish will be cooked.', [
    sp(0.458, 0.639, 0.09, 'Partridge', 'The plump bird lies on its side among the vegetables, awaiting the cook.'),
    sp(0.285, 0.426, 0.13, 'Savoy cabbage', 'Crinkled dark green leaves form a rich backdrop for the warmer colours.'),
    sp(0.773, 0.376, 0.09, 'Metal jug', 'A lidded pitcher catches soft light against the plain grey wall.'),
], ['Cleveland Museum of Art: Still Life with Vegetables, Partridge, and a Jug', 'https://clevelandart.org/art/1980.242'])
A('CMA160143', 'The Holy Family', "Joseph holds an open book of scripture before the infant Jesus, who sits on his mother's lap as she looks upward.\nGaetano Gandolfi painted this balanced, tender group late in his career. It was shown at a religious festival in the church of San Procolo in Bologna in 1776. The three heads make a gentle diagonal.", [
    sp(0.563, 0.268, 0.11, 'Upward gaze', 'Mary lifts her eyes to heaven as though sensing what lies ahead.'),
    sp(0.623, 0.595, 0.11, 'The child', 'The fair-haired infant bends over the pages with great attention.'),
    sp(0.238, 0.459, 0.11, 'Saint Joseph', 'White-bearded and elderly, he holds his flowering staff and the book.'),
], ['Cleveland Museum of Art: The Holy Family', 'https://clevelandart.org/art/1998.10'])
A('CMA149107', 'Scenes of Witchcraft: Evening', 'Old witches gather at a cauldron at dusk while a skeleton rises above them holding an hourglass.\nThis is one of four round paintings by Salvator Rosa showing witchcraft at different times of day. The hourglass recalls the shortness of life, and the circular shape itself refers to the circles drawn in magic.', [
    sp(0.721, 0.195, 0.11, 'Flying skeleton', 'A conjured skeleton in red drapery hovers over the incantation below.'),
    sp(0.555, 0.228, 0.06, 'Hourglass', 'The demon holds out the glass as a reminder that time runs out.'),
    sp(0.676, 0.737, 0.11, 'Cauldron', 'The witches crouch around the steaming pot and its little fire.'),
], ['Cleveland Museum of Art: Scenes of Witchcraft: Evening', 'https://clevelandart.org/art/1977.37.3'])
A('CMA135143', 'Vintage Scene', 'Country people rest beside a great wooden vat while a young mother nurses her baby and children play.\nThe Le Nain brothers painted rural folk they remembered from their childhood near Laon. Scenes like this revived the old pastoral tradition and gave ordinary people a quiet seriousness. The evening sky glows behind the group.', [
    sp(0.519, 0.523, 0.11, 'Nursing mother', 'A woman in a white headscarf cradles her infant at the centre.'),
    sp(0.700, 0.150, 0.1, 'Vine and vat', 'The huge tub and climbing leaves speak of the grape harvest.'),
    sp(0.950, 0.799, 0.06, 'Earthenware jar', 'A simple crock and a white cloth make a small still life.'),
], ['Cleveland Museum of Art: Vintage Scene', 'https://clevelandart.org/art/1958.175.1'])
A('CMA150129', 'Capri', "A path winds along the cliffs of Capri towards the town, with the sea lying calm below.\nJean Achille Benouville was one of many artists drawn to the island's spectacular coast and mild climate. Two small figures in white rest at the right, taking in the sea air. Warm light catches the red rock.", [
    sp(0.376, 0.326, 0.13, 'Great cliff', 'Reddish rock rises sheer from the water and dominates the view.'),
    sp(0.814, 0.717, 0.11, 'Coast path', 'A pale walled track leads the eye up towards the settlement.'),
    sp(0.946, 0.571, 0.05, 'Resting figures', 'Two tiny people in white sit by the wall above the sea.'),
], ['Cleveland Museum of Art: Capri', 'https://clevelandart.org/art/1980.5'])
A('CMA144302', 'Sketch for The Four Prophets of Israel', 'Isaiah, Jeremiah, Ezekiel and Daniel crowd together on clouds with small angels beneath them.\nGiovanni Battista Gaulli, a leading decorator in Rome, made this oil sketch in preparation for one of the triangular pendentives under the dome of the Jesuit church of the Gesù. The rapid brushwork shows the painter testing how the figures would fit the awkward shape.', [
    sp(0.652, 0.209, 0.11, 'Daniel and the lion', 'A youthful prophet in gold brocade lifts one hand, a lion beside him.'),
    sp(0.192, 0.292, 0.11, 'The sword', 'A figure in red raises a long blade at the left edge.'),
    sp(0.55, 0.626, 0.13, 'Cloud of angels', 'Chubby putti tumble among the clouds and support the company.'),
], ['Cleveland Museum of Art: Sketch for The Four Prophets of Israel', 'https://clevelandart.org/art/1969.131'])
A('CMA123149', 'Game of Backgammon', 'Men cluster round a backgammon board in a dim tavern while others drink and talk by the fire.\nThe game was hugely popular in the seventeenth century and was often played for money. David Teniers fills the room with small incidents, from a watcher at a window to a sleeping dog.', [
    sp(0.295, 0.64, 0.13, 'The players', 'Two men face each other over the board as friends lean in.'),
    sp(0.22, 0.209, 0.07, 'Face at the window', 'A woman peers down into the room through a small opening.'),
    sp(0.834, 0.891, 0.07, 'Sleeping dog', 'A spaniel curls up on the floor, untouched by the excitement.'),
], ['Cleveland Museum of Art: Game of Backgammon', 'https://clevelandart.org/art/1943.377'])
A('CMA127571', 'Portrait of a Man, Possibly Girolamo Rosati', "An elegantly dressed man stretches out his left hand as if calling to someone beyond the frame.\nThe gesture in Lorenzo Lotto's portrait remains a puzzle. Clover, jasmine and roses may allude to good fortune, love and marriage, while fur, satin and gold chains announce the sitter's wealth. A balustrade and bright sky open behind the sitter.", [
    sp(0.893, 0.192, 0.09, 'Pointing hand', 'His open palm reaches sharply out towards something beyond the picture.'),
    sp(0.181, 0.72, 0.07, 'Sprigs on the table', 'Jasmine and clover lie on the blue cloth beside a folded paper.'),
    sp(0.339, 0.48, 0.11, 'Gold chain', 'Heavy links loop across the dark velvet and fur of his costume.'),
], ['Cleveland Museum of Art: Portrait of a Man, Possibly Girolamo Rosati', 'https://clevelandart.org/art/1950.250'])
A('CMA134933', 'Children Dancing', 'Children join hands in a ring under a cloudy sky while a musician sits with his back to us.\nAntoine, Louis and Mathieu Le Nain shared a studio in Paris, and this work has long been given to Mathieu. The solemn faces and careful costumes make a simple game feel ceremonious.', [
    sp(0.559, 0.362, 0.1, 'Girl in white', 'Her white gown and red sash make her the brightest dancer.'),
    sp(0.183, 0.616, 0.13, 'Seated musician', 'A dark figure in a broad hat plays for the dancers.'),
    sp(0.934, 0.375, 0.08, 'Tall boy', 'A youth in a brown suit and hat looks out from the edge.'),
], ['Cleveland Museum of Art: Children Dancing', 'https://clevelandart.org/art/1957.489'])
A('CMA149587', 'Souvenir of an International Ball (Miss Kathleen Bruce)', "A young woman in a billowing pink hooped gown rests on a sofa before a shadowed folding screen.\nThe sitter, Kathleen Bruce, later married the Antarctic explorer Robert Falcon Scott. Charles Shannon's original title suggests that he cared as much for the decorative spectacle as for her identity. Her wide skirt fills the lower half of the canvas.", [
    sp(0.787, 0.511, 0.08, 'Resting face', 'Chin on hand, she looks out with a level and thoughtful gaze.'),
    sp(0.267, 0.772, 0.15, 'Hooped skirt', 'Masses of pale pink silk trimmed with dark bows spread across the sofa.'),
    sp(0.478, 0.678, 0.07, 'Fan', 'A folded fan and a posy lie loosely in her gloved hand.'),
], ['Cleveland Museum of Art: Souvenir of an International Ball (Miss Kathleen Bruce)', 'https://clevelandart.org/art/1979.16'])
A('CMA105480', 'Midnight', 'Old houses line a still canal in Abbeville under a starlit sky, their walls pale in the night light.\nJean-Charles Cazin often painted the towns of northern France near his home. He worked in the studio from memory, using a training that he later passed on to his own students.', [
    sp(0.879, 0.459, 0.11, 'Corner house', 'A turreted building with tall chimneys catches the soft light.'),
    sp(0.383, 0.689, 0.11, 'Canal', 'Dim reflections of the walls hang in the motionless water.'),
    sp(0.414, 0.135, 0.13, 'Night sky', 'A few faint stars prick the deep olive darkness overhead.'),
], ['Cleveland Museum of Art: Midnight', 'https://clevelandart.org/art/1923.602'])
A('CMA149106', 'Scenes of Witchcraft: Day', 'In the noon light, white-haired witches clutch skulls, wave a broom and cut open a lizard.\nSalvator Rosa shows them preparing to travel to their sabbath, gathering ingredients for magical ointments. A great winged beast with the face of an owl waits to carry one of them off. The bright blue sky makes the grim business all the stranger.', [
    sp(0.446, 0.216, 0.11, 'Broom', 'A hag astride the creature holds her broom aloft like a sceptre.'),
    sp(0.513, 0.544, 0.11, 'Owl-faced beast', 'The strange mount glares out from the middle of the circle.'),
    sp(0.245, 0.777, 0.11, 'The lizard', 'A long pale reptile writhes under the knife at the lower left.'),
], ['Cleveland Museum of Art: Scenes of Witchcraft: Day', 'https://clevelandart.org/art/1977.37.2'])
A('CMA148363', 'Sleeping Peasants near Fields (Parable of the Weeds)', 'Peasants doze beneath great oaks while fields stretch towards a distant horizon.\nSimon de Vlieger disguises a Gospel parable as everyday country life: while people sleep, an enemy sows weeds among the wheat. Tiny in the distance, a figure walks the field. The broad sandy landscape opens generously on to a pale, cloudy sky.', [
    sp(0.390, 0.885, 0.11, 'Sleepers', 'Labourers lie in the shade beside their tools, unaware of any harm.'),
    sp(0.254, 0.265, 0.15, 'Great oaks', 'A broad spreading crown towers over the little group below.'),
    sp(0.567, 0.750, 0.06, 'The sower', 'A small lone figure moves across the sunlit field beyond.'),
], ['Cleveland Museum of Art: Sleeping Peasants near Fields (Parable of the Weeds)', 'https://clevelandart.org/art/1975.76'])
A('CMA159488', 'The Trinity', 'God the Father, crowned like a pope, supports the dead Christ beneath the dove of the Holy Spirit.\nHendrik van Balen painted this vivid altarpiece in Antwerp, a stronghold of Catholic reform, where images were encouraged as a way of teaching doctrine. A host of angels surrounds the central group.', [
    sp(0.493, 0.178, 0.07, 'Dove', 'The white bird hovers in a burst of light at the top.'),
    sp(0.510, 0.355, 0.09, 'Papal tiara', 'God wears a triple crown like that once worn by popes.'),
    sp(0.538, 0.698, 0.12, 'Dead Christ', 'The pale, limp body is held upright over a white shroud.'),
], ['Cleveland Museum of Art: The Trinity', 'https://clevelandart.org/art/1996.26'])
A('CMA148958', 'The Curious One', 'A young man climbs a ladder and leans over a garden wall in the early light.\nA sign announces a school for young ladies run by Madame Wachsam, a German word meaning watchful. Antoine Pierre Mongin enjoyed light comedies of this kind, in which curiosity gets the better of a passer-by.', [
    sp(0.607, 0.842, 0.06, 'The climber', 'Perched on the top rung, he strains to see what lies behind.'),
    sp(0.859, 0.836, 0.07, 'The sign', 'Painted lettering on the wall names the school and its vigilant mistress.'),
    sp(0.593, 0.48, 0.14, 'Garden trees', 'Dense, finely painted foliage screens the grounds from the street.'),
], ['Cleveland Museum of Art: The Curious One', 'https://clevelandart.org/art/1977.116'])
A('CMA150084', 'Construction of an Elevated Railway: Bridge over the Cours de Vincennes', 'A raw new railway bridge spans a sandy street in Paris, with workers waving from the top.\nThe line circling the city had many level crossings that caused fatal accidents, so platforms and bridges were built to raise it. Paul-Désiré Trouillebert records the work in progress under a breezy sky.', [
    sp(0.397, 0.491, 0.07, 'Workers aloft', 'Little figures on the deck raise their arms against the sky.'),
    sp(0.671, 0.819, 0.1, 'Stacked timber', 'Long beams lie on the ground, ready for the builders.'),
    sp(0.183, 0.328, 0.13, 'Street trees', 'Full green crowns stand beside the fences and wooden sheds.'),
], ['Cleveland Museum of Art: Construction of an Elevated Railway: Bridge over the Cours de Vincennes', 'https://clevelandart.org/art/1980.289'])
A('CMA126768', 'Holy Family with a Shepherd', 'Mary and Joseph bend close over the Christ Child while a shepherd watches, leaning on his staff.\nBattista Dossi painted this after studying the works of Raphael in Rome. The twisting pose of the child, the small hands and high foreheads mark a new manner in his art. A dark building and leafy landscape frame them.', [
    sp(0.311, 0.553, 0.09, 'Mother and child', 'Cheeks close together, they make the tender heart of the picture.'),
    sp(0.822, 0.417, 0.1, 'Shepherd', 'In a blue tunic he pauses with his staff and looks on.'),
    sp(0.448, 0.71, 0.1, 'Kneeling Joseph', 'The white-bearded man in red stoops low to admire the infant.'),
], ['Cleveland Museum of Art: Holy Family with a Shepherd', 'https://clevelandart.org/art/1949.185'])
A('CMA164630', 'Night Café', 'Bottles, a glass, dice, cards and a pipe are broken into flat planes on a café table.\nLouis Marcoussis, born in Warsaw and settled in Paris, was a friend of Picasso, Braque and the poet Apollinaire. In the Cubist manner he shows the same objects from several viewpoints at once.', [
    sp(0.783, 0.256, 0.07, 'Glass', 'A pale yellow drink glows against the deep blue of the night.'),
    sp(0.834, 0.615, 0.08, 'Dice and cards', 'Spotted cubes and patterned shapes suggest a game in progress.'),
    sp(0.407, 0.615, 0.08, 'Pipe', 'A grey pipe lies at the near edge of the tilted table.'),
], ['Cleveland Museum of Art: Night Café', 'https://clevelandart.org/art/2006.139'])
A('CMA156604', 'Wilson Cary Nicholas', 'A man with powdered hair and a fur collar turns from a red curtain towards the viewer.\nNicholas came from a powerful Virginia family, served in the Revolutionary army and campaigned for ratification of the Constitution. Gilbert Stuart, the leading American portraitist of his day, concentrates on the fresh, vivid face.', [
    sp(0.486, 0.334, 0.1, 'Ruddy face', 'Pink cheeks and clear blue eyes are modelled with delicate touches.'),
    sp(0.384, 0.689, 0.09, 'Fur collar', 'A broad band of brown fur trims the dark blue coat.'),
    sp(0.205, 0.23, 0.14, 'Red drapery', 'A sweep of curtain opens on to a cloudy sky.'),
], ['Cleveland Museum of Art: Wilson Cary Nicholas', 'https://clevelandart.org/art/1992.305'])
A('CMA146416', 'Noah: The Eve of the Deluge', "Under a vast, inflamed sky, Noah and his family look out over a world about to be drowned.\nJohn Linnell's picture sold for a large sum before it was even finished, but changing taste saw it fetch far less in 1913. Its drama lies mostly in the weather. The tiny figures show how small people are beside it.", [
    sp(0.488, 0.309, 0.15, 'Gathering storm', 'Heavy, dark clouds break around a band of fierce evening light.'),
    sp(0.753, 0.785, 0.1, 'The family', 'Robed figures huddle together on the rocks at the right.'),
    sp(0.214, 0.851, 0.07, 'Lone walker', 'A figure with a dog climbs the path at the left.'),
], ['Cleveland Museum of Art: Noah: The Eve of the Deluge', 'https://clevelandart.org/art/1972.119'])
A('CMA163044', 'Clio, Muse of History', 'A winged muse crowned with laurel sits among ancient ruins, her pen raised over a tablet.\nCharles Meynier painted Clio as one of a set of muses that once decorated a castle in Switzerland. Her name comes from a Greek word meaning to recount or to celebrate. Broken stones and a distant pyramid surround her seat.', [
    sp(0.455, 0.282, 0.07, 'Laurel crown', 'A wreath of leaves marks her as a giver of fame.'),
    sp(0.665, 0.359, 0.09, 'Writing tablet', 'She holds her stylus ready to record the deeds of the past.'),
    sp(0.183, 0.459, 0.15, 'Feathered wing', 'Luminous feathers spread behind her shoulder in soft blues and golds.'),
], ['Cleveland Museum of Art: Clio, Muse of History', 'https://clevelandart.org/art/2003.6.5'])
A('CMA150082', 'Heaven and Hell', "A tumbling mass of bodies falls towards the abyss while angels welcome a few into the light above.\nOctave Tassaert frames the struggle between good and evil for a young woman's soul. Saint Michael with his scales judges at the upper right, and demons wait for the damned below. Her face looks out from the upper centre.", [
    sp(0.657, 0.094, 0.09, 'Saint Michael', 'The archangel stands in the glow of heaven, weighing souls.'),
    sp(0.317, 0.136, 0.09, 'Guardian angel', 'A winged figure waits at the top of the dark bank of cloud.'),
    sp(0.347, 0.835, 0.12, 'The pit', 'Serpents and monstrous heads reach up to seize the falling.'),
], ['Cleveland Museum of Art: Heaven and Hell', 'https://clevelandart.org/art/1980.287'])
A('CMA135238', 'Paul Lafond and Alphonse Cherfils Examining a Painting', "Two men in hats bend together over a canvas, absorbed in what they see.\nEdgar Degas dedicated this double portrait to his dear friends. Lafond became curator of the museum at Pau, and Cherfils was a collector who defended the Impressionists. Both helped to show the painter's work there. Broad, dark shapes stand against a warm ochre wall.", [
    sp(0.315, 0.196, 0.1, 'Paul Lafond', 'The man on the left leans in to study the surface closely.'),
    sp(0.519, 0.235, 0.09, 'Alphonse Cherfils', 'Bearded and thoughtful, he holds the picture for them both.'),
    sp(0.854, 0.392, 0.13, 'The canvas', 'Only its tilted edge is seen, leaving the subject to guesswork.'),
], ['Cleveland Museum of Art: Paul Lafond and Alphonse Cherfils Examining a Painting', 'https://clevelandart.org/art/1958.25'])
A('CMA150077', 'Lazarillo de Tormes and His Blind Master', "A boy glances up slyly as he slips a straw into the jug held by an old blind man.\nThe scene comes from a sixteenth-century Spanish novel about a hungry servant who must live by his wits. Théodule Ribot's deep shadows recall the Spanish painting he admired. The green jug is the brightest thing in the gloom.", [
    sp(0.712, 0.261, 0.1, 'Blind master', 'The bearded old man lifts his face, unaware of the theft.'),
    sp(0.237, 0.459, 0.09, 'Lazarillo', 'The boy watches warily for any sign of being caught.'),
    sp(0.501, 0.772, 0.09, 'Green jug', 'The glazed green wine vessel gleams brightly amid the surrounding darkness.'),
], ['Cleveland Museum of Art: Lazarillo de Tormes and His Blind Master', 'https://clevelandart.org/art/1980.282'])
A('CMA171296', 'Vale of Kashmir', "A lake among palms and mountains glows in warm evening light as a royal procession gathers on the shore.\nRobert S. Duncanson, the first African American painter to win wide recognition at home and abroad, took his subject from Thomas Moore's poem Lalla-Rookh, about a princess travelling to be married.", [
    sp(0.669, 0.756, 0.05, 'Procession', 'Tiny figures in white garments assemble together at the water’s edge.'),
    sp(0.163, 0.298, 0.09, 'Tall palms', 'Feathery trees rise at the left and frame the valley.'),
    sp(0.529, 0.373, 0.11, 'Misty peaks', 'Soft blue and violet mountains close off the hazy distant view.'),
], ['Cleveland Museum of Art: Vale of Kashmir', 'https://clevelandart.org/art/2014.12'])
A('CMA100489', 'John FitzGibbon, Lord Chancellor of Ireland', 'A statesman in wig and gold-laced robes stands full length beside the emblems of his office.\nFitzGibbon had just become Lord Chancellor of Ireland when Gilbert Stuart painted him. He later engineered the union of Ireland with England. The portrait was painted on textured linen, probably a tablecloth. A curtain and column add grandeur.', [
    sp(0.472, 0.292, 0.08, 'Full wig', 'Long white curls of the wig frame a confident and direct face.'),
    sp(0.843, 0.563, 0.08, 'Mace', 'The crown-shaped head of his ceremonial staff rests on the table.'),
    sp(0.758, 0.835, 0.09, 'Embroidered purse', 'A velvet and satin bag bearing the royal arms leans below.'),
], ['Cleveland Museum of Art: John FitzGibbon, Lord Chancellor of Ireland', 'https://clevelandart.org/art/1919.910'])
A('CMA122339', 'Virgin and Child with Saints and Donors', 'Mary holds her son between two saints while a man and a woman kneel in prayer behind a parapet.\nCima da Conegliano gave a familiar devotional theme great clarity and gentleness. The kneeling pair are probably the patrons who ordered the picture for private prayer. Cloudy skies and distant hills show on either side of a green cloth.', [
    sp(0.529, 0.215, 0.09, 'The Virgin', 'Her tilted head and quiet eyes set the reflective mood.'),
    sp(0.173, 0.703, 0.08, 'Kneeling man', 'The donor in black joins his hands and looks up.'),
    sp(0.783, 0.761, 0.08, 'Kneeling woman', 'Her profile and folded hands answer those of the man opposite.'),
], ['Cleveland Museum of Art: Virgin and Child with Saints and Donors', 'https://clevelandart.org/art/1942.636'])
A('CMA148965', 'Village Festival', 'Villagers dance, eat and make music in the open space between thatched houses.\nDavid Teniers the Younger made such cheerful peasant celebrations immensely popular. Surviving drawings show that he studied many of his country people from life and reused them across his pictures. At the tables beside the inn, others sit over food and drink while dogs wander about.', [
    sp(0.285, 0.738, 0.09, 'Dancers', 'Couples in white and red whirl in the middle of the yard.'),
    sp(0.254, 0.485, 0.05, 'Piper', 'A musician perches above the crowd to keep the tune going.'),
    sp(0.631, 0.233, 0.1, 'Thatched house', 'Its steep roof and smoking chimney rise above the revel.'),
], ['Cleveland Museum of Art: Village Festival', 'https://clevelandart.org/art/1977.122'])
A('CMA140408', 'Peregrine Falcons (Duck Hawks)', 'Two falcons with raised wings quarrel over the duck they have just brought down.\nJohn James Audubon set out to show every North American bird in action within its habitat, and this painting relates to his great publication The Birds of America. Peregrines are the fastest of all animals. Feathers float in the open air.', [
    sp(0.407, 0.576, 0.08, 'Fierce heads', 'Hooked beaks and bright eyes meet each other in open threat.'),
    sp(0.295, 0.345, 0.11, 'Raised wing', 'Long barred feathers sweep sharply upwards against the pale, cloudy sky.'),
    sp(0.549, 0.806, 0.1, 'The prey', 'The fallen duck lies torn on the ground below them.'),
], ['Cleveland Museum of Art: Peregrine Falcons (Duck Hawks)', 'https://clevelandart.org/art/1964.351'])
A('CMA148366', 'Salome with the Head of Saint John the Baptist', "Salome stands in rich robes as an old woman holds the severed head on a cloth and the executioner turns away.\nJacob Duck shows off his skill with exotic costume and gleaming fabric. The princess had asked for the Baptist's head at her mother's urging. The bare grey room keeps all eyes on the figures.", [
    sp(0.799, 0.282, 0.07, 'Salome', 'Pale and composed, she raises a hand as though recoiling.'),
    sp(0.501, 0.434, 0.07, 'The head', "It rests on a white cloth in the old woman's arms."),
    sp(0.203, 0.313, 0.07, 'Executioner', 'He glances back over his shoulder as he sheathes his sword.'),
], ['Cleveland Museum of Art: Salome with the Head of Saint John the Baptist', 'https://clevelandart.org/art/1975.79'])
A('CMA95286', 'Portrait of a Woman', 'A woman in layered lace collars, pearls and gold chains looks out from an oval of dark paint.\nJan van Ravesteyn was a leading portraitist in The Hague. When the panel was restored, missing parts of the lace and necklace were carefully rebuilt after studying his technique. A red rosette sits at her breast.', [
    sp(0.445, 0.386, 0.09, 'Direct gaze', 'Her calm eyes and faint smile give a sense of presence.'),
    sp(0.309, 0.647, 0.12, 'Lace collar', 'Fine layers of translucent linen turn white where they overlap.'),
    sp(0.359, 0.793, 0.06, 'Red rosette', 'A single bright ornament stands out against grey and white.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1916.1055'])
A('CMA164314', 'Evening Mood, Lidingö', 'Swirling strokes of blue and red sweep a field near Stockholm towards a dark clump of trees.\nEugène Jansson was one of the most important Scandinavian modernists, known for his blue pictures. The converging lines create a mood of loneliness, relieved only by the first evening star. A fence crosses the dim meadow.', [
    sp(0.397, 0.326, 0.09, 'Dark trees', 'A solid black mass stands at the meeting point of the lines.'),
    sp(0.631, 0.23, 0.08, 'Sunset', 'Streaks of rose and crimson flare in the darkening sky.'),
    sp(0.407, 0.824, 0.08, 'Paths', 'Pale tracks fan out across the foreground and draw the eye inward.'),
], ['Cleveland Museum of Art: Evening Mood, Lidingö', 'https://clevelandart.org/art/2005.4'])
A('CMA99429', 'Charles Apthorp', 'A well-fed merchant in a long wig stands by a table of papers with the sea behind him.\nApthorp was called the greatest merchant on the continent and helped make Boston a centre of colonial trade. He commissioned the confident likeness from Robert Feke, a painter whose life is still little known.', [
    sp(0.572, 0.164, 0.11, 'Full wig', 'Cascading grey curls of a long wig frame a self-assured face.'),
    sp(0.078, 0.526, 0.06, 'Sailing ship', 'The distant vessel points to his interests in Atlantic trade.'),
    sp(0.117, 0.71, 0.09, 'Letters', 'Papers on the red cloth suggest a man busy with business.'),
], ['Cleveland Museum of Art: Charles Apthorp', 'https://clevelandart.org/art/1919.1006'])
A('CMA143195', 'An Elderly Man in Prayer', 'An old man with a grey beard clasps his hands over a large book in deep shadow.\nThe picture was once thought to be by Rembrandt himself, whose late religious half-figures it resembles. The broad handling of the coat and the shadows now point to a follower or a later imitator.', [
    sp(0.493, 0.282, 0.1, 'Closed eyes', 'His lowered lids suggest that he is deep in prayer or thought.'),
    sp(0.632, 0.595, 0.09, 'Clasped hands', 'Strong light picks out the knotted fingers that are pressed together.'),
    sp(0.783, 0.856, 0.11, 'Great book', 'Pale pages lie open at the bottom of the picture.'),
], ['Cleveland Museum of Art: An Elderly Man in Prayer', 'https://clevelandart.org/art/1967.16'])
A('CMA84732', 'Woman in Profile', 'A young woman with her hair tied up sits in profile before a screen of slender tree trunks.\nHenri Martin of Toulouse painted her as he was finding his mature style, building figure and woodland alike from short, thick strokes of pure colour that make the whole surface shimmer. Her pale blue dress echoes the cool greens.', [
    sp(0.436, 0.292, 0.09, 'Profile', 'Her clear outline and steady gaze give a sense of stillness.'),
    sp(0.752, 0.188, 0.06, 'Dark ribbon', 'A small bow ties back her hair at the crown.'),
    sp(0.158, 0.188, 0.1, 'Tree trunks', 'Upright dabs of violet and green form the wooded ground behind.'),
], ['Cleveland Museum of Art: Woman in Profile', 'https://clevelandart.org/art/2022.433'])
A('CMA98000', 'Beach Scene', 'Fashionably dressed holidaymakers gather on a windy beach, some sitting, some riding donkeys.\nEugène Boudin made these seaside crowds his speciality as the railway brought city people to the Normandy coast. A strong breeze blows off the water and the huge sky takes up most of the picture. Parasols and ribbons add bright touches.', [
    sp(0.610, 0.544, 0.1, 'Parasols', 'Ladies in billowing dresses shelter under parasols from sun and wind.'),
    sp(0.283, 0.712, 0.09, 'Donkeys', 'Animals for hire stand ready to give rides along the sand.'),
], ['Cleveland Museum of Art: Beach Scene', 'https://clevelandart.org/art/1917.63'])
A('CMA151377', 'The Fall of Simon Magus', "A crowd recoils on temple steps as a would-be wonder-worker plunges from the sky.\nSimon Magus tried to prove himself divine by flying, but fell when Saint Peter prayed. This is probably a studio copy of a lost sketch for a huge altarpiece that Pompeo Batoni planned for Saint Peter's Basilica.", [
    sp(0.6, 0.209, 0.1, 'Falling magician', 'Deserted by his demons, he tumbles headlong through the air.'),
    sp(0.189, 0.605, 0.09, 'Saint Peter', 'In blue and gold he kneels and lifts his hands in prayer.'),
    sp(0.6, 0.814, 0.1, 'Red cloak', 'A vivid sweep of red cloth spills down across the stone steps.'),
], ['Cleveland Museum of Art: The Fall of Simon Magus', 'https://clevelandart.org/art/1983.217'])
A('CMA699644', 'A Mountain Stream', 'Water tumbles round a great mossy rock in the shade of the forest.\nJulie Hart Beers, who learned from her painter brothers, was one of the first American women to build a successful career in landscape. She also supported herself by leading sketching trips for women. Warm browns and fresh greens surround the white water.', [
    sp(0.325, 0.447, 0.12, 'Mossy boulder', 'The sunlit face of the rock is painted in warm detail.'),
    sp(0.854, 0.55, 0.09, 'Cascade', 'White streams of water spill between the stones at the right.'),
    sp(0.447, 0.103, 0.08, 'Tree trunks', 'Young firs spring straight up from the mossy crown of the rock.'),
], ['Cleveland Museum of Art: A Mountain Stream', 'https://clevelandart.org/art/2025.199'])
A('CMA143784', 'Adoration of the Shepherds', 'Light spreads from the newborn Jesus as shepherds, Joseph and Mary gather round, with cherubs overhead.\nCarlo Dolci of Florence kept aloof from Baroque fashions and painted with extraordinary care. A biographer claimed that he could spend weeks on a single foot. The strong contrast of light and dark makes the humble stable feel solemn and hushed.', [
    sp(0.497, 0.71, 0.08, 'Infant Jesus', 'The child lies on white linen and glows against the darkness.'),
    sp(0.622, 0.543, 0.08, 'Mary', 'In red and blue she lifts the cloth to show her son.'),
    sp(0.902, 0.177, 0.09, 'Cherub', 'A little angel tumbles down from the golden clouds gathered above.'),
], ['Cleveland Museum of Art: Adoration of the Shepherds', 'https://clevelandart.org/art/1968.22'])
A('CMA170235', 'The Artist’s Studio', 'A painter in a fur-lined robe shows a picture to a visitor in a studio crammed with art and people.\nJohann Georg Platzer painted small, intensely detailed cabinet pictures. This one presents painting as a noble, learned pursuit, with pupils drawing from casts and at least a dozen paintings within the painting.', [
    sp(0.641, 0.522, 0.11, 'Framed picture', 'A crowded canvas in a gold frame is presented for inspection.'),
    sp(0.376, 0.58, 0.11, 'Lady sitter', 'A woman in shimmering silver poses at the centre of the room.'),
    sp(0.366, 0.812, 0.07, 'Young draughtsman', 'A boy in red sits on the floor with his drawings.'),
], ['Cleveland Museum of Art: The Artist’s Studio', 'https://clevelandart.org/art/2012.41'])
A('CMA95287', 'Summer', 'Bathers rest and wash by a quiet river among slender trees in pale, chalky colours.\nPierre Puvis de Chavannes made this smaller version of his mural for the Hôtel de Ville in Paris. His dreamlike, flattened manner influenced Seurat, Gauguin and Picasso. A man stands in a boat on the water, and the far bank is closed by a dark wall of woodland.', [
    sp(0.641, 0.587, 0.12, 'Bathers on the bank', 'Women dry themselves and recline at ease on the grassy point.'),
    sp(0.378, 0.882, 0.1, 'In the water', 'A mother and child stand with a companion in the shallows.'),
    sp(0.102, 0.429, 0.08, 'Boatman', 'A small figure poles a skiff across the blue river.'),
], ['Cleveland Museum of Art: Summer', 'https://clevelandart.org/art/1916.1056'])
A('CMA150051', 'Alpine Landscape: The Handegg, Switzerland', 'Tall firs rise like steeples before a sunlit slope and a snow-capped peak.\nJean-Léon Gérôme, best known for historical and Eastern scenes, here studies the mountains near Handegg with close attention. The dark foreground and bright summit give the view an almost religious sense of striving upward. Rocks litter the meadow below.', [
    sp(0.488, 0.38, 0.14, 'Fir trees', 'Narrow dark spires reach nearly to the top of the canvas.'),
    sp(0.936, 0.155, 0.07, 'Snowy summit', 'A patch of white and rose catches the high light.'),
    sp(0.203, 0.887, 0.1, 'Boulders', 'Pale rocks and boulders lie scattered all across the shaded ground.'),
], ['Cleveland Museum of Art: Alpine Landscape: The Handegg, Switzerland', 'https://clevelandart.org/art/1980.262'])
A('CMA153382', 'On a Terrace', 'A man in a plumed hat and spurred boots leans on a brick parapet and gazes over the countryside.\nErnest Meissonier specialised in small, exact scenes of the past. This swashbuckler recalls the heroes of The Three Musketeers, and the painter collected costumes and accessories to get every detail right.', [
    sp(0.432, 0.198, 0.09, 'Plumed hat', 'A long red feather curls from the man’s broad black felt brim.'),
    sp(0.512, 0.595, 0.1, 'Sword', 'His long, slender rapier hangs ready at his side as he leans.'),
    sp(0.192, 0.793, 0.12, 'Brick wall', 'Each brick of the parapet is laid in with care.'),
], ['Cleveland Museum of Art: On a Terrace', 'https://clevelandart.org/art/1986.68'])
A('CMA137259', 'Laure Borreau', 'A woman in black lace and a veiled hat holds flowers against a sunset sky.\nGustave Courbet painted Madame Borreau four times, and this is the last and fullest version. He once wrote that he was in love with her, yet as a realist he did not idealise her features.', [
    sp(0.585, 0.334, 0.11, 'Steady look', 'Her heavy-lidded eyes glance down calmly from beneath the dark hat.'),
    sp(0.884, 0.668, 0.1, 'Bouquet', 'Pink and white blossoms are gathered loosely in her raised hand.'),
    sp(0.915, 0.355, 0.08, 'Sunset', 'Bands of orange and violet glow softly in the sky behind her.'),
], ['Cleveland Museum of Art: Laure Borreau', 'https://clevelandart.org/art/1962.2'])
A('CMA157104', 'The Seine at Bas-Meudon', 'A road and river bank run towards the horizon under a sky full of drifting clouds.\nThe Dutch painter Johan Barthold Jongkind spent much of his life in France. His small patches of bright paint, which suggest outdoor light and air, were an important example for the young Impressionists. A tall, thin tree marks the left side.', [
    sp(0.187, 0.619, 0.08, 'Riverside', 'Boats and a figure rest where the calm water meets the bank.'),
    sp(0.834, 0.734, 0.09, 'Horse and cart', 'A team waits on the road beside the village houses.'),
    sp(0.065, 0.374, 0.06, 'Lone poplar', 'A thin, tall trunk marks the left side of the view.'),
], ['Cleveland Museum of Art: The Seine at Bas-Meudon', 'https://clevelandart.org/art/1993.236'])
A('CMA154286', 'Old Woman', 'A gaunt woman sits with large hands folded in her lap, set against a heated orange ground.\nChaïm Soutine painted solitary, unnamed sitters facing forward in much the same way again and again. Stretched features and agitated, slashing brushwork give them a raw emotional force. The green chair curves protectively around her narrow figure.', [
    sp(0.503, 0.23, 0.09, 'Worn face', 'Arched green brows and a pointed chin are fiercely distorted.'),
    sp(0.415, 0.762, 0.13, 'Great hands', 'Knotted fingers, painted far larger than life, rest together in her lap.'),
    sp(0.226, 0.417, 0.11, 'Green chair', 'The curving back of the chair wraps round her narrow figure.'),
], ['Cleveland Museum of Art: Old Woman', 'https://clevelandart.org/art/1988.94'])
A('CMA121188', 'Romaine Lacaux', 'A little girl in a white blouse and grey pinafore sits quietly holding red flowers.\nThis may be the earliest canvas signed by Pierre-Auguste Renoir, who had begun as an apprentice painting porcelain. He observes with great delicacy how light and colour play on skin, cloth and drapery. A soft white curtain hangs behind her.', [
    sp(0.498, 0.282, 0.09, 'The child', 'Her clear eyes and rosy lips are modelled with great softness.'),
    sp(0.354, 0.793, 0.09, 'Flowers', 'A few bright red blossoms lie loosely between her folded hands.'),
    sp(0.825, 0.292, 0.09, 'Blossom backdrop', 'Loose touches of colour suggest a mass of flowers behind the chair.'),
], ['Cleveland Museum of Art: Romaine Lacaux', 'https://clevelandart.org/art/1942.1065'])
A('CMA153927', 'Saint Mary Magdalen', 'The Magdalen lifts her eyes to heaven, wrapped in an ochre mantle beside a skull and a jar.\nSimon Vouet painted this soon after returning from Rome to serve Louis XIII. The single large figure close to us reflects Caravaggio, while the clear, rich colour suited French taste. A dark rock and open sky stand behind her.', [
    sp(0.488, 0.365, 0.09, 'Raised eyes', 'Her upward gaze towards heaven expresses both repentance and hope for forgiveness.'),
    sp(0.119, 0.73, 0.07, 'Skull', 'It reminds her that life and possessions soon pass away.'),
    sp(0.066, 0.814, 0.06, 'Ointment jar', 'The small lidded vessel is the saint’s traditional attribute in Christian art.'),
], ['Cleveland Museum of Art: Saint Mary Magdalen', 'https://clevelandart.org/art/1988.108'])
A('CMA103366', 'Elizabeth Beltzhoover Mason', 'A young woman in a high-waisted white gown and pearls sits with hands folded before a column.\nGilbert Stuart records the height of fashion around 1800, with cascading ringlets and a simple classical dress. With chin raised and eyes looking down, the sitter appears entirely sure of herself. A rosy curtain frames her.', [
    sp(0.503, 0.333, 0.1, 'Confident face', 'Rosy cheeks and a level gaze give her great poise.'),
    sp(0.486, 0.506, 0.08, 'Pearl necklace', 'A single strand of pearls gleams softly against her pale skin.'),
    sp(0.506, 0.887, 0.1, 'Folded hands', 'Her hands rest calmly one over the other across her lap.'),
], ['Cleveland Museum of Art: Elizabeth Beltzhoover Mason', 'https://clevelandart.org/art/1921.428'])
A('CMA97180', 'Portrait of Pope Sixtus IV', 'The pope, in a jewelled tiara and heavy cope, raises his hand in blessing before a green landscape.\nPedro Berruguete, a Spaniard who spent about ten years in Italy, painted him from life in Rome. White highlights make the gems and gold thread glitter. He rests one hand on a ledge as he meets the viewer.', [
    sp(0.625, 0.157, 0.1, 'Triple crown', 'The papal tiara is set with pearls and coloured stones.'),
    sp(0.149, 0.593, 0.08, 'Blessing', 'Two raised fingers bestow a blessing on whoever stands before him.'),
    sp(0.491, 0.647, 0.09, 'Jewelled clasp', 'A great jewelled ornament fastens the richly woven cope across his chest.'),
], ['Cleveland Museum of Art: Portrait of Pope Sixtus IV', 'https://clevelandart.org/art/1916.815'])
A('CMA150037', 'Pierrot in Criminal Court', 'The clown Pierrot slumps on a bench while Harlequin pleads for him and the judge dozes.\nThomas Couture borrowed stock characters of the theatre to mock the courts of his day. Pierrot is accused of stealing food, and the evidence lies scattered on the floor. The bare courtroom wall and a ticking clock set the scene.', [
    sp(0.447, 0.498, 0.1, 'Pierrot', 'In his loose white costume, the unhappy accused hangs his head.'),
    sp(0.671, 0.411, 0.09, 'Harlequin', 'His masked advocate throws up an arm in eloquent defence.'),
    sp(0.183, 0.274, 0.09, 'Sleeping judge', 'Behind the high wooden desk, the judge has quietly nodded off.'),
], ['Cleveland Museum of Art: Pierrot in Criminal Court', 'https://clevelandart.org/art/1980.250'])
A('CMA151257', 'View of the Gulf of Pozzuoli from Solfatara', 'A clear view stretches over fields and bays near Naples, framed by a pine and a flowering agave.\nThe German painter Philipp Hackert, who gave lessons to Goethe, was admired for minute accuracy. Pozzuoli, where Saint Paul once landed, lies in the middle distance. Goats graze in the shade while steam rises from the volcanic ground.', [
    sp(0.681, 0.344, 0.14, 'Flowering agave', 'Its tall flowering stalk cuts boldly across the clear, bright blue sky.'),
    sp(0.142, 0.215, 0.11, 'Umbrella pine', 'A broad dark crown frames the left of the scene.'),
    sp(0.854, 0.876, 0.08, 'Goats', 'A small herd rests in the foreground near the herdsman.'),
], ['Cleveland Museum of Art: View of the Gulf of Pozzuoli from Solfatara', 'https://clevelandart.org/art/1983.14'])
A('CMA108541', 'The Holy Family with Mary Magdalen', "Mary holds her child while Joseph offers a bowl of fruit and the Magdalen bends close.\nEl Greco cared more for spiritual intensity than for solid reality. Weightless figures, startling colour and a churning sky surround the Virgin, whose faraway look suggests that she foresees her son's fate. Cool blues and silvery highlights run through the draperies.", [
    sp(0.59, 0.188, 0.09, 'The Virgin', 'Her distant gaze meets the viewer with an air of quiet sorrow.'),
    sp(0.275, 0.49, 0.08, 'Fruit bowl', 'Joseph holds out the dish from which she feeds the child.'),
    sp(0.618, 0.459, 0.08, 'Christ child', 'The pale child seems almost to float upon his mother’s knee.'),
], ['Cleveland Museum of Art: The Holy Family with Mary Magdalen', 'https://clevelandart.org/art/1926.247'])
A('CMA135480', 'The Apple Seller', "A country girl offers apples to a seated family group in the dappled shade.\nThe woman is Aline, Pierre-Auguste Renoir's wife, and the boy in the straw hat may be their nephew. Soft, feathery strokes bind the figures into the sunlit wood. A small dog jumps up in the foreground to join them.", [
    sp(0.558, 0.344, 0.09, 'Aline', "In a straw hat, the artist's wife turns towards the apples."),
    sp(0.228, 0.689, 0.09, 'Apple basket', 'The young seller stoops to show the family her basket of red fruit.'),
    sp(0.368, 0.908, 0.09, 'Leaping dog', 'A lively little dog adds humour and movement in the foreground.'),
], ['Cleveland Museum of Art: The Apple Seller', 'https://clevelandart.org/art/1958.47'])
A('CMA128392', 'Edge of the Woods near L’Hermitage, Pontoise', 'Slender trees screen a few houses, and a man dozes on the sunlit forest floor beside a goat.\nCamille Pissarro painted this large landscape when he was desperately poor and finding few buyers. He built it from pure hues laid in systematic, slanting strokes. Greens of many shades fill almost the whole of the large canvas.', [
    sp(0.447, 0.504, 0.11, 'Houses', 'White walls and tiled roofs glimmer here and there between the trunks.'),
    sp(0.529, 0.81, 0.06, 'Goat', 'Seen from behind, the animal leads the eye into the wood.'),
    sp(0.661, 0.823, 0.06, 'Sleeper', 'A man dressed in blue lies resting on the sunlit grass.'),
], ['Cleveland Museum of Art: Edge of the Woods near L’Hermitage, Pontoise', 'https://clevelandart.org/art/1951.356'])

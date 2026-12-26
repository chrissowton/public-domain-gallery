# Batch 177: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA163043', 'Calliope, Muse of Epic Poetry', 'A young woman in white, crowned with laurel, rests an arm on a scroll and holds a trumpet among the clouds.\nCharles Meynier painted Calliope, eldest of the nine Muses, as one of a set of five works for a wealthy patron. Behind her stands a bust of Homer, the poet of the Iliad and the Odyssey, whose verse she is said to inspire.', [
    sp(0.458, 0.177, 0.06, 'Laurel wreath', 'A crown of green leaves marks her as a figure of poetry and fame.'),
    sp(0.785, 0.157, 0.08, 'Bust of Homer', 'The bearded head of the ancient epic poet watches over his muse.'),
    sp(0.643, 0.326, 0.06, 'Trumpet', 'The long golden instrument suggests the fame that great verse can spread.'),
], ['Cleveland Museum of Art: Calliope, Muse of Epic Poetry', 'https://clevelandart.org/art/2003.6.4'])
A('CMA161595', 'René-Charles Dassy and His Brother Jean-Baptiste-Claude-Amédé Dassy', 'Two bearded brothers in dark, fashionable clothes stand close together against a sombre green wall.\nHippolyte Flandrin painted them in 1850. Their careful dress announces social standing: one carries gloves and a stick, the other wears embroidered black velvet in a Greek style made popular by the Greek war of independence.', [
    sp(0.393, 0.25, 0.08, 'Younger brother', 'His level gaze meets the viewer directly from the left of the pair.'),
    sp(0.589, 0.177, 0.08, 'Elder brother', 'He stands a little behind, a hand tucked into his trouser pocket.'),
    sp(0.469, 0.511, 0.06, 'Gloved gesture', 'The hand with a ring holds his gloves against the dark coat.'),
], ['Cleveland Museum of Art: René-Charles Dassy and His Brother Jean-Baptiste-Claude-Amédé Dassy', 'https://clevelandart.org/art/2000.17'])
A('CMA162322', 'Mater Dolorosa (The Virgin Mary Mourning)', "A figure wrapped in violet and blue bends low in grief inside a plain wooden frame.\nGeorges-Daniel de Monfreid combined painting with low relief carving. This is the surviving piece of a larger Crucifixion in which Mary and Mary Magdalene flanked Christ, so the mourner's posture still turns toward a cross now missing.", [
    sp(0.161, 0.188, 0.07, 'Clutching hand', 'Pale fingers grip the edge of the frame as if for support.'),
    sp(0.268, 0.438, 0.08, 'Bowed head', 'The face is pressed forward, almost hidden beneath the heavy mantle.'),
    sp(0.67, 0.146, 0.07, 'Dedication', 'Lettering painted on the panel records the gift and the year 1897.'),
], ['Cleveland Museum of Art: Mater Dolorosa (The Virgin Mary Mourning)', 'https://clevelandart.org/art/2002.54'])
A('CMA172929', 'George Washington', 'Seen in strict profile, an elderly man with powdered hair wears a uniform with heavy gold epaulettes.\nThis likeness of George Washington was based on an engraving after Joseph Wright, and was once thought to be by Wright himself. Its painter is not known. The crisp side view recalls heads stamped on coins and medals.', [
    sp(0.483, 0.376, 0.1, 'Profile', 'The long nose and firm mouth are drawn as sharply as on a medal.'),
    sp(0.123, 0.779, 0.09, 'Epaulette', 'Thick gold fringe on the shoulder marks his rank as a general.'),
    sp(0.483, 0.626, 0.07, 'White stock', 'A ruffled linen neckcloth shines against the dark background and coat.'),
], ['Cleveland Museum of Art: George Washington', 'https://clevelandart.org/art/1921.2552'])
A('CMA112625', 'The Offering', "A dark-dressed mother holds a fair baby, while two boys bring a toy boat and a basket of fish.\nCharles Hawthorne painted this in Provincetown, where he ran a summer art school. He often portrayed the town's Portuguese fishing families, and here a modern household takes on the form of a Madonna and Child receiving gifts.", [
    sp(0.491, 0.209, 0.08, 'Young mother', 'A faint halo turns this Provincetown woman into a modern Madonna.'),
    sp(0.841, 0.866, 0.09, 'Basket of fish', 'Silvery catch is offered up in place of the traditional rich gifts.'),
    sp(0.155, 0.501, 0.08, 'Kneeling boy', 'In profile, the child holds his present and looks toward the baby.'),
], ['Cleveland Museum of Art: The Offering', 'https://clevelandart.org/art/1931.244'])
A('CMA118679', 'Lazarus and the Rich Man', "At the right a rich company dines beneath columns; on the ground, a starving man lies among dogs.\nJacopo Bassano shows the parable from Luke's gospel. The beggar Lazarus, whose sores the dogs came to lick, would be taken to heaven after death, while the feasting man who ignored him was sent to hell.", [
    sp(0.153, 0.619, 0.08, 'Lazarus', 'Thin and half clothed, the beggar rests against the ground at left.'),
    sp(0.366, 0.804, 0.08, 'Dog', 'The spaniel noses toward the sick man, showing more notice than anyone.'),
    sp(0.773, 0.216, 0.08, 'Rich man', 'Finely dressed at the table, he keeps his attention on his own company.'),
], ['Cleveland Museum of Art: Lazarus and the Rich Man', 'https://clevelandart.org/art/1939.68'])
A('CMA148966', 'The Boatyard', 'Hulls, timber and scaffolding crowd a pale beach where men and boys work under a grey sky.\nJean-Charles Cazin showed this view of a shipyard in his native Boulogne at the Paris Salon of 1876, the start of his official career. In the foreground a young worker melts tar over a smoky fire.', [
    sp(0.234, 0.742, 0.07, 'Tar pot', 'A boy tends the black pot over a small fire to seal seams.'),
    sp(0.753, 0.774, 0.11, 'Finished rowing boat', 'The pale curved hull dominates the right foreground among loose planks.'),
    sp(0.122, 0.226, 0.11, 'Ship frame', 'Ribs and props of a vessel under construction rise at the left.'),
], ['Cleveland Museum of Art: The Boatyard', 'https://clevelandart.org/art/1977.123'])
A('CMA142665', 'Mary Holland Bacher', 'A woman in a pale pink and white dress sits in a garden, a tennis racket resting across her lap.\nOtto Bacher painted his wife in 1891, in the Impressionist manner he took up after studying in Paris. Tennis was then one of the few sports women could play without being thought improper.', [
    sp(0.511, 0.219, 0.07, 'Serious face', 'Beneath a ribboned hat she looks straight out at the painter.'),
    sp(0.808, 0.772, 0.07, 'Tennis racket', 'The long wooden racket points down into the thick dark grass.'),
    sp(0.33, 0.71, 0.1, 'Flounced gown', 'Broken touches of pink, blue and white make the fabric sparkle.'),
], ['Cleveland Museum of Art: Mary Holland Bacher', 'https://clevelandart.org/art/1966.388'])
A('CMA109239', 'A Winter Sky', 'A blazing band of yellow and red light hangs over frozen marsh and dark trees.\nGeorge Inness concentrated on light and atmosphere, setting a warm sunset against a bleak, cold land. Pink and gold in the sky play against the blues of the frozen ground, and a flight of birds crosses the brightness.', [
    sp(0.447, 0.544, 0.06, 'Setting sun', 'A small red disc sinks just above the dark line of the horizon.'),
    sp(0.671, 0.265, 0.08, 'Flight of birds', 'Tiny dark shapes cross the pale opening in the evening clouds.'),
    sp(0.549, 0.809, 0.11, 'Frozen water', 'Cool blue ice reflects a little of the colour overhead.'),
], ['Cleveland Museum of Art: A Winter Sky', 'https://clevelandart.org/art/1927.388'])
A('CMA150017', 'Attributes of Music', 'A lute, a long wooden flute and pages of music lie together on a ledge in deep shadow.\nFrançois Bonvin, a painter linked with the Realist movement, designed this to hang above a door. It was one of a set standing for the arts, partnered by still lifes representing painting and sculpture.', [
    sp(0.386, 0.509, 0.07, 'Lute body', 'The warm brown wood and carved rose catch a gentle light.'),
    sp(0.407, 0.83, 0.08, 'Wooden flute', 'The long wooden pipe lies across the front, leading the eye along the stone ledge.'),
    sp(0.712, 0.377, 0.08, 'Sheet music', 'Curling pages of printed notes rise up behind the two instruments.'),
], ['Cleveland Museum of Art: Attributes of Music', 'https://clevelandart.org/art/1980.233'])
A('CMA174043', 'A Builder of Boats', 'A white-bearded craftsman sits in his workshop, tool in hand, with a dog asleep at his feet.\nJohn George Brown, born in England and working in America, favoured rural subjects as industry spread. This quiet figure with his hand tools offered a nostalgic contrast to the noise of factory production.', [
    sp(0.437, 0.235, 0.07, 'Old craftsman', 'His bald head and white beard stand out against weathered boards.'),
    sp(0.783, 0.822, 0.07, 'Sleeping dog', 'A brown dog dozes on the littered floor beside its master.'),
    sp(0.203, 0.287, 0.09, 'Bow saw', 'A red-framed saw hangs on the wall, ready for use.'),
], ['Cleveland Museum of Art: A Builder of Boats', 'https://clevelandart.org/art/1972.905'])
A('CMA136844', 'Self-Portrait', "A man with cropped hair and side whiskers turns toward us, holding a slender brush.\nLié Louis Périn, a clothier's son from Rheims, made his name in Paris painting miniatures for the aristocracy. A portrait of himself at life size let him show what he could do freed from that tiny scale.", [
    sp(0.41, 0.344, 0.08, 'Direct look', 'He studies the viewer as he must have studied his own reflection.'),
    sp(0.832, 0.824, 0.07, 'Painting hand', 'His fingers hold the slender brush lightly, proudly announcing his profession.'),
    sp(0.46, 0.553, 0.07, 'White cravat', 'A high knotted white neckcloth brightens the sober dark blue coat.'),
], ['Cleveland Museum of Art: Self-Portrait', 'https://clevelandart.org/art/1961.334'])
A('CMA150030', 'Armand Berton', "A man's face emerges from deep brown shadow, with little else visible but a white collar.\nEugène Carrière, associated with Symbolism, used an almost single colour to suggest a world of dream. His friend Armand Berton, also a painter, was deaf, and the hushed tones focus attention on his inner life.", [
    sp(0.413, 0.303, 0.09, 'Emerging face', 'Thin glazes let the features rise gradually out of the darkness.'),
    sp(0.594, 0.793, 0.05, 'White collar', 'One pale stroke of linen is the sharpest light in the picture.'),
    sp(0.181, 0.918, 0.08, 'Scratched name', "Carrière's own name is scraped faintly into the brown murk at lower left."),
], ['Cleveland Museum of Art: Armand Berton', 'https://clevelandart.org/art/1980.244'])
A('CMA143477', 'An October Day in the White Mountains', 'Red and gold autumn woods spread toward a long blue mountain under a wide, clear sky.\nJohn Frederick Kensett painted Mount Chocorua in New Hampshire from across the Saco River. After the railway improved in the early 1850s, the White Mountains drew many artists and tourists who came to commune with nature.', [
    sp(0.346, 0.424, 0.07, 'Mount Chocorua', 'The sharp rocky summit makes the peak easy to recognise from afar.'),
    sp(0.386, 0.707, 0.09, 'Autumn foliage', 'Crimson and orange crowns glow among the darker greens of the valley.'),
    sp(0.753, 0.895, 0.08, 'Rocky ledge', 'Pale boulders in the corner give the viewer a place to stand.'),
], ['Cleveland Museum of Art: An October Day in the White Mountains', 'https://clevelandart.org/art/1967.5'])
A('CMA129805', 'Abraham Welcoming the Three Angels', 'Winged visitors gather at a table spread with white cloth, attended by a turbaned old man beneath a tree.\nFrancesco Guardi painted this as one of a series, three of them on the life of Abraham. In Genesis he meets three men at midday, recognises them as angels, and offers them food and shelter.', [
    sp(0.214, 0.302, 0.08, 'Abraham', 'In turban and long robe, the host leans over to serve his guests.'),
    sp(0.58, 0.357, 0.07, 'Pointing angel', 'One visitor turns and gestures outward as he delivers his message.'),
    sp(0.092, 0.879, 0.08, 'White dog', 'A shaggy dog waits at the corner of the outdoor meal.'),
], ['Cleveland Museum of Art: Abraham Welcoming the Three Angels', 'https://clevelandart.org/art/1952.235.4'])
A('CMA124771', 'View near Newport', 'A rocky green point runs down to a calm bay under an even grey sky.\nJohn Frederick Kensett painted dozens of views along the coast around Newport, Rhode Island, in his last two decades. This is a quick sketch, probably made out of doors, that sets down the main shapes and colours of land and sea.', [
    sp(0.183, 0.401, 0.08, 'Wooded knoll', 'A clump of trees crowns the rocky headland on the left.'),
    sp(0.651, 0.584, 0.07, 'Far shore', 'A thin dark strip of land divides the water from the sky.'),
    sp(0.753, 0.802, 0.1, 'Still water', 'Smooth pale paint gives the bay the look of glass.'),
], ['Cleveland Museum of Art: View near Newport', 'https://clevelandart.org/art/1946.255'])
A('CMA163350', 'Self-Portrait', 'A young man in a white shirt and black waistcoat looks up from his drawing board, brush in hand.\nFrançois LePage came from a family of flower painters in Lyon, a city famous for flowered silk. The tiny blooms taking shape on his board show the delicacy and steady hand that his speciality demanded.', [
    sp(0.5, 0.313, 0.08, 'Steady eyes', 'He pauses in his work to fix the viewer with a calm look.'),
    sp(0.829, 0.824, 0.07, 'Brush and blossoms', 'The fine brush touches a flower painted on the small sheet.'),
    sp(0.882, 0.939, 0.06, 'Palette', 'Dabs of colour sit on a small white palette by his elbow.'),
], ['Cleveland Museum of Art: Self-Portrait', 'https://clevelandart.org/art/2004.17'])
A('CMA99446', 'John Browne', 'A man in a powdered wig and plum-brown suit sits with knees crossed against a dark background.\nJoseph Blackburn, a British painter working in colonial America, portrayed this Boston civic official around 1760. The hand slipped into the waistcoat was a stock pose of the day, meant to show composure and good breeding.', [
    sp(0.482, 0.209, 0.08, 'Powdered wig', 'White curls frame a smooth, confident face turned toward the viewer.'),
    sp(0.586, 0.511, 0.07, 'Hand in waistcoat', 'The tucked hand was a familiar sign of polite self-control.'),
    sp(0.338, 0.626, 0.06, 'Folded letter', 'A paper on the table hints at business and official duties.'),
], ['Cleveland Museum of Art: John Browne', 'https://clevelandart.org/art/1919.1019'])
A('CMA162397', 'Eva Meurier in a Green Dress', "A young woman in a striped green dress sits sideways in a cane chair before a flowered wall of olive.\nMaurice Denis painted his wife's sister, a gifted pianist, on a piece of an abandoned canvas. Traces of the earlier picture show at the edges, so she seems to surface from another painting.", [
    sp(0.571, 0.282, 0.09, 'Quiet face', 'She turns her eyes to the viewer with a reserved, thoughtful air.'),
    sp(0.391, 0.72, 0.07, 'Folded hands', 'Her elegantly arranged fingers allude to her skill at the keyboard.'),
    sp(0.195, 0.501, 0.07, 'White flowers', 'A few blooms float against the flat green behind her.'),
], ['Cleveland Museum of Art: Eva Meurier in a Green Dress', 'https://clevelandart.org/art/2002.92'])
A('CMA150119', 'Dante and Virgil Meeting the Shades of Francesca da Rimini and Paolo', "Two pale lovers float entwined in a trailing sheet, while two poets watch from the darkness.\nAry Scheffer drew on Dante's Inferno. Francesca, forced to marry Paolo's brother, was murdered with her lover by the jealous husband, and their souls are swept together through Hell as Dante and Virgil look on.", [
    sp(0.224, 0.312, 0.09, 'The lovers', 'Their faces and arms cling together even in punishment after death.'),
    sp(0.864, 0.339, 0.07, 'Dante', 'In a red hood, the living poet listens with visible sorrow.'),
    sp(0.458, 0.719, 0.09, 'Trailing drapery', 'A long white cloth sweeps around the figures and suggests endless motion.'),
], ['Cleveland Museum of Art: Dante and Virgil Meeting the Shades of Francesca da Rimini and Paolo', 'https://clevelandart.org/art/1980.40'])
A('CMA148312', 'Capri', 'A massive dark rock rises from a glassy sea beneath a sky flushed with pink.\nWilliam Stanley Haseltine, born in Philadelphia, loved painting coastal rocks on both sides of the Atlantic. This calm view is based on the volcanic crags at the uninhabited eastern end of Capri, off southern Italy.', [
    sp(0.58, 0.391, 0.11, 'Great rock', 'Every crack and ledge of the volcanic stack is closely observed.'),
    sp(0.946, 0.691, 0.04, 'Small boat', "A tiny craft with a few rowers gives a clear sense of the great rock's size."),
    sp(0.336, 0.593, 0.04, 'Distant ship', 'A faint sailing vessel rests far out on the horizon line.'),
], ['Cleveland Museum of Art: Capri', 'https://clevelandart.org/art/1975.4'])
A('CMA173542', 'Harvest on the Roman Campagna', 'Workers, haystacks and teams of horses spread across a broad golden plain below blue hills.\nJohn Gadsby Chapman spent much of his career in Italy and sold many scenes of its countryside to American visitors, painting about ten versions of this one. At the centre, horses thresh the grain by trampling it.', [
    sp(0.153, 0.737, 0.06, 'Haystack and tent', 'A rough shelter beside the stack gives the workers shade and rest.'),
    sp(0.549, 0.763, 0.06, 'Threshing horses', 'The animals circle together to tread the grain from the straw.'),
    sp(0.824, 0.5, 0.07, 'Blue mountain', 'A soft peak closes the view beyond the wide, warm fields.'),
], ['Cleveland Museum of Art: Harvest on the Roman Campagna', 'https://clevelandart.org/art/1915.688'])
A('CMA143769', 'The Continence of Scipio', 'A Roman commander stands on a platform before temple columns as a young woman in white kneels below.\nGiovanni Antonio Pellegrini tells a story of virtuous rule. After taking New Carthage in 209 BCE, Scipio was offered a beautiful captive as his prize, and instead returned her to the man she was to marry.', [
    sp(0.702, 0.292, 0.08, 'Scipio', 'Raised in red cloak and armour, he makes his generous judgment.'),
    sp(0.255, 0.605, 0.08, 'Kneeling captive', 'Dressed in white, the young woman bows before the victorious general.'),
    sp(0.602, 0.920, 0.07, 'Heaped treasure', 'Gleaming vessels on the ground were brought as ransom or tribute.'),
], ['Cleveland Museum of Art: The Continence of Scipio', 'https://clevelandart.org/art/1968.207'])
A('CMA99428', 'Hannah Wentworth Atkinson', 'A woman sits very upright in a gown of shimmering silver satin, trimmed with a blue ribbon.\nJoseph Blackburn painted the wife of the richest man in colonial New Hampshire. His skill with glossy fabric suited sitters who wished to display fashionable taste, and here the dress nearly outshines its wearer.', [
    sp(0.496, 0.188, 0.08, 'Composed face', 'Her direct look and faint smile suggest assurance and good sense.'),
    sp(0.43, 0.449, 0.06, 'Blue bow', 'A crisp ribbon at the bodice stands out against the pale silk.'),
    sp(0.391, 0.835, 0.1, 'Satin skirt', 'Broad highlights and deep folds make the expensive fabric gleam.'),
], ['Cleveland Museum of Art: Hannah Wentworth Atkinson', 'https://clevelandart.org/art/1919.1005'])
A('CMA128074', 'Café Wepler', 'A great restaurant glows with yellow and pink light behind rows of white tablecloths and empty chairs.\nÉdouard Vuillard painted the Wepler, a brasserie on the Place Clichy in Montmartre once popular with artists, around 1910 and reworked it in 1912. Flickering paint makes diners, mirrors and lamps merge into one shimmer.', [
    sp(0.447, 0.303, 0.09, 'Golden arches', 'Mirrored bays multiply the warm light across the back of the room.'),
    sp(0.61, 0.556, 0.07, 'Waiter', 'A pale figure moves among the tables, barely set apart from them.'),
    sp(0.244, 0.809, 0.09, 'Bentwood chairs', 'Dark curved chair backs make a lively rhythm in the foreground.'),
], ['Cleveland Museum of Art: Café Wepler', 'https://clevelandart.org/art/1950.90'])
A('CMA166783', 'The Death of Sophonisba', 'In a dim room a woman in russet drapery slumps over her table, a paper still in her hand.\nPierre Guérin tells the fate of Sophonisba, seized as booty by a Roman general. Urged by her husband to die with dignity, she has taken poison and writes a last message as it begins to work.', [
    sp(0.681, 0.421, 0.08, 'Bowed head', 'Her face sinks toward the table as strength leaves her.'),
    sp(0.838, 0.551, 0.07, 'Last letter', 'The sheet slips beneath her arm with the quill nearby.'),
    sp(0.802, 0.371, 0.05, 'Single lamp', 'A small flame lights the darkness and suggests a life going out.'),
], ['Cleveland Museum of Art: The Death of Sophonisba', 'https://clevelandart.org/art/2008.71'])
A('CMA155860', 'The Young Eastern Woman', "A woman in a green turban and patterned robe rests her hand on an open book and looks aside.\nFriedrich Amerling painted this in Vienna's taste for the exotic. The model is plainly a European in Turkish costume, but the glowing light and rich textiles evoke an imagined East that fascinated Western audiences.", [
    sp(0.492, 0.313, 0.09, 'Turban and curls', 'Folds of green silk frame her dark ringlets and steady face.'),
    sp(0.168, 0.699, 0.08, 'Open book', 'Her fingers rest on thick pages spread upon a carved stand.'),
    sp(0.492, 0.678, 0.1, 'Figured sleeve', "Gold and blue patterns show the painter's delight in fabric."),
], ['Cleveland Museum of Art: The Young Eastern Woman', 'https://clevelandart.org/art/1991.163'])
A('CMA172806', 'Autumn, a Wood Path', 'A narrow trail winds beneath arching trees ablaze with orange and red leaves.\nSanford Robinson Gifford painted several forest interiors. The dense canopy shuts out most of the sun, letting patches of light fall on the rough ground, and a lone walker can be made out far along the path.', [
    sp(0.438, 0.282, 0.08, 'Sky opening', 'A small window of pale blue draws the eye down the tunnel of branches.'),
    sp(0.388, 0.449, 0.06, 'Distant path', 'The walker is almost lost where the trail narrows into haze.'),
    sp(0.526, 0.918, 0.09, 'Lit ground', 'A splash of sunlight glints across wet rocks and fallen leaves.'),
], ['Cleveland Museum of Art: Autumn, a Wood Path', 'https://clevelandart.org/art/1922.220'])
A('CMA150694', 'Sylvia Gosse', 'A woman in a blue dress sits in profile against a bright flowered wall, her face built from dabs of colour.\nHarold Gilman painted his fellow artist Sylvia Gosse, an etcher known for being reserved. Thick strokes of pink, green and violet shape the head, while her downward look keeps her thoughts private.', [
    sp(0.444, 0.303, 0.09, 'Mottled face', 'Unexpected greens and mauves model the features with great liveliness.'),
    sp(0.246, 0.261, 0.07, 'Coloured shadow', 'Her head casts a blue shape on the pale papered wall.'),
    sp(0.382, 0.73, 0.11, 'Blue dress', 'Heavy paint gives the jacket weight against the light background.'),
], ['Cleveland Museum of Art: Sylvia Gosse', 'https://clevelandart.org/art/1982.125'])
A('CMA166505', 'Portrait of a Mother and Daughter', 'A young woman in white with a red kerchief clasps a little girl close within a dark oval.\nHenri-Pierre Danloux painted this around 1794. The loose hair bound in red signals sympathy with the French Revolution, which prized close family bonds and the important part of a mother in raising children.', [
    sp(0.355, 0.386, 0.08, 'Red kerchief', 'The scarlet headdress carries a political meaning as well as colour.'),
    sp(0.533, 0.574, 0.07, 'Child', 'The daughter peeps out from the shelter of the embrace.'),
    sp(0.558, 0.689, 0.08, 'Encircling arms', 'Clasped hands bind the two figures into one gentle group.'),
], ['Cleveland Museum of Art: Portrait of a Mother and Daughter', 'https://clevelandart.org/art/2008.286'])
A('CMA170510', 'Head of a Young Woman', 'A girl in a lace cap trimmed with flowers turns her head, her cheeks and lips warmly tinted.\nFrançois Boucher made this oil study early in his career, in the 1730s. It was once catalogued as a later imitation in the manner of Chardin, until a leading Boucher scholar confirmed it as a rare original.', [
    sp(0.687, 0.433, 0.08, 'Sideways glance', 'Her eyes slide toward something beyond the edge of the picture.'),
    sp(0.6, 0.167, 0.07, 'Flower trim', 'Small pink blooms and lace are touched in with quick strokes.'),
    sp(0.340, 0.531, 0.05, 'Pearl earring', 'A single pearl drop catches the light beside her warm cheek.'),
], ['Cleveland Museum of Art: Head of a Young Woman', 'https://clevelandart.org/art/2012.95'])
A('CMA153389', 'David: "Oh, that I had wings like a Dove!"', "A bearded man in dark robes sits on a terrace, gazing over mountains under a troubled sky.\nFrederic Leighton chose King David's darkest hour, after the death of his rebel son Absalom. His crown lies cast aside on the floor as he longs, in the words of Psalm 55, to fly away and be at rest.", [
    sp(0.275, 0.195, 0.07, 'Grieving king', 'His raised profile looks past the palace toward the open sky.'),
    sp(0.905, 0.859, 0.05, 'Discarded crown', 'The golden ring rests on the floor, its duties set aside.'),
    sp(0.726, 0.086, 0.05, 'Distant birds', 'A small flight of doves crosses the clouds beyond the hills.'),
], ['Cleveland Museum of Art: David: "Oh, that I had wings like a Dove!"', 'https://clevelandart.org/art/1986.74'])
A('CMA95275', 'Willows and Farmhouse at Sainte-Catherine-lès-Arras', 'Silvery willows lean over a still stream beside an old farmhouse under a soft grey sky.\nCamille Corot painted this in 1871 while staying near Arras in northern France. Feathery foliage flecked with light and quiet water show the gentle late manner that won him a wide and devoted public.', [
    sp(0.122, 0.37, 0.1, 'Old farmhouse', 'Steep weathered roofs and walls stand among the greenery at left.'),
    sp(0.814, 0.84, 0.06, 'Figure in red cap', 'A small person sits in the grass beside the water.'),
    sp(0.895, 0.346, 0.11, 'Pollard willow', 'A twisted trunk sends up thin branches dabbed with pale leaves.'),
], ['Cleveland Museum of Art: Willows and Farmhouse at Sainte-Catherine-lès-Arras', 'https://clevelandart.org/art/1916.1047'])
A('CMA137135', 'Portrait of Vincenzo Guarignoni', 'A bearded man in black with a small white collar turns to meet the viewer above an inscribed ledge.\nGiovanni Battista Moroni painted this member of a prominent family of Bergamo around 1572. The Latin lettering gives his name, his age of forty-five and the date, and his grave calm conveys dignity.', [
    sp(0.407, 0.292, 0.09, 'Thoughtful gaze', 'His dark eyes hold ours with a searching and reserved expression.'),
    sp(0.486, 0.49, 0.07, 'White collar', 'The crisp linen edge separates the face from the black doublet.'),
    sp(0.499, 0.962, 0.04, 'Inscription', 'Carved-looking capitals on the ledge record who he was and when.'),
], ['Cleveland Museum of Art: Portrait of Vincenzo Guarignoni', 'https://clevelandart.org/art/1962.1'])
A('CMA112626', 'The Supper at Emmaus', 'At a small table Christ lifts his eyes while breaking bread, and two men react in surprise.\nGiovanni Battista Piazzetta shows the moment when two disciples recognise that their unknown companion is the risen Christ. Hands and tableware are closely painted, while the background stays vague to heighten the drama.', [
    sp(0.254, 0.253, 0.08, 'Upturned face', 'Christ looks heavenward as he blesses and breaks the loaf.'),
    sp(0.6, 0.48, 0.08, 'Astonished disciple', 'The bearded man raises his hands as recognition suddenly dawns.'),
    sp(0.295, 0.72, 0.08, 'Food on the cloth', 'Bread and a plate of stalks are painted with careful attention.'),
], ['Cleveland Museum of Art: The Supper at Emmaus', 'https://clevelandart.org/art/1931.245'])
A('CMA148970', 'Singers', 'Four people make music in deep shadow, one playing a mandolin while the others sing with open mouths.\nThéodule Ribot belonged to the Realist movement, which looked at the lives of working people. Poor singers could be heard on the streets of Paris, though the theme also had a long history in art.', [
    sp(0.283, 0.23, 0.08, 'Lead player', 'The bearded man plucks his instrument and watches with a frown.'),
    sp(0.695, 0.24, 0.08, 'Full voice', 'The singer on the right throws back a head and opens wide.'),
    sp(0.206, 0.835, 0.08, 'Jug and book', 'An earthen pitcher and a closed volume sit at their feet.'),
], ['Cleveland Museum of Art: Singers', 'https://clevelandart.org/art/1977.127'])
A('CMA150353', 'Ruins of an Ancient City', 'Broken columns stand dark against an evening sky above a valley crowded with the remains of a city.\nJohn Martin imagined this scene of classical ruin. The close interest in ancient building looks back to neoclassicism, while the sudden plunge into a deep valley and the dramatic light are thoroughly Romantic.', [
    sp(0.142, 0.354, 0.12, 'Temple columns', 'A towering colonnade in shadow frames the view from the left.'),
    sp(0.732, 0.557, 0.09, 'Hilltop buildings', 'Arcaded structures catch the last light on the far cliff.'),
    sp(0.671, 0.835, 0.1, 'Sunken city', 'Arches and broken walls fill the valley floor far below.'),
], ['Cleveland Museum of Art: Ruins of an Ancient City', 'https://clevelandart.org/art/1981.13'])
A('CMA169614', 'Haverstraw Bay', 'White sails and small rowing boats rest on a wide, mirror-like river under a hazy pink sky.\nSanford Robinson Gifford painted the broadest stretch of the Hudson, about forty miles north of New York City. In the 1860s it was prime ground for catching shad, the work recorded here in the morning calm.', [
    sp(0.498, 0.777, 0.04, 'Fishing boat', 'A man stands in the small red-brown craft tending his work.'),
    sp(0.793, 0.626, 0.07, 'White sails', 'A cluster of boats glimmers along the far side of the bay.'),
    sp(0.346, 0.518, 0.08, 'Hazy hills', 'Mountains are only faintly tinted through the luminous morning air.'),
], ['Cleveland Museum of Art: Haverstraw Bay', 'https://clevelandart.org/art/2011.43'])
A('CMA108999', 'The Building of the Dam', 'Through a screen of slender trees, a pale construction site spreads beside a river.\nJulian Alden Weir painted the Scotland Dam, built between 1907 and 1909 on the Shetucket River near his summer home in Connecticut. The new dam would supply power to local people, his own family among them.', [
    sp(0.325, 0.452, 0.07, 'Crane and steam', 'A dark mast and engine mark the heart of the building works.'),
    sp(0.6, 0.603, 0.08, 'Excavated ground', 'Raw earth and timbers glare white in the summer sunshine.'),
    sp(0.132, 0.767, 0.09, 'Young trees', 'Thin trunks and speckled leaves half screen the labour from view.'),
], ['Cleveland Museum of Art: The Building of the Dam', 'https://clevelandart.org/art/1927.171'])
A('CMA148215', 'Landscape with Haywain', 'Workers load a cart among sheaves of grain above a broad river under heavy clouds.\nWorthington Whittredge painted this peaceful harvest at Dobbs Ferry on the Hudson in 1861, the year the Civil War began. An American flag by the farmhouse may be a quiet sign of support for the Union.', [
    sp(0.6, 0.809, 0.05, 'Haywain', 'A large farm cart piled high with cut grain pauses in the field.'),
    sp(0.366, 0.75, 0.06, 'Farmhouse', 'The house nestles among trees between the field and the river.'),
    sp(0.783, 0.316, 0.1, 'Rain clouds', 'Slanting grey streaks show showers falling far across the valley.'),
], ['Cleveland Museum of Art: Landscape with Haywain', 'https://clevelandart.org/art/1975.20'])
A('CMA173480', 'Apple Blossoms', 'A single gnarled branch bearing pink and white blossom is propped on a wooden tabletop.\nMartin Johnson Heade painted about 150 flower pieces in his long career and liked arranging bouquets, especially for his breakfast table. The plain wall and bare setting give every petal and leaf room to be seen.', [
    sp(0.353, 0.23, 0.09, 'Open blossoms', 'Flushed petals and tight buds cluster at the top of the branch.'),
    sp(0.572, 0.803, 0.07, 'Rough twig', 'Lichened bark contrasts with the delicate freshness of the flowers.'),
    sp(0.207, 0.783, 0.05, 'Fallen bloom', 'One flower lies on the table, a hint of passing time.'),
], ['Cleveland Museum of Art: Apple Blossoms', 'https://clevelandart.org/art/1915.687'])
A('CMA152532', 'An Aqueduct Near a Fortress', 'Tall trees stand before a long line of arches, with a fortress on the rocks beyond.\nJean-Victor Bertin often painted arcades in aqueducts and bridges. Some of his views were probably taken from nature, but this orderly composition of clear light, stone and foliage appears to be a product of his imagination.', [
    sp(0.075, 0.615, 0.08, 'Aqueduct arches', 'Slender stone piers march across the valley at an even rhythm.'),
    sp(0.692, 0.511, 0.07, 'Fortress', 'A block of pale walls crowns the height above the bridge.'),
    sp(0.075, 0.859, 0.05, 'Small figure', 'A lone walker in white gives scale to the trees and masonry.'),
], ['Cleveland Museum of Art: An Aqueduct Near a Fortress', 'https://clevelandart.org/art/1985.35'])
A('CMA148961', 'Princess Marie d’Orléans in Her Studio', 'A young woman in a grey-blue smock sits beside sculptures and models in a quiet studio.\nAry Scheffer portrayed his favourite pupil, the daughter of King Louis Philippe and a gifted sculptor. She holds a chisel as proof of serious work, and near her stands the model of her figure of Joan of Arc.', [
    sp(0.311, 0.209, 0.07, 'Royal sculptor', 'She pauses and turns a composed face toward her teacher.'),
    sp(0.575, 0.323, 0.08, 'Small models', 'Maquettes of figures and horses show works she has designed.'),
    sp(0.82, 0.271, 0.09, 'Carved figure', 'A larger pale sculpture stands on the right behind her bench.'),
], ['Cleveland Museum of Art: Princess Marie d’Orléans in Her Studio', 'https://clevelandart.org/art/1977.119'])
A('CMA137331', 'Landscape with a Church by a Torrent', "White water rushes over boulders below a church on a wooded bank and a sky of piled clouds.\nJacob van Ruisdael painted this around 1670. No record says how he meant such views to be read, but the rapids barring the way and the sawn logs may hint at life's passing and the hard road to salvation.", [
    sp(0.607, 0.48, 0.08, 'Church and spire', 'The building on the rise seems a refuge beyond the wild water.'),
    sp(0.243, 0.91, 0.11, 'Rapids', 'Foaming white water crashes among brown rocks all across the foreground.'),
    sp(0.728, 0.626, 0.06, 'Cut logs', 'Felled trunks lie in the middle distance, reminders of things ending.'),
], ['Cleveland Museum of Art: Landscape with a Church by a Torrent', 'https://clevelandart.org/art/1962.256'])
A('CMA144968', 'A Home in the Wilderness', 'A mountain glows red-gold at evening above a perfectly still lake lined with autumn trees.\nSanford Robinson Gifford painted Mount Hayes in New Hampshire and counted the picture among his finest. On the left shore a log cabin sits in a fresh clearing, where its people greet a man arriving by canoe with supplies.', [
    sp(0.498, 0.435, 0.11, 'Mount Hayes', 'The rounded summit is bathed in warm light against the clear sky.'),
    sp(0.254, 0.66, 0.04, 'Log cabin', 'A tiny pale dwelling marks the human foothold among the stumps.'),
    sp(0.498, 0.852, 0.1, 'Mirror lake', 'The water returns the colour of hills and sky almost unbroken.'),
], ['Cleveland Museum of Art: A Home in the Wilderness', 'https://clevelandart.org/art/1970.162'])
A('CMA156615', 'Women Working in a Field', 'Stooping figures in dark dresses and white caps labour across a rough field under a pale sky.\nWinslow Homer spent most of 1867 in France and probably painted this small oil sketch at Cernay-la-Ville in Picardy. It is one of nineteen paintings he made during that stay, brushed swiftly and boldly.', [
    sp(0.519, 0.423, 0.09, 'Bending women', 'The huddled group is built from broad patches of dark paint.'),
    sp(0.803, 0.481, 0.07, 'Lone gleaner', 'Another worker reaches to the ground a little apart on the right.'),
    sp(0.203, 0.231, 0.1, 'Earth slope', 'Thick dabs of green, brown and ochre describe the uneven ground.'),
], ['Cleveland Museum of Art: Women Working in a Field', 'https://clevelandart.org/art/1992.315'])
A('CMA117843', 'Boy in a Blue Coat', 'A boy with red lips and dark hair sits with folded hands against a deep blue background.\nGeorge Bellows painted this in July 1915 at Ogunquit, Maine, when rainy weather kept him indoors working on portraits. The sitter is unknown, one of more than 140 people he portrayed in a short career.', [
    sp(0.457, 0.303, 0.09, 'Pale face', 'Bold light and vivid lips give the child a startling presence.'),
    sp(0.693, 0.929, 0.07, 'Clasped hands', 'His hands rest together in his lap as he waits patiently.'),
    sp(0.388, 0.626, 0.1, 'Blue coat', 'Dark jacket and backdrop are laid in with sweeping wet strokes.'),
], ['Cleveland Museum of Art: Boy in a Blue Coat', 'https://clevelandart.org/art/1938.45'])
A('CMA93234', 'On the Beach, No. 3', 'A holiday crowd in pink, green and blue fills a shore beneath leafy trees, with boats on the water.\nMaurice Prendergast developed a style of rounded, thickly laid patches that reads like a woven tapestry. Ship, horse and donkey cart bring three ways of travelling into one festive seaside scene.', [
    sp(0.523, 0.404, 0.08, 'Sailing ship', 'Thin masts rise from the bay between the two groups of trees.'),
    sp(0.193, 0.536, 0.09, 'Riders', 'Children and animals move along the left side of the gathering.'),
    sp(0.671, 0.576, 0.08, 'Standing woman', 'A figure in pink with a wide hat anchors the busy group.'),
], ['Cleveland Museum of Art: On the Beach, No. 3', 'https://clevelandart.org/art/1926.1653'])
A('CMA151555', 'Still Life with Fish, Bread, and Kettle', 'A silvery fish leans against a copper vessel beside a crusty loaf, fruit, garlic and a glass bottle.\nLuis Meléndez, active mainly in Madrid, is regarded as the finest Spanish still-life painter of his century, though he lived much of his life in poverty. Strong light makes these plain foods monumental.', [
    sp(0.386, 0.213, 0.06, 'Fish eye', 'The staring eye and wet scales are observed with startling exactness.'),
    sp(0.712, 0.667, 0.1, 'Bread loaf', 'The floury crust swells into the light at the right.'),
    sp(0.447, 0.823, 0.06, 'Garlic', 'Papery white cloves are scattered along the front of the ledge.'),
], ['Cleveland Museum of Art: Still Life with Fish, Bread, and Kettle', 'https://clevelandart.org/art/1983.97'])

# Batch 183: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC80478', 'Mrs. James Mackie', 'A woman in a black off-shoulder gown sits in a red chair, her dark hair arranged in high glossy loops.\nThis companion to the portrait of her husband comes from the New York partnership of Waldo and Jewett. The pale face, shoulders and hands shine against the dark dress and drapery, giving her a poised and fashionable air.', [
    sp(0.532, 0.282, 0.09, 'Face and hair', 'Elaborate curls and a tall knot crown her calm face, a style much admired then.'),
    sp(0.39, 0.918, 0.09, 'Hands', 'She holds a soft white handkerchief lightly, a bright note against the black silk.'),
], ['Art Institute of Chicago: Mrs. James Mackie', 'https://www.artic.edu/artworks/80478'])
A('AIC61108', 'Woman in a Blue Dress', 'A rosy young woman in a bright blue patterned dress looks straight out beneath red drapery.\nThe portrait comes from the circle of William Matthew Prior, whose workshop offered quick, affordable likenesses in New England. Flat colour, firm outlines and careful little details of lace and jewellery give it a bold and cheerful charm.', [
    sp(0.457, 0.219, 0.1, 'Face', 'Smooth, simplified features and large eyes give her an open and direct expression.'),
    sp(0.472, 0.595, 0.07, 'Rose and lace', 'A small red rose is pinned at the middle of her white lace collar.'),
], ['Art Institute of Chicago: Woman in a Blue Dress', 'https://www.artic.edu/artworks/61108'])
A('AIC110752', 'Saint Salvi Church, Albi', 'A sunlit street in southern France leads toward a tall church tower of red brick.\nPoirot was a painter of architecture and stage views. He records stone, plaster and roof tiles with patient care, and a few small figures in doorways and shade give the quiet square a sense of daily life.', [
    sp(0.712, 0.175, 0.08, 'Brick tower', 'The round upper turret rises warm against the pale sky above the older stone.'),
    sp(0.938, 0.925, 0.07, 'Man in a doorway', 'A figure in a top hat leans by the green door at the right.'),
], ['Art Institute of Chicago: Saint Salvi Church, Albi', 'https://www.artic.edu/artworks/110752'])
A('AIC250452', 'A Farmhouse in the Bavarian Alps', 'A wooden farmhouse lies in a meadow below a blue mountain, framed by a tall autumn tree.\nDillis was a pioneer of painting out of doors in Germany. This small study catches warm evening light on foliage and pasture with quick, fresh touches, and lets the pale sky fill the upper part of the view.', [
    sp(0.442, 0.468, 0.09, 'Mountain', 'Its blue bulk rises beyond the trees and closes the valley in the distance.'),
    sp(0.407, 0.752, 0.06, 'Farmhouse', 'A low timber building with a broad roof rests quietly among the fields.'),
], ['Art Institute of Chicago: A Farmhouse in the Bavarian Alps', 'https://www.artic.edu/artworks/250452'])
A('AIC250451', 'Landscape near Chiusi, Tuscany', 'Pale boulders lie scattered across a brown valley ringed by bare hills and dark trees.\nDesgoffe, a pupil of Ingres, studied the Italian countryside directly. Clear outlines and firm masses give the rough ground a calm, ordered structure, while a thin blue ridge marks the far horizon under an open sky.', [
    sp(0.092, 0.669, 0.07, 'Boulders', 'Large weathered rocks are modelled with crisp light and shadow in the foreground.'),
    sp(0.651, 0.497, 0.09, 'Dark grove', 'A cluster of dense trees makes the strongest dark accent in the middle distance.'),
], ['Art Institute of Chicago: Landscape near Chiusi, Tuscany', 'https://www.artic.edu/artworks/250451'])
A('AIC250450', 'Staircase in the Park of Villa Chigi di Ariccia', 'Worn stone steps climb through twisted trees to an open doorway glowing with light.\nCalame, a Swiss landscape painter, visited Italy and worked in this famously wild park near Rome. Thick foliage and roots close around the stair, so that the bright opening at the top pulls the eye upward.', [
    sp(0.41, 0.428, 0.07, 'Doorway', 'A stone frame opens onto sky at the head of the shaded steps.'),
    sp(0.224, 0.689, 0.09, 'Old steps', 'Mossy and broken, they wind upward between rocks and roots.'),
], ['Art Institute of Chicago: Staircase in the Park of Villa Chigi di Ariccia', 'https://www.artic.edu/artworks/250450'])
A('AIC263516', 'Untitled (Lady with a Parakeet)', "A young woman in white with red ribbons holds a bright bird on her finger and reaches into a small box.\nCanzi painted with a smooth, exact finish. The carved window frame and climbing vine turn the portrait into a little scene, and the parrot's scarlet and blue plumage echoes the ribbons on her dress.", [
    sp(0.821, 0.407, 0.08, 'Parakeet', 'The brightly coloured bird perches on her raised finger and catches the eye.'),
    sp(0.834, 0.887, 0.07, 'Little box', 'Her other hand rests at an open red box filled with something pale.'),
], ['Art Institute of Chicago: Untitled (Lady with a Parakeet)', 'https://www.artic.edu/artworks/263516'])
A('AIC250454', 'On the Road to Nice', 'A winding road runs past rocky banks toward a wide plain and a distant town by the water.\nHuet was a leader of Romantic landscape painting in France. A great evening sky streaked with pink and gold sets the mood, and tiny riders on the road give a measure of the vast, open country.', [
    sp(0.417, 0.764, 0.06, 'Riders', 'Small travellers on horseback make their way along the sunlit track.'),
    sp(0.529, 0.326, 0.11, 'Evening sky', 'Soft clouds tinged with warm colour fill more than half the picture.'),
], ['Art Institute of Chicago: On the Road to Nice', 'https://www.artic.edu/artworks/250454'])
A('AIC250453', 'The Sand Pits, Hampstead Heath', 'Men and horses dig and load sand beneath a breezy sky on the heights outside London.\nLinnell, a friend of William Blake, was a close observer of nature. He records the raw yellow earth, rough grass and discarded timber with great precision, showing the heath as a place of hard daily work.', [
    sp(0.569, 0.351, 0.09, 'Cart and horses', 'A team waits by the sand face while labourers load the wagon.'),
    sp(0.844, 0.635, 0.09, 'Sunlit sand', 'The exposed yellow earth glows between patches of rough turf.'),
], ['Art Institute of Chicago: The Sand Pits, Hampstead Heath', 'https://www.artic.edu/artworks/250453'])
A('AIC44063', 'The Bird Catcher', 'A man in a red jacket stoops in a walled garden, busy with a net or snare on the paving.\nCouture was a celebrated teacher in Paris. In this small scene he turns from grand history to an everyday moment, setting the bright red figure against weathered walls, dense trees and a clouded sky.', [
    sp(0.834, 0.84, 0.07, 'Crouching man', 'His red coat is the warmest colour and marks him out in the shade.'),
    sp(0.325, 0.885, 0.06, 'Copper pot', 'A round vessel by the low wall gleams among the garden clutter.'),
], ['Art Institute of Chicago: The Bird Catcher', 'https://www.artic.edu/artworks/44063'])
A('AIC68784', 'Summer in the Catskills', 'Cattle graze across a bright green meadow below a long blue mountain and a luminous sky.\nInness painted this soon after the Civil War, when his work still had clear detail and broad space. Tall elms, a small barn and scattered herds give an image of peaceful, fertile country in high summer.', [
    sp(0.702, 0.752, 0.08, 'Cattle', 'Red and white cows wander over the sunlit slope in a loose group.'),
    sp(0.569, 0.43, 0.1, 'Blue mountain', 'The long ridge stretches across the horizon beneath bands of cloud.'),
], ['Art Institute of Chicago: Summer in the Catskills', 'https://www.artic.edu/artworks/68784'])
A('AIC120170', 'Self-Portrait', 'A bearded man sits back in a carved chair with a bottle in his hands and a thoughtful, lowered gaze.\nEastman Johnson shows himself not at the easel but in a private moment. Deep browns and greens surround the lit face, and a palette hanging on the wall quietly identifies the sitter as a painter.', [
    sp(0.616, 0.348, 0.09, 'Lowered gaze', 'His eyes drift downward, suggesting reverie or a weary pause.'),
    sp(0.945, 0.094, 0.05, 'Palette', "The painter's board hangs in the shadow at the upper right."),
], ['Art Institute of Chicago: Self-Portrait', 'https://www.artic.edu/artworks/120170'])
A('AIC59779', 'Portrait of a Lady', 'An elderly woman in black sits in a high armchair with folded hands and raises her eyes.\nThe work is attributed to Monticelli, admired for his rich, heavy paint. Warm reds behind her and strong light on face and hands give a solemn dignity to the quiet figure, with a book resting on her lap.', [
    sp(0.509, 0.167, 0.08, 'Raised eyes', 'She looks upward and aside, as though lost in memory or prayer.'),
    sp(0.589, 0.501, 0.08, 'Folded hands', 'Her clasped fingers rest over a book at the centre of the dark dress.'),
], ['Art Institute of Chicago: Portrait of a Lady', 'https://www.artic.edu/artworks/59779'])
A('AIC21165', 'The Conversation', 'Two young women in white summer dresses sit close together under a parasol in a garden.\nDesboutin, a painter and printmaker, was a familiar figure among the Impressionists in Paris. Black ribbons and lace stand out crisply against the pale gowns, and the leaning heads suggest an intimate exchange. The scene is leisurely.', [
    sp(0.494, 0.177, 0.11, 'Parasol', 'The frilled umbrella frames the head of the woman at the right.'),
    sp(0.216, 0.219, 0.07, 'Listening face', 'The dark haired woman turns attentively toward her companion. Her lips are parted.'),
], ['Art Institute of Chicago: The Conversation', 'https://www.artic.edu/artworks/21165'])
A('AIC27819', 'The Scullion', 'A grinning kitchen boy in a white cap stands holding a dish of food against a dark wall.\nRibot often painted cooks and kitchen helpers, in a manner inspired by Spanish masters. Strong light picks out the cap, face and platter, lending a humble young worker the presence of a grand portrait.', [
    sp(0.443, 0.125, 0.06, 'White cap', 'The tall cloth hat catches the light above his cheerful face.'),
    sp(0.702, 0.449, 0.07, 'Platter', 'He carries a plate of red food carefully before him.'),
], ['Art Institute of Chicago: The Scullion', 'https://www.artic.edu/artworks/27819'])
A('AIC111624', 'Spain', 'A boy waits in a sunny stable yard beside two donkeys, a barrel and worn stone walls.\nDomingo, born in Valencia, was known for lively small pictures painted with a quick brush. Hard southern light falls across the paving and the pale donkey, evoking the heat and simplicity of rural life.', [
    sp(0.549, 0.415, 0.09, 'Pale donkey', 'It stands patiently in the light, the brightest shape in the yard.'),
    sp(0.885, 0.503, 0.07, 'Boy', 'Bending his head, he is busy with something in his hands.'),
], ['Art Institute of Chicago: Spain', 'https://www.artic.edu/artworks/111624'])
A('AIC81510', 'Souvenir of Italy', 'Tall slender trees stand dark against a glowing evening sky, with a distant town beyond.\nCorot painted many such memories of Italy, made long after his visits. Soft feathery foliage and silvery light turn observation into reverie, and a small figure with animals on the path adds a note of pastoral calm.', [
    sp(0.472, 0.209, 0.12, 'Tall trees', 'Their feathery crowns form a lacy screen against the bright sky.'),
    sp(0.275, 0.877, 0.05, 'Figure', 'A small person with a touch of red walks along the shadowed path.'),
], ['Art Institute of Chicago: Souvenir of Italy', 'https://www.artic.edu/artworks/81510'])
A('AIC80567', 'Landscape', "A clear stream flows between steep rocky cliffs, past low wooden houses and dense green trees.\nOrdinaire came from the Jura and learned from Gustave Courbet, a family friend. Solid rocks, still water and a deep blue sky are painted with a plain strength that recalls his teacher's views of the region.", [
    sp(0.142, 0.625, 0.07, 'Houses', 'Simple roofs nestle beneath the trees beside the water at the left.'),
    sp(0.875, 0.375, 0.09, 'Cliff', 'A pale wall of rock rises sharply on the right side.'),
], ['Art Institute of Chicago: Landscape', 'https://www.artic.edu/artworks/80567'])
A('AIC80587', 'Meditation (Seated Woman)', 'A young woman in a pale flowing dress sits on the ground beside a pitcher, lost in thought.\nMonticelli built his pictures from thick, jewel-like dabs of paint. Gold, cream and red crowd around the figure against a greenish sky, so that the surface itself seems to shimmer with warm light.', [
    sp(0.627, 0.323, 0.08, 'Thoughtful face', 'She tilts her head and looks aside with a dreamy expression.'),
    sp(0.4, 0.71, 0.11, 'Dress', 'Thick strokes of cream and rose describe the spreading folds.'),
], ['Art Institute of Chicago: Meditation (Seated Woman)', 'https://www.artic.edu/artworks/80587'])
A('AIC86297', 'Two Boats in a Storm', 'Two small sailing boats battle a choppy sea under a heavy, swirling sky.\nDupré was one of the painters linked with Barbizon, and late in life turned often to the sea. Thick paint in olive and gold makes clouds and water seem to churn together around the dark sails. The sea looks cold and rough.', [
    sp(0.325, 0.604, 0.07, 'Near boat', 'Its dark brown sail leans hard before the wind. The waves slap it.'),
    sp(0.671, 0.322, 0.13, 'Storm clouds', 'Massed yellow and grey vapour fills the sky with restless movement.'),
], ['Art Institute of Chicago: Two Boats in a Storm', 'https://www.artic.edu/artworks/86297'])
A('AIC28086', 'James McNeill Whistler', "A man with a tall black hat, monocle and moustache leans by a rail above a misty river.\nGreaves, a Thames boatman's son, became Whistler's devoted follower in Chelsea. He shows his hero as a sharp dandy, with masts and the grey river behind, in the muted tones Whistler himself favoured.", [
    sp(0.486, 0.177, 0.09, 'Top hat', 'The tall glossy hat makes a bold dark shape at the top.'),
    sp(0.501, 0.355, 0.07, 'Monocle', "An eyeglass on a cord adds to the sitter's knowing stare."),
], ['Art Institute of Chicago: James McNeill Whistler', 'https://www.artic.edu/artworks/28086'])
A('AIC29401', 'Wooded Landscape', 'Sturdy tree trunks stand in deep shade beneath a canopy turning russet and gold.\nCourbet returned again and again to the forests of his native region. Paint laid on thickly gives weight to bark, leaves and earth, while a small opening of blue sky lets light into the dense wood.', [
    sp(0.214, 0.735, 0.09, 'Trunks', 'Pale bark catches the light against the darkness of the forest.'),
    sp(0.814, 0.331, 0.07, 'Patch of sky', 'A glimpse of blue and cloud breaks through at the right.'),
], ['Art Institute of Chicago: Wooded Landscape', 'https://www.artic.edu/artworks/29401'])
A('AIC14569', 'Two Lawyers', 'Two men in black robes and caps face each other, noses raised, in a close encounter.\nDaumier mocked the legal profession for decades in prints and paintings. With a few broad strokes he captures vanity and mutual suspicion, as each advocate seems certain of his own importance. The humour is sharp.', [
    sp(0.244, 0.298, 0.1, 'First lawyer', 'His tilted chin and half closed eyes suggest lofty self satisfaction.'),
    sp(0.712, 0.319, 0.1, 'Second lawyer', 'He leans in with a sharp, sly look beneath his cap.'),
], ['Art Institute of Chicago: Two Lawyers', 'https://www.artic.edu/artworks/14569'])
A('AIC90906', 'The Squirrel', 'A broken, mossy stump with a dark hollow rises among ferns and flowering shrubs.\nSeymour Joseph Guy, born in England, worked in New York and was known for scenes of childhood. Here he gives the forest floor minute attention, and the small animal of the title must be searched for among the roots.', [
    sp(0.452, 0.25, 0.11, 'Hollow', 'The deep opening in the old trunk draws the eye into darkness.'),
    sp(0.166, 0.146, 0.07, 'Blossoms', 'Pale flower clusters bloom among glossy leaves at the upper left.'),
], ['Art Institute of Chicago: The Squirrel', 'https://www.artic.edu/artworks/90906'])
A('AIC136190', 'Self-Portrait', 'A man with curling hair and a full grey moustache turns to face the viewer from a dark ground.\nHealy was among the most sought after American portrait painters, working in both Chicago and Paris. He records his own features with the same steady finish he gave to statesmen and society.', [
    sp(0.504, 0.282, 0.09, 'Direct look', 'Intent eyes meet the viewer over the sweeping moustache.'),
    sp(0.523, 0.410, 0.05, 'Sweeping moustache', 'The thick grey moustache curls outward and is painted with soft, separate strokes of light.'),
], ['Art Institute of Chicago: Self-Portrait', 'https://www.artic.edu/artworks/136190'])
A('AIC64772', 'Twilight in Italy', 'A broad plain stretches to the horizon beneath a high sky heaped with soft clouds.\nInness painted this during a stay in Italy. A dark foreground, a lone white building and a bare slender tree give scale to the immense space, while the fading light settles quietly over the fields.', [
    sp(0.478, 0.661, 0.04, 'Distant building', 'A small pale tower marks a point of rest on the flat plain.'),
    sp(0.885, 0.613, 0.09, 'Bare tree', 'Its thin pale branches reach up against the sky at the right.'),
], ['Art Institute of Chicago: Twilight in Italy', 'https://www.artic.edu/artworks/64772'])
A('AIC72951', 'J. Frank Currier (1843–1909)', 'A bearded man in a broad black hat looks out from deep brown shadow.\nDuveneck painted his fellow American while both were working in Munich. Bold, wet strokes model the face with great economy, leaving coat and background barely defined in the manner admired by their circle. The result is direct and vivid.', [
    sp(0.512, 0.397, 0.09, 'Face', 'Vigorous touches of warm paint bring the features forward from the dark.'),
    sp(0.512, 0.188, 0.11, 'Black hat', 'The wide brim casts shade and merges softly with the background.'),
], ['Art Institute of Chicago: J. Frank Currier (1843–1909)', 'https://www.artic.edu/artworks/72951'])
A('AIC64768', 'Delaware Valley', 'From a sloping hillside the view opens across a wide valley fading into hazy distance.\nInness was drawn to the Delaware River country. A single small figure stands on the rough grass, and layers of muted green, brown and blue draw the eye slowly toward the far horizon under a heavy sky.', [
    sp(0.631, 0.841, 0.05, 'Lone figure', 'A tiny person on the hillside gives a sense of the great distance.'),
    sp(0.224, 0.524, 0.08, 'River', 'A pale gleam of water winds through the valley at the left.'),
], ['Art Institute of Chicago: Delaware Valley', 'https://www.artic.edu/artworks/64768'])
A('AIC209910', 'Beached Fishing Boats', 'Fishing boats rest on wet sand at low tide beneath a dramatic evening sky.\nThe painting is attributed to Jules Noël, a painter of the coasts of Brittany and Normandy. Golden light breaks through dark clouds and is mirrored in the shallows, while small figures work around the hulls. The scene is calm.', [
    sp(0.366, 0.573, 0.1, 'Masts and hulls', 'The dark rigging stands out sharply against the glowing horizon.'),
    sp(0.61, 0.925, 0.07, 'Reflected light', 'A streak of gold lies across the wet sand in front.'),
], ['Art Institute of Chicago: Beached Fishing Boats', 'https://www.artic.edu/artworks/209910'])
A('AIC250455', 'Venice Seen from the Public Garden', 'A calm pale lagoon stretches toward the faint towers and domes of Venice.\nLecomte du Nouÿ is better known for detailed historical scenes. This sketch is all air and water, reducing the city to a thin violet silhouette between a soft sky and the milky green surface of the sea.', [
    sp(0.834, 0.475, 0.06, 'Bell tower', 'The tall campanile is the clearest landmark on the distant skyline.'),
    sp(0.285, 0.8, 0.12, 'Lagoon', 'Broad strokes of turquoise and white suggest the still, shining water.'),
], ['Art Institute of Chicago: Venice Seen from the Public Garden', 'https://www.artic.edu/artworks/250455'])
A('AIC86298', 'Study of a Cow', 'A brown and white cow stands tethered to a post in a flat green pasture.\nVan Marcke was a pupil of Constant Troyon and became famous for painting cattle. The animal fills the canvas with solid weight, its glossy hide set against a pale, cloudy sky and a low horizon.', [
    sp(0.285, 0.254, 0.07, 'Head', 'The cow turns to face the viewer with small horns and a white blaze.'),
    sp(0.173, 0.658, 0.07, 'Post and rope', 'A wooden stake holds the tether that keeps the animal in place.'),
], ['Art Institute of Chicago: Study of a Cow', 'https://www.artic.edu/artworks/86298'])
A('AIC136393', 'Indian Encampment', 'Tents glimmer faintly among dark trees beneath a deep amber sky.\nBlakelock, largely self-taught, travelled in the American West as a young man and later painted such scenes from memory. Layer upon layer of rich paint turns the camp into a quiet, dreamlike vision of dusk. The mood is hushed.', [
    sp(0.183, 0.703, 0.08, 'Tents', 'Pale conical shapes can just be made out in the gathering darkness.'),
    sp(0.254, 0.386, 0.1, 'Great tree', 'Its feathery silhouette stands out against the glowing sky. It towers over them.'),
], ['Art Institute of Chicago: Indian Encampment', 'https://www.artic.edu/artworks/136393'])
A('AIC64736', 'Autumn Woods', 'Slender trunks rise through a haze of brown and gold, with a small house among them.\nIn his last years Inness softened every outline, seeking mood above description. The warm glow of leaves and earth seems to fill the air, and the pale gable is a quiet focus within the wood.', [
    sp(0.356, 0.632, 0.06, 'Pale house', 'A light gable shines softly between the trunks at the left.'),
    sp(0.549, 0.884, 0.06, 'Cow', 'A reddish animal grazes, half lost in the brown undergrowth.'),
], ['Art Institute of Chicago: Autumn Woods', 'https://www.artic.edu/artworks/64736'])
A('AIC69137', 'Persons in Louis XV Costumes', 'Elegantly dressed figures in silks and powdered hair gather in a dim, richly coloured setting.\nMonticelli loved to imagine the courtly festivals of an earlier century. Flickers of red, gold and green emerge from deep brown shadow, so that the company seems half remembered, like a scene from the theatre.', [
    sp(0.498, 0.67, 0.07, 'Central lady', 'Her pale gown catches the light at the heart of the gathering.'),
    sp(0.631, 0.641, 0.08, 'Courtier', 'A standing gentleman bows toward the seated company. Silk catches the light.'),
], ['Art Institute of Chicago: Persons in Louis XV Costumes', 'https://www.artic.edu/artworks/69137'])
A('AIC57209', 'The August Moon', 'A pale full moon rises through pink cloud above long lines of breaking surf.\nRichards was admired for his exact studies of the Atlantic shore. The wet sand mirrors the sky, and each curling wave is observed closely, giving a serene record of a summer evening by the sea. The air is calm.', [
    sp(0.254, 0.387, 0.05, 'Moon', 'The small bright disc hangs low and throws its light toward the shore.'),
    sp(0.468, 0.681, 0.09, 'Breaking wave', 'White foam curls along the crest as the water rolls in.'),
], ['Art Institute of Chicago: The August Moon', 'https://www.artic.edu/artworks/57209'])
A('AIC64732', 'Threatening', 'A figure stands on a path in a dim field as dark weather gathers overhead.\nInness painted the tension before a storm. Greens and greys melt into one another, and a pale streak of light on the left is the only relief in a landscape that feels hushed and expectant.', [
    sp(0.248, 0.719, 0.05, 'Lone figure', 'A person in a light shirt waits on the path in the gloom.'),
    sp(0.061, 0.459, 0.07, 'Streak of light', 'A yellowish glow breaks the murk at the left edge.'),
], ['Art Institute of Chicago: Threatening', 'https://www.artic.edu/artworks/64732'])
A('AIC64745', 'The Moon at Night', 'A golden moon glows behind a slender tree, while a small red fire burns in the darkness below.\nThe late nocturnes of Inness ask for slow looking. Trunk, figures and ground emerge only gradually from the deep olive and brown, and the two points of light guide the eye. The night is deeply quiet.', [
    sp(0.325, 0.174, 0.05, 'Moon', 'The round yellow disc is the brightest thing in the whole picture.'),
    sp(0.803, 0.61, 0.05, 'Fire', 'A small red blaze flickers at the right near the ground.'),
], ['Art Institute of Chicago: The Moon at Night', 'https://www.artic.edu/artworks/64745'])
A('AIC111655', 'The Apple Market', 'Traders and buyers crowd a sandy quay by the Seine, with the towers of Notre Dame beyond.\nLépine was a gentle observer of Paris who showed at the first Impressionist exhibition. Baskets, barges and tiny figures are set down with light touches beneath a wide, pale sky. The city is busy.', [
    sp(0.883, 0.400, 0.06, 'Cathedral towers', 'The twin towers and slim spire rise above the old houses.'),
    sp(0.153, 0.826, 0.09, 'Market people', 'Workers bend over baskets of fruit on the open quay.'),
], ['Art Institute of Chicago: The Apple Market', 'https://www.artic.edu/artworks/111655'])
A('AIC64748', 'Sunlit Valley', 'A band of golden trees glows across a dark meadow under heavy blue clouds.\nThis is among the last works of George Inness. Light seems to pass briefly over the middle distance, while small figures in the field are almost absorbed into the deep greens of the land. The mood is solemn.', [
    sp(0.295, 0.464, 0.11, 'Golden trees', 'Rounded crowns catch a warm shaft of light in the middle distance.'),
    sp(0.681, 0.68, 0.05, 'Figure', 'A small person stands alone in the shadowed meadow. It faces the trees.'),
], ['Art Institute of Chicago: Sunlit Valley', 'https://www.artic.edu/artworks/64748'])
A('AIC47669', 'Harvest, Montclair, New Jersey', 'A man in a straw hat stands in an orchard meadow while a loaded hay wagon waits beyond.\nInness settled in Montclair and painted its fields again and again. A clouded sky and gnarled trees frame the quiet work of the season, rendered in soft, unified greens and browns. The day is grey and calm.', [
    sp(0.386, 0.74, 0.06, 'Farmer', 'He stands in the open grass with his back to the shadowed trees.'),
    sp(0.783, 0.699, 0.06, 'Hay wagon', 'A golden mound of hay is being gathered at the right.'),
], ['Art Institute of Chicago: Harvest, Montclair, New Jersey', 'https://www.artic.edu/artworks/47669'])
A('AIC25810', 'The Courtyard', 'A woman and a child occupy a narrow cobbled courtyard hemmed in by pale old walls.\nLépine found quiet poetry in the corners of Paris. Vines climb the house front, grey light falls from a cloudy sky, and the small figures give the enclosed space its scale and stillness. The scene is quiet.', [
    sp(0.427, 0.803, 0.06, 'Woman', 'She pauses in the yard in a dark dress and pale apron.'),
    sp(0.777, 0.856, 0.05, 'Child', 'A little figure sits by the wall near the doorway.'),
], ['Art Institute of Chicago: The Courtyard', 'https://www.artic.edu/artworks/25810'])
A('AIC899', 'The Tête-à-tête', 'Two tawny cows lie facing each other, horns lifted, against a plain dark ground.\nThe title jokes that the animals are having a private chat. Van Marcke, a celebrated painter of cattle, models their broad backs and soft muzzles with affectionate accuracy and warm light. The mood is restful.', [
    sp(0.437, 0.34, 0.07, 'Left cow', 'It turns its head toward its companion as if listening closely.'),
    sp(0.671, 0.34, 0.07, 'Right cow', 'Its pale face and curved horns answer the gaze opposite.'),
], ['Art Institute of Chicago: The Tête-à-tête', 'https://www.artic.edu/artworks/899'])
A('AIC111726', 'Mon Ancien Regiment', "A column of mounted cavalry rides along a muddy road as a man by the wayside salutes.\nDetaille was France's foremost painter of military life after the war of 1870. The title, meaning my old regiment, suggests that the watcher once served among these riders and remembers it with feeling.", [
    sp(0.458, 0.495, 0.06, 'Saluting man', 'A former soldier stands still and raises his hand as they pass.'),
    sp(0.732, 0.408, 0.11, 'Riders', 'Helmets and horses advance in close order along the wet road.'),
], ['Art Institute of Chicago: Mon Ancien Regiment', 'https://www.artic.edu/artworks/111726'])
A('AIC104106', 'Two Washerwomen Crossing a Small Park in Paris', 'Two working women with baskets of linen walk briskly across a pale, leaf-strewn square.\nRaffaëlli painted the ordinary people of Paris and its outskirts. Nervous, sketchy strokes and a high key of yellow and white convey the thin brightness of an autumn day and the movement of their skirts. The city feels airy.', [
    sp(0.588, 0.364, 0.1, 'Washerwomen', 'Side by side, they carry their bundles and talk as they walk.'),
    sp(0.197, 0.39, 0.05, 'Woman in black', 'A dark solitary figure passes near the trees at the left.'),
], ['Art Institute of Chicago: Two Washerwomen Crossing a Small Park in Paris', 'https://www.artic.edu/artworks/104106'])
A('AIC111669', 'Landscape with Sheep, Picardy', 'A shepherdess in a hooded cloak watches her flock drink beside a still pool.\nHarry Thompson was an English painter who worked in France. Thin young trees, rough pasture and reflections in the water are painted in sober tones that recall the Barbizon tradition of rural life. The evening is quiet.', [
    sp(0.183, 0.438, 0.09, 'Shepherdess', 'Wrapped against the cold, she stands quietly among the animals.'),
    sp(0.61, 0.635, 0.08, 'Drinking sheep', 'The flock lowers its heads to the water in the foreground.'),
], ['Art Institute of Chicago: Landscape with Sheep, Picardy', 'https://www.artic.edu/artworks/111669'])
A('AIC39690', 'Portrait of Charles Lawrence Hutchinson', 'A man in a dark suit sits in profile, holding a drawing, beneath a shelf of antiquities.\nHutchinson was a Chicago banker and a long serving president of the Art Institute. Melchers surrounds him with a Greek vase, bowl and statuette that speak of the collections he helped to build.', [
    sp(0.682, 0.157, 0.08, 'Profile', 'His steady sideways gaze gives the portrait a calm, reflective air.'),
    sp(0.117, 0.093, 0.09, 'Greek vase', 'An ancient painted vessel stands on the shelf at the upper left.'),
], ['Art Institute of Chicago: Portrait of Charles Lawrence Hutchinson', 'https://www.artic.edu/artworks/39690'])
A('AIC39652', 'Maria Sheldon Scammon', 'An older woman in black, with a long dark veil, sits with one hand resting on a book.\nZorn, a Swedish painter famous for his dashing brush, portrayed many Americans. Broad sweeps of black and a pale wall set off the carefully observed face and hand, giving the widow great presence.', [
    sp(0.563, 0.313, 0.09, 'Face', 'Framed by the veil, it looks out with composed and alert eyes.'),
    sp(0.288, 0.877, 0.08, 'Hand', 'Her ringed fingers touch a small book at the lower edge.'),
], ['Art Institute of Chicago: Maria Sheldon Scammon', 'https://www.artic.edu/artworks/39652'])
A('AIC75980', 'Portrait Study of a Man', 'A man in a grey overcoat sits with arms loosely crossed, a cigarette between his fingers.\nZorn could seize a likeness with a few confident strokes. The loose handling of the coat contrasts with the finer modelling of head and hands, against a deep background that pushes him forward. The pose is casual.', [
    sp(0.588, 0.282, 0.09, 'Face', 'Bright light on the brow and moustache catches an attentive expression.'),
    sp(0.163, 0.678, 0.08, 'Cigarette', 'The relaxed hand holds it casually, adding an air of informality.'),
], ['Art Institute of Chicago: Portrait Study of a Man', 'https://www.artic.edu/artworks/75980'])
A('AIC81568', 'Notre Dame de Paris', 'Two nuns walk along a wet quay as the great cathedral rises through autumn trees.\nRaffaëlli combines a famous monument with small incidents of street life. Broken strokes of grey, ochre and violet describe damp pavement, thinning leaves and stone under a soft overcast sky. The city is wet and hushed.', [
    sp(0.681, 0.241, 0.11, 'Cathedral', 'The towers and spire loom in pale detail beyond the river.'),
    sp(0.702, 0.604, 0.07, 'Two nuns', 'Their black habits make the strongest shapes against the shining pavement.'),
], ['Art Institute of Chicago: Notre Dame de Paris', 'https://www.artic.edu/artworks/81568'])
A('AIC56464', 'Portrait of Henry Field', "A bearded man in a black suit stands with one hand in his pocket against a warm brown ground.\nBonnat was the leading portrait painter of the French establishment. Field was a Chicago collector whose pictures came to the city's museum, and the sober dress keeps all attention on face and hands.", [
    sp(0.477, 0.219, 0.08, 'Face', 'Strong light gives the features a sculptural firmness. The beard is full.'),
    sp(0.354, 0.835, 0.07, 'Hand', 'His lowered fingers catch the light against the dark suit.'),
], ['Art Institute of Chicago: Portrait of Henry Field', 'https://www.artic.edu/artworks/56464'])
A('AIC222003', 'Les Oies', 'A flock of geese flaps, preens and dips in shallow water, with horses grazing on the far shore.\nPhilipsen brought Impressionist colour to Danish painting. Short strokes of blue, green and gold make the water sparkle, and each bird is given its own lively attitude. The scene is full of life.', [
    sp(0.336, 0.239, 0.1, 'Spread wings', 'One goose raises its wings, the most dramatic movement in the group.'),
    sp(0.346, 0.705, 0.07, 'Dipping bird', 'A goose lowers its head to the water near the front.'),
], ['Art Institute of Chicago: Les Oies', 'https://www.artic.edu/artworks/222003'])
A('AIC16502', 'Mill of Pont Maupuit', 'A stream tumbles over rocks past an old mill and waterwheel beneath bare autumn trees.\nGuillaumin was a founding member of the Impressionist circle and later loved the valley of the Creuse. Strong pinks, purples and blues give the cold season an unexpectedly rich colour. The air seems crisp.', [
    sp(0.854, 0.216, 0.09, 'Mill', 'The tall gabled building stands firmly on the bank at the right.'),
    sp(0.264, 0.761, 0.12, 'Rushing water', 'Dashes of white and blue describe the current breaking over stones.'),
], ['Art Institute of Chicago: Mill of Pont Maupuit', 'https://www.artic.edu/artworks/16502'])
A('AIC80450', 'Portrait of a Woman', 'A young woman in a wide flowered hat and black scarf gazes calmly from an ochre ground.\nCottet was known for sombre scenes of Brittany. Here he works lightly and decoratively, leaving much of the pale jacket thinly painted so that the dark hat and scarf frame the face. The mood is calm.', [
    sp(0.521, 0.427, 0.09, 'Face', 'Dark eyes and a faint smile give the sitter a quiet self-possession.'),
    sp(0.695, 0.282, 0.07, 'Flowered hat', 'A large pink bloom brightens the broad brim at the right.'),
], ['Art Institute of Chicago: Portrait of a Woman', 'https://www.artic.edu/artworks/80450'])
A('AIC49723', 'Old Age', 'An old man sits in a dim room, chin on hand, leaning on a stick.\nIsraëls was the leading painter of the Hague School, known for tender views of poverty and solitude. A single soft light reaches the face and hands, while everything else sinks into brown shadow. The mood is very still.', [
    sp(0.57, 0.282, 0.08, 'Weary face', 'Resting on his hand, it conveys patient and melancholy thought.'),
    sp(0.285, 0.584, 0.07, 'Stick', 'His fingers close around the staff that supports him. It leans slightly.'),
], ['Art Institute of Chicago: Old Age', 'https://www.artic.edu/artworks/49723'])
A('AIC74884', 'Landscape', 'A glowing break of cloud lights a shadowed path between dark masses of trees.\nWilliam Keith, born in Scotland, became a leading painter in California. In his later manner he used warm, deep tones and loose brushwork to suggest a meditative evening mood more than any particular place. The mood is solemn.', [
    sp(0.458, 0.331, 0.1, 'Break in the clouds', 'A patch of pale gold sky is the source of all the light.'),
    sp(0.336, 0.876, 0.09, 'Path', 'A faint track leads from the foreground into the darkness.'),
], ['Art Institute of Chicago: Landscape', 'https://www.artic.edu/artworks/74884'])
A('AIC95204', 'Mrs. Benjamin Franklin Ferguson', 'A dark haired woman in a black jacket and lace jabot smiles slightly at the viewer.\nIpsen, born in Boston, was a skilled portrait painter. The cascade of white lace is the brightest passage, contrasting with the sober dress and the softly mottled background behind her. The effect is elegant.', [
    sp(0.514, 0.292, 0.09, 'Face', 'Clear eyes and a gentle smile give her a warm, steady presence.'),
    sp(0.514, 0.640, 0.1, 'Lace jabot', 'Frills of white spill from a small brooch at the throat.'),
], ['Art Institute of Chicago: Mrs. Benjamin Franklin Ferguson', 'https://www.artic.edu/artworks/95204'])
A('AIC250457', 'Venice from the Riva looking toward the Piazzale San Marco', "The Doge's Palace glows rose in the sun beside the lagoon, under a deep blue sky.\nZiem made Venice his great subject and painted it for decades in rich, warm colour. A crowd gathers on the quay, and the pale domes of the Salute float in the distance. The day is clear.", [
    sp(0.834, 0.342, 0.09, "Doge's Palace", 'Its patterned wall blazes pink and orange in the low light.'),
    sp(0.163, 0.606, 0.06, 'Domes', 'The white church rises across the water at the left.'),
], ['Art Institute of Chicago: Venice from the Riva looking toward the Piazzale San Marco', 'https://www.artic.edu/artworks/250457'])
A('AIC147478', 'Sitges', 'White houses line a sandy beach where coopers work among barrels, with the sea at the right.\nRoig y Soler belonged to the group of Catalan painters who made Sitges a centre of outdoor painting. Sharp Mediterranean light bleaches walls and sand and casts crisp shadows. The sea is a deep blue.', [
    sp(0.386, 0.714, 0.08, 'Barrels', 'Men and casks busy the strip of shore in front of the houses.'),
    sp(0.539, 0.543, 0.05, 'Church', 'The tower of the town church stands at the far end of the beach.'),
], ['Art Institute of Chicago: Sitges', 'https://www.artic.edu/artworks/147478'])
A('AIC234960', 'Under the Cypress Trees at Corfu', 'Several people rest on the grass in the shade of tall cypresses above a blue sea.\nSargent painted this on holiday in Greece, far from his formal portrait commissions. Fluid strokes of green, blue and warm white capture dazzling light and the lazy ease of a hot afternoon. The mood is restful.', [
    sp(0.506, 0.873, 0.09, 'Sleepers', 'Figures in pale clothes stretch out together beneath the trees.'),
    sp(0.447, 0.353, 0.11, 'Cypress', 'The dense dark column of foliage fills the centre of the view.'),
], ['Art Institute of Chicago: Under the Cypress Trees at Corfu', 'https://www.artic.edu/artworks/234960'])
A('AIC80475', 'Ice-Bound Falls', 'A waterfall pours between snowbound rocks, with red buildings and wooded hills behind.\nLawson was one of The Eight, American painters who sought fresh subjects. He builds the winter scene with thick, textured strokes, finding blue, violet and green within the white of snow and ice. The air looks sharp and cold.', [
    sp(0.539, 0.588, 0.08, 'Falls', 'Foaming water rushes down between dark, snow-capped boulders. Spray rises below.'),
    sp(0.244, 0.333, 0.07, 'Red buildings', 'Long low structures give a warm note above the river.'),
], ['Art Institute of Chicago: Ice-Bound Falls', 'https://www.artic.edu/artworks/80475'])
A('AIC65912', 'Landscape no. 26', 'Blazing autumn trees cover a hill beneath bands of red land, blue water and white cloud.\nHartley painted the mountains of his native Maine with stitch-like strokes of intense colour. Rocks, foliage and sky are flattened into rhythmic layers, giving the landscape a bold, woven energy. The effect is vivid.', [
    sp(0.597, 0.689, 0.11, 'Autumn trees', 'Dabs of yellow and red crowd together across the slope.'),
    sp(0.461, 0.915, 0.08, 'Boulders', 'Pale outlined rocks anchor the bottom of the composition. They are thickly outlined.'),
], ['Art Institute of Chicago: Landscape no. 26', 'https://www.artic.edu/artworks/65912'])
A('AIC220730', "Study of Rocks in Pearson's Ravine", 'A tall grey rock stands among mossy boulders in the shade of a dense wood.\nDurand urged American painters to study nature directly, and made careful outdoor studies like this one. Cracks, lichen and ferns are recorded faithfully, with a soft light picking the stone out from the dark trees.', [
    sp(0.521, 0.417, 0.09, 'Standing rock', 'Its pale, fissured face is the clear centre of attention.'),
    sp(0.479, 0.814, 0.1, 'Mossy stones', 'Green growth spreads over the fallen rocks at its foot.'),
], ["Art Institute of Chicago: Study of Rocks in Pearson's Ravine", 'https://www.artic.edu/artworks/220730'])

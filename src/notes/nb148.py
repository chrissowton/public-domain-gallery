# Batch 148: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q119065457', 'Seaford, Sussex', 'Three children rest among the dunes above a long curving beach and a blue bay.\nWilliam Collins painted this view from Seaford Head in 1844. One child is carving a toy boat beside a Sussex trug. The harbour works at Newhaven soon changed this shore, stripping much of its sand and leaving shingle behind.', [
    sp(0.295, 0.826, 0.1, 'The children', 'Sprawled on the warm ground, they are busy with their own small tasks.'),
    sp(0.559, 0.509, 0.08, 'The headland', 'Pale cliffs run out to sea at the far end of the bay.'),
    sp(0.671, 0.702, 0.09, 'On the beach', 'Tiny figures and carts show people at work far below.'),
], 'https://en.wikipedia.org/wiki/Seaford,_Sussex_(painting)')
A('Q119076763', 'Thomas Combe', "An elderly man in a dark coat sits with a tabby cat stretched across his lap.\nJohn Everett Millais painted Combe, printer to Oxford University Press, in 1850, in about eight hours over four sittings. Combe had once sent the young artist and a friend a hamper of food. The arms above belong to a namesake who was Shakespeare's friend.", [
    sp(0.512, 0.25, 0.09, 'The sitter', 'White hair and dark brows frame a direct and patient gaze.'),
    sp(0.32, 0.803, 0.1, 'The cat', 'The tabby settles comfortably and sleepily under his two resting hands.'),
    sp(0.148, 0.25, 0.07, 'Coat of arms', 'A red shield with a helmet hangs against the dark background.'),
], 'https://en.wikipedia.org/wiki/Thomas_Combe_(Millais_painting)')
A('Q119077594', "Trajan's Arch, Ancona", 'A Roman arch stands high above a busy stretch of the Italian coast.\nClarkson Stanfield, once a sailor, painted this in 1851 from sketches made on an Adriatic voyage in 1838. The arch honours the emperor Trajan, while fishermen and traders go about their day on the shore beneath. It is a bright, clear day.', [
    sp(0.203, 0.268, 0.13, 'The arch', 'Tall, pale and solid, it rises clear against the cloudy sky.'),
    sp(0.437, 0.643, 0.1, 'Masts', "Beached boats and their tall spars crowd along the water's edge."),
    sp(0.519, 0.857, 0.09, 'On the shore', 'Figures in bright dress stop to talk among the stones.'),
], 'https://en.wikipedia.org/wiki/Trajan%27s_Arch,_Ancona')
A('Q119082660', 'Only a Lock of Hair', 'A young woman holds a tress of her dark hair to the scissors and looks away.\nJohn Everett Millais painted this around 1857. Hair kept in a locket often marked mourning, but since she cuts her own, this is more likely a love token, perhaps before a parting. The mood is quiet.', [
    sp(0.473, 0.334, 0.12, 'Her gaze', 'She looks to one side, lost in thought rather than in her task.'),
    sp(0.31, 0.553, 0.1, 'The scissors', 'Both hands meet where the small silver blades are about to close.'),
    sp(0.665, 0.543, 0.12, 'Lace collar', 'The crisp white pattern stands out against the russet and blue dress.'),
], 'https://en.wikipedia.org/wiki/Only_a_Lock_of_Hair')
A('Q119084060', 'The Houses of Parliament from Millbank', 'Towers rise through a hazy light above barges and mudbanks on the Thames.\nDavid Roberts painted this in 1861, the first of four river views ordered by the collector John Lucas. It shows the new Houses of Parliament before the Embankment changed this side of the river for good. The light is soft.', [
    sp(0.244, 0.376, 0.1, 'Victoria Tower', 'The great square tower dominates the whole misty skyline of Westminster.'),
    sp(0.702, 0.645, 0.08, 'A barge', 'A sailing barge sits on the calm water with its mast raised.'),
    sp(0.264, 0.716, 0.1, 'The old bank', 'Sheds, boats and busy workers crowd a rough and muddy waterfront.'),
], 'https://en.wikipedia.org/wiki/The_Houses_of_Parliament_from_Millbank')
A('Q119149189', 'The Drinking Place', 'A man on horseback waits while his horses lower their heads to a still pool under tall trees.\nStanhope Forbes, a leading painter of the Newlyn School, worked on this outdoors in Cornwall and showed it at the Royal Academy in 1900. It was bought for Oldham the following year.', [
    sp(0.501, 0.334, 0.07, 'The rider', 'He sits quietly in the saddle, letting the animals take their time.'),
    sp(0.382, 0.678, 0.1, 'White horse', 'Its neck stretches down to drink from the shallow water.'),
    sp(0.286, 0.856, 0.1, 'Reflections', 'Dark trunks and pale sky shimmer on the water in broken strokes.'),
], 'https://en.wikipedia.org/wiki/The_Drinking_Place')
A('Q119185618', 'Fitting Out, Mousehole Harbour', "Boats crowd a sunlit Cornish harbour while people work and rest along the quay.\nStanhope Forbes painted this in 1919 and made it his main work at that year's Royal Academy show. The crews and families of Mousehole get ready for the fishing, under a clear blue sky. The place feels busy.", [
    sp(0.193, 0.674, 0.09, 'A man with a sack', 'Loaded with his gear, he strides with purpose across the foreground.'),
    sp(0.844, 0.661, 0.08, 'Resting', 'Young women sit together on an upturned boat in the sun.'),
    sp(0.549, 0.254, 0.09, 'The crane', 'A tall timber hoist stands ready on the granite harbour wall.'),
], 'https://en.wikipedia.org/wiki/Fitting_Out,_Mousehole_Harbour')
A('Q119198420', 'On Paul Hill', "A pair of heavy horses climbs a steep lane, with Newlyn and its harbour spread out behind.\nStanhope Forbes painted this in 1922. Children come out of school onto the road, giving a hopeful picture of life after the war, while the town's war memorial stands in the distance. The air is bright.", [
    sp(0.264, 0.678, 0.1, 'The horses', 'Strong brown shoulders lean into the pull of the slope.'),
    sp(0.59, 0.652, 0.09, 'Schoolchildren', 'A lively group of youngsters spills out onto the sunny lane.'),
    sp(0.346, 0.333, 0.11, 'The harbour', 'Roofs and water stretch along the curve of the bay.'),
], 'https://en.wikipedia.org/wiki/On_Paul_Hill')
A('Q119499138', 'Water Meadows near Salisbury', 'Dark, heavy trees stand beside a stream under a sky full of moving cloud.\nJohn Constable painted this around 1820 while visiting his friend John Fisher. When he later sent it to the Royal Academy in 1830, one of the selectors called it a poor thing without knowing it was his.', [
    sp(0.356, 0.5, 0.14, 'The great tree', 'A broad, dense crown anchors the middle of the scene.'),
    sp(0.702, 0.214, 0.16, 'Clouds', 'Quick, thick strokes of paint give the sky its restless motion.'),
    sp(0.905, 0.821, 0.07, 'By the water', 'Small touches of bright colour suggest people down near the stream.'),
], 'https://en.wikipedia.org/wiki/Water_Meadows_near_Salisbury')
A('Q119749887', 'Lord Lynedoch', 'A white-haired general in a red coat stands holding a curved sword.\nThomas Lawrence showed this full-length portrait at the Royal Academy in 1817. Thomas Graham, made Lord Lynedoch, took up soldiering late and won the Battle of Barossa in 1811 during the war in Spain. He stands at ease but ready.', [
    sp(0.489, 0.219, 0.12, 'The face', 'Calm and alert, he looks out above a high black collar.'),
    sp(0.59, 0.407, 0.12, 'The sword', 'The long curved blade sweeps up across his scarlet coat.'),
    sp(0.421, 0.887, 0.13, 'Tall boots', 'Black boots and white breeches give him a firm stance.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Thomas_Graham')
A('Q119763365', 'Landscape, Hampstead', 'Old red-roofed farm buildings sit at the top of a patch of rough, grassy ground.\nJohn Everett Millais painted this small panel around 1848, probably while staying at North End in Hampstead. It is a rare early landscape by a painter soon famous for his figures. The view is modest and fresh.', [
    sp(0.407, 0.33, 0.12, 'The farmhouse', 'Warm red tiled roofs lean together against a cool cloudy sky.'),
    sp(0.824, 0.545, 0.08, 'Resting cows', 'Two brown and white animals lie at ease beyond the old fence.'),
    sp(0.305, 0.761, 0.16, 'Rough ground', 'Short strokes of green and ochre build up the scrubby heath.'),
], 'https://en.wikipedia.org/wiki/Landscape,_Hampstead_(Millais_painting)')
A('Q136069007', 'Arthur Wellesley as a Young Officer', 'A young man with powdered hair looks out calmly, wearing a red coat with silver braid.\nJohn Hoppner painted the future Duke of Wellington in 1795, when he was twenty-six, a lieutenant colonel just back from the campaign in Flanders. His fame in India and at Waterloo still lay ahead.', [
    sp(0.549, 0.303, 0.09, 'The face', 'A steady, slightly reserved look meets the viewer from the dark.'),
    sp(0.898, 0.616, 0.1, 'Epaulette', 'The silver fringe on his shoulder catches the light very brightly.'),
    sp(0.387, 0.657, 0.09, 'Silver braid', 'Rows of bright loops and buttons run down the front.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Arthur_Wellesley')
A('Q138650785', 'The Marquis de Lafayette', 'A tall man in a long brown coat stands bareheaded on open ground, holding his hat and cane.\nAry Scheffer, a long-time friend, first painted this likeness in 1819, and this version is dated 1823. Lafayette thought it the most faithful image of him, and it was widely copied. The mood is grave.', [
    sp(0.543, 0.177, 0.12, 'His face', 'He gazes off into the distance beneath a stormy sky.'),
    sp(0.279, 0.543, 0.11, 'Hat and cane', 'Plain civilian things replace the uniform of the old general.'),
    sp(0.667, 0.417, 0.14, 'The greatcoat', 'Its long, simple lines make the figure look monumental and calm.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lafayette_(Scheffer)')
A('Q139761335', 'The Earl of Clanwilliam', 'A dark-haired young man turns to face the viewer, wrapped in a cloak with a plum velvet collar.\nThomas Lawrence painted Richard Meade, 3rd Earl of Clanwilliam, a diplomat, in 1819, almost certainly in Vienna. The portrait was unknown to scholars until it was auctioned in 2021. It is lively and direct.', [
    sp(0.479, 0.344, 0.11, 'The eyes', 'Strong brows and a bright gaze give him a lively air.'),
    sp(0.479, 0.595, 0.14, 'Velvet collar', 'A sweep of plum colour leads the eye up to the face.'),
    sp(0.424, 0.501, 0.07, 'White collar', 'Crisp linen is dashed in with a few quick strokes.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lord_Clanwilliam')
A('Q140753316', 'Mary, Countess of Wilton', 'A woman in a red velvet gown sits beneath a sweep of red curtain.\nThomas Lawrence painted the countess in 1829, shortly before he died in January 1830. It was one of the last commissions he completed, and was later shown at the great Manchester art exhibition of 1857. Her pose is relaxed.', [
    sp(0.515, 0.332, 0.1, 'The countess', 'Dark curls and a small jewelled tiara frame her face.'),
    sp(0.395, 0.744, 0.11, 'Her hands', 'They rest in her lap, holding something white and soft.'),
    sp(0.289, 0.11, 0.1, 'The curtain', 'Its bright red folds frame her against a stormy evening landscape.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_the_Countess_of_Wilton')
A('Q141805346', "Gilbert à Becket's Troth", 'A young woman in white walks through a crowd of staring townspeople.\nGeorge John Pinwell painted this watercolour in 1872, after a poem by Robert Buchanan. A Saracen maiden who freed Gilbert has followed him to London knowing only his name; baptised Matilda, she marries him and becomes the mother of Thomas Becket.', [
    sp(0.397, 0.487, 0.13, 'The stranger', 'Her white dress picks her out among the dull browns around.'),
    sp(0.763, 0.643, 0.12, 'Children', 'Young onlookers gather round and point at her as she passes.'),
    sp(0.193, 0.468, 0.12, 'Onlookers', 'Townswomen turn from their places to watch with open curiosity.'),
], 'https://en.wikipedia.org/wiki/Gilbert_%C3%A0_Becket%27s_Troth_-_The_Saracen_Maiden_Entering_London_at_Sundown')
A('Q1241088', 'Supper at Emmaus', 'A pale Christ breaks bread at a table below a tall stone niche.\nRembrandt painted this in 1648. In the Gospel story two disciples walk with a stranger to Emmaus and only know him as the risen Jesus at supper. Soft light around his head marks the moment of recognition.', [
    sp(0.378, 0.574, 0.08, 'Christ', 'His gentle, weary face glows softly against the deep shadowed stone.'),
    sp(0.649, 0.626, 0.09, 'A disciple', 'The old man leans in, struck by what he now sees.'),
    sp(0.595, 0.48, 0.07, 'The servant', 'A boy sets down a dish, unaware of what is happening.'),
], 'https://en.wikipedia.org/wiki/Supper_at_Emmaus_(Rembrandt,_Louvre)')
A('Q15103953', 'Portrait of a Man', "A man with dark curls in a black coat looks past us, with fields and a blue sky behind him.\nHans Memling painted this small panel around 1470. The sitter's name is not known. Setting a sitter before open countryside, seen beyond a frame, was one of Memling's gifts to portrait painting.", [
    sp(0.432, 0.334, 0.14, 'The face', 'Very fine shading models the nose, the mouth and the firm chin.'),
    sp(0.101, 0.543, 0.09, 'Landscape', 'Tiny trees and buildings stretch far away into the blue distance.'),
    sp(0.374, 0.93, 0.06, 'His hand', 'His fingers rest at the lower edge, bringing him very close.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Man_(Hans_Memling)')
A('Q15805700', 'View of Haarlem with Bleaching Fields', 'Huge clouds fill the sky above a flat land with a great church on the horizon.\nJacob van Ruisdael painted this around 1670 to 1675, one of many views of his home town. White strips of linen lie out to bleach in the sun, and the church of St Bavo rises in the distance.', [
    sp(0.374, 0.668, 0.07, 'St Bavo', 'The great church stands tall above the low line of the town.'),
    sp(0.537, 0.772, 0.1, 'Bleaching fields', 'Long pale strips of cloth are spread across the grass.'),
    sp(0.537, 0.23, 0.2, 'The clouds', 'Heaped white masses of cloud take up most of the picture.'),
], 'https://en.wikipedia.org/wiki/View_of_Haarlem_with_Bleaching_Fields')
A('Q15880877', 'Countess Zofia Potocka', 'A young woman in white turns to look out from an oval of soft green.\nFranz Xaver Winterhalter painted her in 1870, the year she married Count Stefan Zamoyski. It was his second portrait of her, with flowers at her breast and in her curling hair. The effect is soft and elegant.', [
    sp(0.487, 0.282, 0.11, 'Her face', 'Calm and composed, she meets the viewer over her shoulder.'),
    sp(0.35, 0.553, 0.1, 'Dark lace', 'A black lace scarf falls softly across her pale bare shoulders.'),
    sp(0.312, 0.824, 0.09, 'Flowers', 'A small bright posy is tucked into her white wrap.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Zofia_Potocka')
A('Q16070498', 'The Prodigal Son', "Revellers lean together round a candlelit table, laughing and kissing.\nGerard van Honthorst painted this in 1622, using the strong light and shadow he learned from Caravaggio's example in Italy. It can be read as the Bible's wasteful son, and the man in blue may be the painter himself. The mood is noisy and warm.", [
    sp(0.234, 0.375, 0.09, 'A kiss', 'A woman leans close to the young man in blue.'),
    sp(0.376, 0.315, 0.06, 'The candle', 'One raised flame lights all the faces gathered round the table.'),
    sp(0.895, 0.3, 0.08, 'A smile', 'A young woman at the end looks on with amusement.'),
], 'https://en.wikipedia.org/wiki/Merry_Company_(Honthorst)')
A('Q131303096', 'Wellington Describing the Field of Waterloo', 'Two men in tall hats sit on horseback, one of them pointing across open country.\nBenjamin Haydon painted this around 1840. It imagines the Duke of Wellington showing George IV the battlefield in 1821, six years after the fight. The Duke rides his famous horse, Copenhagen. Other riders follow behind them.', [
    sp(0.254, 0.298, 0.08, 'Pointing', 'An outstretched arm directs attention back to the old fighting ground.'),
    sp(0.692, 0.203, 0.07, 'A second rider', 'A star shines on the dark coat of the other horseman.'),
    sp(0.122, 0.582, 0.08, 'Monument', 'A tall memorial column stands out clearly on the distant plain.'),
], 'https://en.wikipedia.org/wiki/The_Duke_of_Wellington_Describing_the_Field_of_Waterloo_to_George_IV')
A('Q131388678', 'The Duke of Wellington', 'The Duke stands in a scarlet coat loaded with stars, medals and gold cord.\nThomas Phillips painted him in 1814, shortly after he returned to London from war on the Continent. Lord Talbot ordered the portrait, and a mezzotint print spread the image the same year. The dark background sets off the colour.', [
    sp(0.461, 0.303, 0.1, 'The Duke', 'He looks off to one side with a composed and confident air.'),
    sp(0.598, 0.657, 0.11, 'Decorations', 'Orders from several grateful nations crowd across his broad scarlet chest.'),
    sp(0.149, 0.783, 0.12, 'Gold cord', 'Heavy gold braid loops in thick coils down from his shoulder.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_the_Duke_of_Wellington_(Phillips)')
A('Q17026334', 'A Young Archer', "A boy emerges from shadow holding a bow, with a quiver over his shoulder.\nGovert Flinck, a pupil of Rembrandt, painted this around 1639 to 1640. It is a tronie, a study of a character rather than a named portrait, and shows a young Black boy in an archer's costume.", [
    sp(0.455, 0.344, 0.12, 'His face', 'His lowered eyes give him a quiet and very thoughtful presence.'),
    sp(0.765, 0.355, 0.1, 'The quiver', 'A bundle of feathered arrows rises up behind his left shoulder.'),
    sp(0.342, 0.772, 0.1, 'The hands', 'He holds the wooden bow close against his chest with care.'),
], 'https://en.wikipedia.org/wiki/A_Young_Archer')
A('Q17064881', 'Dirck van Os', 'An old man sits facing us in a black robe, holding a tall cane.\nRembrandt painted Dirck van Os around 1658. The picture was once demoted to the work of followers, but cleaning in 2012 removed a lace collar and cross added later and showed it to be his own.', [
    sp(0.42, 0.23, 0.11, 'The face', 'Loose, rich layers of paint record every line of his age.'),
    sp(0.654, 0.689, 0.1, 'The cane', 'A jointed wooden staff gleams as it stands upright in his hand.'),
    sp(0.198, 0.814, 0.1, 'Resting hand', 'His pale fingers hang quite relaxed over the arm of the chair.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Dirck_van_Os')
A('Q123018111', 'Lord Byron', "A young poet turns his head aside, wrapped in a dark cloak with an open white collar.\nThomas Phillips painted this around 1813 to 1814, after Childe Harold had made Byron famous. His half-sister Augusta Leigh commissioned it, and Byron preferred it to the painter's portrait of him in Albanian dress.", [
    sp(0.511, 0.282, 0.11, 'The profile', 'Raised chin and distant look suit the image of a romantic poet.'),
    sp(0.463, 0.449, 0.11, 'Open collar', 'Loose white linen at the throat shows a careless, fashionable ease.'),
    sp(0.632, 0.93, 0.06, 'His hand', 'It rests very lightly on the ledge at the bottom edge.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lord_Byron')
A('Q123137373', 'Leopold I, King of the Belgians', 'A king in uniform stands full length beside a column and a billowing red curtain.\nFranz Xaver Winterhalter painted this in 1840. Leopold, a German prince, took the throne after the Belgian Revolution of 1830 and became the first King of the Belgians. A landscape opens to the left, and the whole design is grand and formal.', [
    sp(0.508, 0.219, 0.11, 'The king', 'He looks out calmly above gold epaulettes and a red sash.'),
    sp(0.54, 0.626, 0.11, 'The sword', 'His gloved hand rests on the hilt at his side.'),
    sp(0.161, 0.626, 0.11, 'Stone lion', 'A carved beast crouches at the foot of the steps.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Leopold_I_of_Belgium')
A('Q16612320', 'Titus at His Desk', 'A boy rests his chin on his hand and gazes past the papers on his desk.\nRembrandt painted his son Titus in 1655, when the boy was about thirteen. He seems to have stopped work to think, with the pen still ready and the inkpot hanging from his fingers. The mood is quiet.', [
    sp(0.5, 0.417, 0.12, 'Lost in thought', 'His wide dark eyes look up from under a soft red cap.'),
    sp(0.385, 0.574, 0.09, 'The papers', 'Loose sheets lie beneath his hand on the sloping desk.'),
    sp(0.769, 0.699, 0.09, 'Ink case', 'The dark case dangles over the edge of the wood.'),
], 'https://en.wikipedia.org/wiki/Titus_at_a_Lectern')
A('Q18508785', 'Portrait of a Stout Man', 'A heavy-faced man with cropped dark hair fills almost the whole small panel.\nThe painter known as the Master of Flémalle made this around 1425, with unflattering honesty. Some think the sitter is Robert de Masmines, a Burgundian knight, though this is not settled. The plain ground pushes the head forward.', [
    sp(0.413, 0.376, 0.15, 'The eyes', 'Small and sharp, they look alert and shrewd beneath heavy brows.'),
    sp(0.344, 0.572, 0.14, 'Mouth and chin', 'Every heavy fold of flesh is modelled without any softening at all.'),
    sp(0.516, 0.835, 0.2, 'Fur collar', 'A thick band of brown fur frames the short, broad neck.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Fat_Man')
A('Q18589381', 'Portrait of a Man Holding Gloves', "A man in a broad black hat and white collar holds his gloves at his side.\nRembrandt painted this on a mahogany panel in 1648. The sitter's name is lost. The plain dress and soft wall leave all the attention on his reddish beard and watchful face. It is a sober, direct likeness.", [
    sp(0.425, 0.282, 0.11, 'The face', 'Warm light picks out the eyes under the shade of the brim.'),
    sp(0.819, 0.918, 0.08, 'Gloves', 'Held loosely in one hand, they mark him out as a gentleman.'),
    sp(0.386, 0.438, 0.1, 'White collar', 'The bright linen and its tassels break up the mass of black.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Man_Holding_Gloves')
A('Q18655609', 'Self-Portrait in a Gorget', "A curly-haired young man turns from the shadows with a piece of armour at his throat.\nRembrandt painted himself like this around 1629, when he was in his early twenties and still in Leiden. The gorget, a metal neck guard, was a soldier's accessory he borrowed for effect. The effect is moody.", [
    sp(0.527, 0.397, 0.12, 'The face', 'Half lit and half lost in shadow, he studies the viewer.'),
    sp(0.36, 0.616, 0.09, 'The gorget', 'A small glint of steel shows just below the pale white collar.'),
    sp(0.347, 0.198, 0.11, 'Curls', 'Scratched and dragged wet paint suggests the soft, unruly head of hair.'),
], 'https://en.wikipedia.org/wiki/Self-Portrait_in_a_Gorget')
A('Q18683180', 'Portrait of a Man with a Carnation', 'A man with a lined face and a great fur hat holds up a few small flowers.\nThis panel of about 1436 is usually given to Jan van Eyck or his workshop. The sitter is unknown. He wears the medal of the Order of Saint Anthony, and carnations stood for love and marriage.', [
    sp(0.494, 0.355, 0.13, 'The face', 'Every crease and the large ears are recorded with close attention.'),
    sp(0.269, 0.866, 0.08, 'Carnations', 'He pinches the slender green stems between his finger and thumb.'),
    sp(0.389, 0.835, 0.07, 'The medal', 'A cross and small bell hang from a twisted chain.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Man_with_Carnation')
A('Q18032231', 'Portrait of a Young Woman', 'A young woman in black with a broad white collar smiles slightly out of the picture.\nFrans Hals painted her some time between 1655 and 1660. Her name is unknown; she may have been the wife of a Haarlem merchant. The brushwork is open and clearly visible. She seems at ease.', [
    sp(0.503, 0.344, 0.12, 'The smile', 'A faint and knowing expression plays gently about her closed mouth.'),
    sp(0.496, 0.563, 0.09, 'The ribbon', 'A small silvery bow ties the white tippet at the front.'),
    sp(0.462, 0.188, 0.08, 'White cap', 'A close coif, pinned with a pearl, frames her hair.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Young_Woman_(Hals;_Hull)')
A('Q17418641', 'The Fisher Boy', 'A boy with tousled hair and a red cap grins at the viewer with his arms folded.\nFrans Hals painted him around 1630, at life size. He carries a basket on his back, and behind him the dunes run down to the sea. Quick strokes give him energy, and the sky behind is wide and breezy.', [
    sp(0.516, 0.334, 0.11, 'The grin', 'His open, ruddy face seems caught in the middle of talking.'),
    sp(0.503, 0.751, 0.12, 'Folded arms', 'He hugs his arms across his jacket against the wind.'),
    sp(0.839, 0.657, 0.08, 'The sea', 'A strip of water and dune grass appears on the right.'),
], 'https://en.wikipedia.org/wiki/The_Fisher_Boy')

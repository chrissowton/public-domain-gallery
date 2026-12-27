# Batch 189: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435598', 'Portrait of a Man, Possibly a Botanist', 'An elderly man with a long white beard and black skullcap turns from his chair to face the viewer.\nHe holds spectacles and an open book with a drawing of a plant, which suggests a scholar of nature. The painting, attributed to David Bailly, describes wrinkled skin, fine hair and dark cloth with patient exactness.', [
    sp(0.486, 0.313, 0.09, 'Bearded face', 'Shrewd eyes and a soft white beard give him a thoughtful, lively presence.'),
    sp(0.838, 0.814, 0.08, 'Illustrated book', 'The open page shows a plant drawn in line, a clue to his interests.'),
], ['Metropolitan Museum of Art: Portrait of a Man, Possibly a Botanist', 'https://www.metmuseum.org/art/collection/search/435598'])
A('MET435631', 'George IV (1762–1830), When Prince of Wales', 'A young prince in a dark braided uniform and red sash leans lightly on his sword.\nBeechey was a favourite painter of the British royal family. The turbulent sky behind and the glitter of silver braid and star give the sitter a dashing, soldierly air that he was keen to cultivate.', [
    sp(0.593, 0.226, 0.08, 'Face and hair', 'Tousled powdered curls frame a profile turned proudly toward the distance.'),
    sp(0.589, 0.471, 0.1, 'Braided jacket', 'Rows of silver cord run across the chest beside a jewelled star.'),
], ['Metropolitan Museum of Art: George IV (1762–1830), When Prince of Wales', 'https://www.metmuseum.org/art/collection/search/435631'])
A('MET435632', 'Portrait of a Woman', 'A young woman in a high-waisted white dress and rose shawl sits against an evening landscape.\nBeechey painted fashionable sitters with soft, fluent brushwork. The plain classical line of the gown reflects the taste of the early nineteenth century, and she holds a straw fan loosely across her lap. The mood is tender.', [
    sp(0.441, 0.24, 0.08, 'Face', 'Curled hair bound with a dark band surrounds her rosy, composed features.'),
    sp(0.609, 0.751, 0.08, 'Fan', 'A woven fan rests in her hand against the pale fabric of the dress.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/435632'])
A('MET435691', 'Gossip', 'Elegantly dressed women chat around a small table in a bright drawing room with gilded chairs.\nBoldini made his name in Paris with small, sparkling scenes such as this. Quick flickering touches describe silks, porcelain and ornament, so that the whole surface seems to buzz with conversation. The effect is witty and gay.', [
    sp(0.654, 0.419, 0.07, 'Gossiping women', 'Two heads lean close together, sharing news over the tea things.'),
    sp(0.346, 0.615, 0.09, 'Spinning wheel', 'A woman in grey sits by a wheel in the midst of the talk.'),
], ['Metropolitan Museum of Art: Gossip', 'https://www.metmuseum.org/art/collection/search/435691'])
A('MET435704', 'A Limier Briquet Hound', 'A brown and white hunting hound stands alert in a woodland clearing, head raised as if listening.\nRosa Bonheur was one of the most celebrated animal painters of the nineteenth century. She observed anatomy closely, and the firm stance, loose skin and glossy coat make this a true portrait of a dog.', [
    sp(0.712, 0.222, 0.09, 'Head', 'The raised muzzle and attentive eye show a dog waiting for a command.'),
    sp(0.427, 0.543, 0.13, 'Coat', 'Liver-coloured patches break up the white, ticked hair of the body.'),
], ['Metropolitan Museum of Art: A Limier Briquet Hound', 'https://www.metmuseum.org/art/collection/search/435704'])
A('MET435773', 'The Weeders', 'Peasant women kneel to weed a field as the sun sinks, while one stands to stretch her back.\nBreton painted rural labour with grave dignity. The glowing sky turns the bent figures into dark, rounded shapes, and a thin crescent moon shows that the long working day is nearly over.', [
    sp(0.126, 0.461, 0.08, 'Standing woman', 'She pauses upright, her face turned toward the fading light.'),
    sp(0.689, 0.599, 0.07, 'Setting sun', 'A small red disc touches the horizon between the workers.'),
], ['Metropolitan Museum of Art: The Weeders', 'https://www.metmuseum.org/art/collection/search/435773'])
A('MET435774', 'A Peasant Girl Knitting', 'A girl in a white cap sits on a fallen branch in a shady orchard, intent on her knitting.\nBreton, who grew up in northern France, often showed country people at quiet tasks. The deep green shade surrounds her, and soft light picks out the cap, hands and bare feet.', [
    sp(0.446, 0.225, 0.08, 'White cap', 'Her lowered head in its pale cap is the brightest point in the shadows.'),
    sp(0.511, 0.407, 0.07, 'Knitting', 'Her hands work the needles close to her dark apron.'),
], ['Metropolitan Museum of Art: A Peasant Girl Knitting', 'https://www.metmuseum.org/art/collection/search/435774'])
A('MET435830', 'Catharine Lorillard Wolfe (1828–1887)', 'A woman in a cream satin gown trimmed with dark fur stands before a red wall.\nWolfe was a wealthy New York collector who later left her paintings and a fund to the Metropolitan. Cabanel, a favourite portraitist of fashionable society, gives her poise and lavishes great skill on the shimmering dress.', [
    sp(0.493, 0.217, 0.08, 'Face', 'Dark hair and a direct, calm gaze give her an assured presence.'),
    sp(0.619, 0.669, 0.11, 'Satin gown', 'Smooth highlights and soft folds convey the weight and sheen of the silk.'),
], ['Metropolitan Museum of Art: Catharine Lorillard Wolfe (1828–1887)', 'https://www.metmuseum.org/art/collection/search/435830'])
A('MET435832', 'Florentine Poet', 'A poet in a red hood recites to young listeners gathered on a carved marble bench.\nCabanel imagines life in Florence in the age of Dante. The bright costumes, pale stone and leafy setting make a graceful dream of the past, with a pair of lovers at its centre. The mood is tender.', [
    sp(0.285, 0.407, 0.07, 'Poet', 'He raises one hand as he speaks, leaning toward his audience.'),
    sp(0.588, 0.370, 0.08, 'Young couple', 'The pair sit close together, moved by the verses they hear.'),
], ['Metropolitan Museum of Art: Florentine Poet', 'https://www.metmuseum.org/art/collection/search/435832'])
A('MET435869', "Antoine Dominique Sauveur Aubert (born 1817), the Artist's Uncle, as a Monk", 'A heavily bearded man in a white hooded habit crosses his arms over his chest beneath a black cross.\nCézanne had his uncle pose in costume many times. Thick paint laid on with a palette knife builds the figure in solid slabs, a bold and rough method that shocked the taste of the day.', [
    sp(0.485, 0.333, 0.09, 'Face', 'Heavy brows and a dark beard are modelled in dense strokes.'),
    sp(0.510, 0.815, 0.12, 'Crossed arms', 'Broad hands lie folded across the white habit beside the cross.'),
], ["Metropolitan Museum of Art: Antoine Dominique Sauveur Aubert (born 1817), the Artist's Uncle, as a Monk", 'https://www.metmuseum.org/art/collection/search/435869'])
A('MET435905', 'The Ford', 'Travellers rest beside a calm river crossed by a distant bridge, under a soft evening sky.\nClaude Lorrain perfected the ideal landscape, composed from studies made around Rome. Great trees frame one side, while the light fades gently over water and hills toward a far horizon. The mood is one of calm and order.', [
    sp(0.342, 0.805, 0.08, 'Travellers', 'A small group in bright clothes pauses on the near bank.'),
    sp(0.652, 0.708, 0.06, 'Boat', 'A boat carrying passengers moves across the still water. It glides gently.'),
], ['Metropolitan Museum of Art: The Ford', 'https://www.metmuseum.org/art/collection/search/435905'])
A('MET435921', 'Mrs. James Pulham Sr. (Frances Amys, ca. 1766–1856)', 'A woman in a black silk dress and a tall plumed hat gazes to one side.\nConstable is famous for landscapes, but he also painted portraits for friends and patrons in Suffolk. Lively strokes describe ribbons, feathers and satin, giving the sitter warmth and a strong sense of character. The likeness is frank.', [
    sp(0.474, 0.323, 0.08, 'Face', 'Rosy cheeks and a steady sideways glance animate her expression.'),
    sp(0.549, 0.136, 0.1, 'Feathered hat', 'A checked crown and dark plumes make an imposing headpiece.'),
], ['Metropolitan Museum of Art: Mrs. James Pulham Sr. (Frances Amys, ca. 1766–1856)', 'https://www.metmuseum.org/art/collection/search/435921'])
A('MET435944', 'Portrait of a Man with Gloves', 'A bearded young man in a dark coat with a fur collar holds a pair of leather gloves.\nCorneille de Lyon, born in the Netherlands, specialised in small and vivid portraits for the French court and merchants of Lyon. The smooth green background sets off the finely painted face. The mood is reserved.', [
    sp(0.465, 0.234, 0.09, 'Face', 'Clear eyes and a trimmed beard are painted with delicate precision.'),
    sp(0.342, 0.896, 0.09, 'Gloves', 'His hands hold soft gloves, a sign of standing and good manners.'),
], ['Metropolitan Museum of Art: Portrait of a Man with Gloves', 'https://www.metmuseum.org/art/collection/search/435944'])
A('MET435980', 'Portrait of a Child', 'A young child in a black tunic and feathered hat leans an elbow on a support and looks aside.\nCorot painted portraits mainly for family and friends. The simple shapes, restrained colour and plain warm background give the little sitter a calm seriousness, without any show or sentiment. The effect is quiet.', [
    sp(0.479, 0.228, 0.09, 'Hat and face', 'A broad black hat with a dark plume frames the thoughtful face.'),
    sp(0.763, 0.585, 0.06, 'Resting hand', 'The relaxed fingers hang loosely from the bent arm. It looks soft.'),
], ['Metropolitan Museum of Art: Portrait of a Child', 'https://www.metmuseum.org/art/collection/search/435980'])
A('MET436030', 'Soap Bubbles', 'A boy slumps in an armchair and watches bubbles drift up past a desk piled with books.\nCouture revives an old theme in which bubbles stand for the shortness of life and fame. The laurel wreath on the wall and the neglected homework suggest daydreams of glory still to be earned.', [
    sp(0.336, 0.083, 0.05, 'Bubble', 'A thin shining sphere floats in the light and will soon burst.'),
    sp(0.898, 0.083, 0.07, 'Laurel wreath', 'The withering wreath hangs high, a traditional token of honour.'),
], ['Metropolitan Museum of Art: Soap Bubbles', 'https://www.metmuseum.org/art/collection/search/436030'])
A('MET436036', 'Johann (1498–1537), Duke of Saxony', 'A broad man in a black gown and plumed cap stands out sharply against a red ground.\nCranach served the Saxon court for decades and ran a busy workshop. Flat strong colour and crisp outlines give the duke a bold, emblematic presence, while his beard and hands are finely observed.', [
    sp(0.463, 0.23, 0.1, 'Face and cap', 'A heavy beard and a black feathered cap frame the pale features.'),
    sp(0.817, 0.835, 0.08, 'Hands', 'Ringed fingers meet at the lower edge of the dark robe.'),
], ['Metropolitan Museum of Art: Johann (1498–1537), Duke of Saxony', 'https://www.metmuseum.org/art/collection/search/436036'])
A('MET436040', 'Portrait of a Man with a Rosary', 'A young man in a black cap and fur-lined coat fingers a string of red beads.\nThis is an early portrait by Cranach, painted when his style was especially searching. The sharp profile of nose and lips, the glossy hair and the soft fur show a keen eye for individual detail.', [
    sp(0.526, 0.230, 0.09, 'Face', 'Long dark hair and an alert upward look give him an intent air.'),
    sp(0.53, 0.897, 0.08, 'Rosary', 'Coral-red beads pass through his fingers, a sign of private devotion.'),
], ['Metropolitan Museum of Art: Portrait of a Man with a Rosary', 'https://www.metmuseum.org/art/collection/search/436040'])
A('MET436092', 'Don Quixote and the Dead Mule', 'A thin knight on a pale horse rides through a barren valley and comes upon a fallen mule.\nDaumier returned many times to the story of Don Quixote by Cervantes. Loose, shadowy paint turns the rocks into a restless wilderness, with the small rider and his companion lost in its vastness.', [
    sp(0.770, 0.318, 0.08, 'Don Quixote', 'The upright lance and bony horse make the knight instantly recognisable.'),
    sp(0.268, 0.785, 0.07, 'Dead mule', 'The animal lies stretched across the stony path in the foreground.'),
], ['Metropolitan Museum of Art: Don Quixote and the Dead Mule', 'https://www.metmuseum.org/art/collection/search/436092'])
A('MET436093', 'The Drinkers', 'Two men sit at a small table under a tree, their heads bent over their wine.\nDaumier, known for his satirical prints, painted ordinary people with broad simplicity. Warm backlight reduces the figures to large dark masses, capturing the easy silence of companions at the end of a day. The mood is calm.', [
    sp(0.203, 0.418, 0.09, 'First drinker', 'He leans on the table, his profile edged with evening light.'),
    sp(0.538, 0.395, 0.08, 'Companion', 'The second man hunches forward in shadow over the table.'),
], ['Metropolitan Museum of Art: The Drinkers', 'https://www.metmuseum.org/art/collection/search/436093'])
A('MET436114', 'The Experts', 'Three monkeys dressed as connoisseurs peer solemnly at a landscape painting on an easel.\nDecamps used this comedy to mock the critics and judges who ruled on art in Paris. A spot of light falls on the serious faces, fine clothes and magnifying gestures of the self-important experts. The joke is sharp.', [
    sp(0.311, 0.265, 0.09, 'Monkey judges', 'Their grave expressions imitate learned men giving a verdict. One leans close.'),
    sp(0.6, 0.301, 0.1, 'Painting', 'The canvas under scrutiny shows a dramatic sky above a dark land.'),
], ['Metropolitan Museum of Art: The Experts', 'https://www.metmuseum.org/art/collection/search/436114'])
A('MET436178', 'Hamlet and His Mother', 'Hamlet, sword drawn, creeps toward a red curtain while his mother tries to hold him back.\nDelacroix loved Shakespeare and painted scenes from Hamlet repeatedly. The tense pose and glowing drapery capture the instant before the prince strikes at the hidden eavesdropper. It is a moment of great danger, painted with theatrical colour and energy.', [
    sp(0.324, 0.630, 0.07, 'Sword', 'The thin blade points toward the folds where someone is hiding.'),
    sp(0.664, 0.347, 0.07, 'Queen', 'She clutches at her son in alarm, her face pale under her crown.'),
], ['Metropolitan Museum of Art: Hamlet and His Mother', 'https://www.metmuseum.org/art/collection/search/436178'])
A('MET436214', 'Marie Rinteau, called Mademoiselle de Verrières', 'A woman in ivory satin with pink bows sits at a draped table holding a sheet of music.\nDrouais was one of the most fashionable portrait painters in the Paris of Louis XV. Towering powdered hair, feathers, pearls and lace are rendered with a smooth, porcelain-like finish. The effect is rich and refined.', [
    sp(0.514, 0.334, 0.08, 'Face', 'Her composed gaze meets the viewer beneath a tall powdered coiffure.'),
    sp(0.338, 0.772, 0.07, 'Sheet of music', 'She holds the pages lightly, a nod to her artistic pursuits.'),
], ['Metropolitan Museum of Art: Marie Rinteau, called Mademoiselle de Verrières', 'https://www.metmuseum.org/art/collection/search/436214'])
A('MET436239', 'Anne Elizabeth Cholmley (1769–1788), Later Lady Mulgrave', 'A young woman with a great cloud of powdered curls looks out from a painted oval.\nGainsborough Dupont was the nephew and assistant of Thomas Gainsborough and worked closely in his manner. Feathery, rapid brushwork makes the hair and lace seem light and full of movement. The portrait has a soft, youthful charm.', [
    sp(0.527, 0.296, 0.09, 'Face', 'Bright eyes and a faint smile give her a gentle, open look.'),
    sp(0.651, 0.872, 0.08, 'Hand', 'Her fingers rest against the dark wrap at her breast.'),
], ['Metropolitan Museum of Art: Anne Elizabeth Cholmley (1769–1788), Later Lady Mulgrave', 'https://www.metmuseum.org/art/collection/search/436239'])
A('MET436260', 'Study Head of an Old Man with a White Beard', 'An old man with a long white beard bows his head, his eyes lowered in thought.\nVan Dyck painted this as a young artist in Antwerp. Such head studies were kept in the studio and reused for saints and apostles, and the fluid strokes of the beard show dazzling skill.', [
    sp(0.474, 0.286, 0.08, 'Lowered face', 'The furrowed brow and ruddy cheek are built with lively touches.'),
    sp(0.557, 0.610, 0.12, 'White beard', 'Long flowing strands are swept down with a loaded brush.'),
], ['Metropolitan Museum of Art: Study Head of an Old Man with a White Beard', 'https://www.metmuseum.org/art/collection/search/436260'])
A('MET436318', 'Mirope Savati Gaye', 'A woman in a black gown stands turned to one side against a deep green-black ground.\nFortuny, a brilliant Spanish painter who worked in Rome, is better known for sunlit scenes. Here he limits himself to sombre colour, letting the pale face, collar and hands glow quietly. The effect is grave and elegant.', [
    sp(0.505, 0.286, 0.08, 'Face', 'Dark eyes look steadily over her shoulder toward the viewer.'),
    sp(0.584, 0.799, 0.06, 'Hand', 'A slender hand lies against the folds of the black skirt.'),
], ['Metropolitan Museum of Art: Mirope Savati Gaye', 'https://www.metmuseum.org/art/collection/search/436318'])
A('MET436319', 'The Cascade', 'A fountain of falling water sparkles below dark trees and an old colonnade, watched by small figures.\nFragonard had studied the gardens of Italy as a young man. Golden light and soft foliage turn the park into an enchanted place, at once grand in scale and intimate in mood. The mood is magical.', [
    sp(0.487, 0.751, 0.08, 'Cascade', 'A veil of water drops into the basin in a pale mist.'),
    sp(0.501, 0.887, 0.05, 'Visitors', 'Tiny people pause by the railing to enjoy the sight.'),
], ['Metropolitan Museum of Art: The Cascade', 'https://www.metmuseum.org/art/collection/search/436319'])
A('MET436419', 'The Arab Falconer', 'A rider on a rearing dark horse lifts his arm high to send a falcon into a clouded sky.\nFromentin travelled in Algeria and wrote as well as painted about what he saw. The flying cloak, taut reins and wind-blown clouds give the scene a sense of speed and exhilaration.', [
    sp(0.662, 0.229, 0.07, 'Falcon', 'A bird perches on the raised glove while another climbs above.'),
    sp(0.417, 0.566, 0.11, 'Horse', 'The mount leaps forward with its mane and tail streaming.'),
], ['Metropolitan Museum of Art: The Arab Falconer', 'https://www.metmuseum.org/art/collection/search/436419'])
A('MET436420', 'Arabs Crossing a Ford', 'Horsemen wade across a shallow river below wooded slopes and a rocky mountain.\nFromentin made North Africa his chief subject after several journeys to Algeria. Small touches of red and white on the riders sparkle against the warm browns of water and earth. The scene is lively, yet the wide sky keeps it calm and spacious.', [
    sp(0.658, 0.715, 0.08, 'White horse', 'A rider on a pale mount splashes through the middle of the stream.'),
    sp(0.786, 0.363, 0.1, 'Mountain', 'A craggy peak rises in soft blue behind the travellers.'),
], ['Metropolitan Museum of Art: Arabs Crossing a Ford', 'https://www.metmuseum.org/art/collection/search/436420'])
A('MET436484', 'Tiger and Cubs', 'A tigress lies at the mouth of a dark cave with her cubs, raising her head to watch.\nGérôme studied big cats from life in Paris and painted them with smooth, exact detail. The still pool below reflects a cub, and the deep shadow makes the striped coat glow. The scene is tense.', [
    sp(0.681, 0.574, 0.08, 'Tigress', 'Her calm, level stare warns that she is on guard.'),
    sp(0.702, 0.945, 0.05, 'Reflection', 'A small furry face appears again in the water below.'),
], ['Metropolitan Museum of Art: Tiger and Cubs', 'https://www.metmuseum.org/art/collection/search/436484'])
A('MET436491', 'Selvaggia Sassetti (born 1470)', 'A young woman with fair curls and a coral necklace is framed against a black ground.\nShe was a daughter of a Florentine banker who was an important patron of the Ghirlandaio workshop. The clear outlines and simple pose reflect the elegant taste of Florence in the later fifteenth century.', [
    sp(0.417, 0.279, 0.08, 'Face', 'Wide eyes and ringlets give the sitter a fresh, attentive look.'),
    sp(0.417, 0.607, 0.06, 'Coral necklace', 'Red beads and a jewelled pendant stand out against pale skin.'),
], ['Metropolitan Museum of Art: Selvaggia Sassetti (born 1470)', 'https://www.metmuseum.org/art/collection/search/436491'])
A('MET436551', 'Ferdinand VII (1784–1833), When Prince of Asturias', 'A young prince in a silvery silk coat with sashes and orders is set within a painted oval.\nGoya was first painter to the Spanish court. He made this study while preparing a large group portrait of the royal family, brushing in the glittering costume with great freedom. The effect is splendid.', [
    sp(0.500, 0.316, 0.08, 'Face', 'The heir to the throne looks out with a guarded expression.'),
    sp(0.561, 0.622, 0.09, 'Sash and orders', 'Bands of blue, white and red carry the marks of royal rank.'),
], ['Metropolitan Museum of Art: Ferdinand VII (1784–1833), When Prince of Asturias', 'https://www.metmuseum.org/art/collection/search/436551'])
A('MET436556', 'Country House near the Water', 'A tall brick house with a tower rises beside a broad river, with boats drawn to the bank.\nVan Goyen was a leading painter of the Dutch countryside. Working with a narrow range of browns and greys, he let a vast, cloudy sky and reflective water set the mood. The scene is still.', [
    sp(0.766, 0.373, 0.08, 'Tower', 'The pointed turret is the highest point, silhouetted against the clouds.'),
    sp(0.249, 0.849, 0.08, 'Boats', "Figures busy themselves with small craft at the water's edge."),
], ['Metropolitan Museum of Art: Country House near the Water', 'https://www.metmuseum.org/art/collection/search/436556'])
A('MET436557', 'The Pelkus Gate near Utrecht', 'A lone old gate tower stands beside still water, with a church spire and boats beyond.\nVan Goyen often placed real buildings in imagined surroundings. The quiet silvery tones, long reflections and towering sky give this modest stretch of river a feeling of great space and calm. The air feels still.', [
    sp(0.253, 0.509, 0.09, 'Gate tower', 'The weathered brick tower looms over the river at the left.'),
    sp(0.828, 0.822, 0.07, 'Fishing boat', 'Men in a low boat work on the glassy surface.'),
], ['Metropolitan Museum of Art: The Pelkus Gate near Utrecht', 'https://www.metmuseum.org/art/collection/search/436557'])
A('MET436559', 'Castle by a River', "A walled castle with a tall tower is mirrored in a quiet river under golden-grey clouds.\nThe buildings are a painter's invention, assembled from the kind of ruins Van Goyen sketched on his travels. Fishermen haul their nets nearby, unhurried beneath the immense evening sky. The scene feels peaceful and timeless.", [
    sp(0.691, 0.417, 0.08, 'Tower', 'Its steep roof and turrets rise above the crumbling walls.'),
    sp(0.148, 0.903, 0.08, 'Fishermen', 'Several men lean from a small boat near the shore.'),
], ['Metropolitan Museum of Art: Castle by a River', 'https://www.metmuseum.org/art/collection/search/436559'])
A('MET436683', 'Lady Hester King (died 1873)', 'A young woman with dark curls and a brown headdress turns her face toward the light.\nThe portrait was left unfinished, which reveals how Hoppner worked. He completed the face with care before anything else, leaving the dress as a few dark lines on the bare, warm canvas. The effect is striking.', [
    sp(0.463, 0.355, 0.09, 'Face', 'Fresh pink and white tones are fully modelled, ready for the rest.'),
    sp(0.676, 0.793, 0.1, 'Unfinished dress', 'Quick outlines sketch the gown that was never painted in.'),
], ['Metropolitan Museum of Art: Lady Hester King (died 1873)', 'https://www.metmuseum.org/art/collection/search/436683'])
A('MET436684', 'Major Thomas Pechell (1753–1826)', 'An officer in a scarlet coat with gold epaulettes looks squarely out from a dark ground.\nHoppner was one of the leading portrait painters in London around 1800, working in the tradition of Reynolds. Warm, broad paint gives the red uniform great richness and the face a candid vigour. The pose is direct.', [
    sp(0.49, 0.282, 0.08, 'Face', 'Powdered hair surrounds a high-coloured, confident countenance. His gaze is steady and bright.'),
    sp(0.452, 0.72, 0.11, 'Scarlet coat', 'The brilliant uniform fills the lower half of the canvas.'),
], ['Metropolitan Museum of Art: Major Thomas Pechell (1753–1826)', 'https://www.metmuseum.org/art/collection/search/436684'])
A('MET436686', 'Mrs. Richard Bache (Sarah Franklin, 1743–1808)', 'A woman in a white cap and soft white kerchief sits quietly with folded arms.\nSarah Bache was the daughter of Benjamin Franklin and worked to support the American cause during the Revolution. Hoppner painted her in England, with a frank and sympathetic directness. The effect is honest, plain and warm, without any grandeur.', [
    sp(0.506, 0.355, 0.09, 'Face', 'Clear eyes and a firm mouth suggest intelligence and resolve.'),
    sp(0.468, 0.647, 0.1, 'White kerchief', 'Thin gauzy linen is painted with light, sweeping strokes. It glows.'),
], ['Metropolitan Museum of Art: Mrs. Richard Bache (Sarah Franklin, 1743–1808)', 'https://www.metmuseum.org/art/collection/search/436686'])
A('MET436772', 'The Sheepfold', 'A shepherd tosses straw to a crowd of sheep in a long, low barn lit from a doorway.\nJacque was associated with the Barbizon painters and specialised in farm animals. Warm light picks out fleeces, beams and hens, giving the humble shelter a golden, peaceful glow. It is a scene of quiet daily work.', [
    sp(0.611, 0.522, 0.07, 'Shepherd', 'Dressed in blue, he brings an armful of straw to the flock.'),
    sp(0.445, 0.827, 0.05, 'Hens', 'A few chickens peck among the straw on the floor.'),
], ['Metropolitan Museum of Art: The Sheepfold', 'https://www.metmuseum.org/art/collection/search/436772'])
A('MET436806', 'Interior of a Kitchen', 'A woman sits at work in a shadowy rustic kitchen, with vegetables and pots spread on the floor.\nBefore he became famous for rich still lifes, Kalf painted small peasant interiors in Paris. The heap of produce catches the light and is already the true centre of attention. The mood is hushed.', [
    sp(0.675, 0.530, 0.07, 'Woman', 'She sits almost hidden in the gloom beside the hearth.'),
    sp(0.631, 0.838, 0.08, 'Vegetables', 'Leeks, gourds and greens form a bright pile in the foreground.'),
], ['Metropolitan Museum of Art: Interior of a Kitchen', 'https://www.metmuseum.org/art/collection/search/436806'])
A('MET436948', 'Boy with a Sword', "A fair-haired boy in an old-fashioned dark costume carries a large sword and its belt.\nThe model was Léon Leenhoff, a child closely linked to Manet's household. The plain background and strong silhouette pay homage to Velázquez and the Spanish masters whom Manet admired. The boy’s serious gaze holds the attention.", [
    sp(0.445, 0.179, 0.08, 'Face', 'He looks out solemnly, a little weighed down by his burden.'),
    sp(0.676, 0.466, 0.08, 'Sword', 'The long weapon is almost too big for his small hands.'),
], ['Metropolitan Museum of Art: Boy with a Sword', 'https://www.metmuseum.org/art/collection/search/436948'])

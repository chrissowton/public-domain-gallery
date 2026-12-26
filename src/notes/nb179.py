# Batch 179: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC894', 'Springtime', 'Fresh green oaks rise above flowering scrub and a small pool under a clear sky. A tiny figure walks the path.\nRousseau knew the forest of Fontainebleau intimately. He builds the foliage leaf by leaf with fine touches, so that the whole scene seems to stir with new growth in the calm spring light.', [
    sp(0.366, 0.222, 0.12, 'Great oak', 'Its broad crown towers over the other trees and marks the centre of the view.'),
    sp(0.488, 0.79, 0.05, 'Walker', 'A very small figure on the path shows how large the surrounding vegetation is.'),
], ['Art Institute of Chicago: Springtime', 'https://www.artic.edu/artworks/894'])
A('AIC110867', 'Tight-Rope Walker', 'A young performer in a white tutu balances on a wire against the night sky, holding a long pole. Below her, a crowd of hats and faces fills the darkness.\nForain, a friend of Degas, watched the entertainments of Paris with a sharp eye. The low viewpoint places us among the spectators, looking up.', [
    sp(0.645, 0.397, 0.09, 'The skirt', 'Pale layers of gauze catch the light and make the dancer float above the crowd.'),
    sp(0.826, 0.793, 0.09, 'Top hat', 'A gentleman seen close up anchors the foreground and seems barely to watch the act.'),
], ['Art Institute of Chicago: Tight-Rope Walker', 'https://www.artic.edu/artworks/110867'])
A('AIC93780', 'Alexander Grant', "A gentleman in a scarlet coat richly worked with gold stands by a stone balustrade, holding a book and a letter.\nAlexander was a Scottish painter who worked for a time in the American colonies, where the young Gilbert Stuart was among his pupils. Column, landscape and costume declare the sitter's standing.", [
    sp(0.496, 0.209, 0.08, 'The face', 'A plain, direct expression contrasts with the splendour of the clothes below.'),
    sp(0.326, 0.584, 0.07, 'Book and letter', 'These hint at learning and business, the sources of a respectable reputation.'),
], ['Art Institute of Chicago: Alexander Grant', 'https://www.artic.edu/artworks/93780'])
A('AIC20686', 'Portrait of a Woman', 'A woman in fur and patterned silk sits in a red armchair, one finger resting against her cheek.\nGérôme painted this early in his career with the polished surface and exact drawing of academic training. The level gaze and symmetrical pose give the sitter a remote, almost sculptural calm. The dark ground adds to the hush.', [
    sp(0.449, 0.292, 0.08, 'Level gaze', 'Smoothly modelled features and dark eyes meet the viewer without any smile.'),
    sp(0.476, 0.814, 0.14, 'Fur wrap', 'Soft brown fur is painted strand by strand, framing the white linen and gold.'),
], ['Art Institute of Chicago: Portrait of a Woman', 'https://www.artic.edu/artworks/20686'])
A('AIC153993', 'Cliffs on the Sea Coast: Small Beach, Sunrise', 'A green cliff drops to a shingle beach, with a flat sea stretching away under a pale morning sky.\nCourbet visited the Normandy coast in the 1860s and painted it with fresh directness. The wide, empty composition and thin, bright colour suggest the stillness of the first hour of day.', [
    sp(0.153, 0.531, 0.09, 'The cliff', 'Its grassy crown and chalky face make the only tall shape in the scene.'),
    sp(0.508, 0.84, 0.09, 'Wet shore', 'Stones and pools reflect the soft light where the tide has drawn back.'),
], ['Art Institute of Chicago: Cliffs on the Sea Coast: Small Beach, Sunrise', 'https://www.artic.edu/artworks/153993'])
A('AIC75374', 'Anna Maria Dashwood, later Marchioness of Ely', 'A young woman in a high-waisted white gown leans on a ledge before trees and a column.\nLawrence was the most fashionable portrait painter in Britain. His glossy, rapid brushwork gives sparkle to eyes, lips and fabric, and makes the sitter seem lively and near. Her pale dress glows against the dark leaves behind her.', [
    sp(0.478, 0.334, 0.08, 'Bright eyes', "A direct look and rosy colouring are typical of the painter's flattering touch."),
    sp(0.503, 0.699, 0.06, 'Brooch', 'A dark clasp and small flowers accent the centre of the white bodice.'),
], ['Art Institute of Chicago: Anna Maria Dashwood, later Marchioness of Ely', 'https://www.artic.edu/artworks/75374'])
A('AIC107939', 'Mrs. Noah Smith and Family', 'A mother in an olive satin dress sits with a baby on her lap while four older children stand in a row beside her.\nThe picture repeats an earlier composition by Ralph Earl. Each child holds something that marks age or interest, and the red curtain and patterned carpet show a household of comfort.', [
    sp(0.763, 0.221, 0.08, 'Mother and baby', 'The white cap and gown draw the eye to the right of the group.'),
    sp(0.407, 0.468, 0.08, 'Red suit', 'The middle boy, holding a hat with a nest of eggs, supplies the brightest colour.'),
], ['Art Institute of Chicago: Mrs. Noah Smith and Family', 'https://www.artic.edu/artworks/107939'])
A('AIC10550', 'The Dance', 'Two young women dance arm in arm in a plain room while one man plays for them and others look on.\nLonghi specialised in small scenes of everyday life in Venice and its countryside. Soft light falls on the white aprons, leaving the onlookers and walls in warm brown shadow.', [
    sp(0.547, 0.344, 0.08, 'Dancers', 'Holding out a skirt, the pair smile as they step in time together.'),
    sp(0.903, 0.887, 0.06, 'Water jug', 'A simple pale vessel on the floor balances the seated man opposite.'),
], ['Art Institute of Chicago: The Dance', 'https://www.artic.edu/artworks/10550'])
A('AIC72180', 'Still Life with Flowers', 'A generous mass of white, pink and purple blooms fills a basket and spills onto a dark table.\nFantin-Latour was greatly admired for flower pieces, especially by British collectors. He studies each head with patience against a plain grey ground, so that the differences of petal and colour stand out clearly.', [
    sp(0.386, 0.577, 0.1, 'White rose', 'Layered petals are built up with thick, creamy paint at the heart of the bunch.'),
    sp(0.692, 0.904, 0.08, 'Fallen blooms', 'Roses laid on the table extend the arrangement towards the viewer.'),
], ['Art Institute of Chicago: Still Life with Flowers', 'https://www.artic.edu/artworks/72180'])
A('AIC44775', 'Eleanor Margaret Gibson-Carmichael', 'A small girl in a yellow-white frock stands beside a large black and white dog, feeding it from her hand.\nRaeburn often painted with broad, confident strokes directly on the canvas. Warm light picks the child out from the dusky landscape, and the patient dog, nearly her height, makes her seem still smaller.', [
    sp(0.54, 0.313, 0.07, 'The child', 'A rosy, smiling face looks straight out from the golden light.'),
    sp(0.283, 0.397, 0.08, 'Gentle dog', 'It bends its head to take the titbit with evident care.'),
], ['Art Institute of Chicago: Eleanor Margaret Gibson-Carmichael', 'https://www.artic.edu/artworks/44775'])
A('AIC22194', 'Hermine David', 'A woman in a broad hat looks out from a canvas left largely bare, her face built from strokes of blue, green and pink.\nPascin painted the artist Hermine David, his companion and later his wife. The quick handling and unexpected colour show how open he was to new painting in Paris.', [
    sp(0.445, 0.355, 0.1, 'Coloured shadows', 'Cool blues and greens model the face in place of conventional browns.'),
    sp(0.495, 0.125, 0.11, 'The hat', 'A wide tilted brim and ribbon are sketched with a few decisive strokes.'),
], ['Art Institute of Chicago: Hermine David', 'https://www.artic.edu/artworks/22194'])
A('AIC45267', 'Monte Pincio, Rome', 'A church with twin towers and an obelisk stand against a soft evening sky, above a sandy slope where a few figures pause.\nCorot returned to Italian views with a clear sense of structure. Simple blocks of light and shade give the buildings their solidity and convey the warmth of Rome.', [
    sp(0.508, 0.268, 0.08, 'Twin towers', 'The church of Trinità dei Monti crowns the hill and fixes the skyline.'),
    sp(0.214, 0.772, 0.07, 'Figures', 'A woman and man chatting on the path give scale to the open ground.'),
], ['Art Institute of Chicago: Monte Pincio, Rome', 'https://www.artic.edu/artworks/45267'])
A('AIC58984', 'Landscape along the Seine with the Institut de France and the Pont des Arts', 'The domed Institut rises beyond the river, seen under overhanging leaves, while barges glide across the water.\nSisley more often painted villages outside Paris than the city itself. Here he treats the famous bank as landscape, giving as much life to clouds, foliage and ripples as to the architecture. The view feels airy and bright.', [
    sp(0.386, 0.506, 0.07, 'The dome', 'It is the fixed point in a composition full of moving light.'),
    sp(0.793, 0.819, 0.08, 'Barge', 'Dark hulls on the river lead the eye across the foreground.'),
], ['Art Institute of Chicago: Landscape along the Seine with the Institut de France and the Pont des Arts', 'https://www.artic.edu/artworks/58984'])
A('AIC11312', 'Woman Mending', 'A young woman in a striped dress bends over her needlework beside a table with a jug of flowers.\nPissarro painted this with small, dense touches that recall his years of working in the Neo-Impressionist manner. The absorbed pose and close view make an ordinary task quietly important. Stripes on dress and cloth set up a gentle rhythm.', [
    sp(0.482, 0.25, 0.08, 'Lowered face', 'Her concentration is complete as she follows the needle. Her hair is drawn up.'),
    sp(0.571, 0.511, 0.07, 'Busy hands', 'The work is held close, at the centre of the picture.'),
], ['Art Institute of Chicago: Woman Mending', 'https://www.artic.edu/artworks/11312'])
A('AIC93554', 'Portrait of a Lady of the Wentworth Family (Probably Jane Cheyne)', 'A woman in black velvet with gold-embroidered sleeves stands before blue curtains, her hands clasped.\nEworth came from Antwerp and became one of the leading painters in Tudor England. He lingers over jewels, lace and stitching, which proclaimed the wealth and rank of the family. Her pose is stiff and formal, as court fashion required.', [
    sp(0.45, 0.167, 0.07, 'Face and cap', 'A pale, composed face is framed by a jewelled cap and high collar.'),
    sp(0.32, 0.657, 0.09, 'Embroidered sleeves', 'Dense golden patterns are recorded thread by thread. They catch the light.'),
], ['Art Institute of Chicago: Portrait of a Lady of the Wentworth Family (Probably Jane Cheyne)', 'https://www.artic.edu/artworks/93554'])
A('AIC88374', 'Portrait of a Musician', 'A man in a blue-green silk coat turns in his chair, holding open a sheet of paper, with instruments laid beside him.\nAlessandro Longhi, son of the genre painter Pietro, was a successful portraitist in Venice. The shimmering coat and confident glance present a performer proud of his art. The paper may be a score.', [
    sp(0.507, 0.261, 0.07, 'Confident glance', 'He looks over his shoulder as though interrupted in study.'),
    sp(0.391, 0.835, 0.11, 'Instruments', "A string instrument and a wind pipe declare the sitter's profession."),
], ['Art Institute of Chicago: Portrait of a Musician', 'https://www.artic.edu/artworks/88374'])
A('AIC68433', 'Sawmill, Outskirts of Paris', 'Stacks of sawn timber and a small shed rise behind a neat hedge, while two figures walk along a curving road.\nRousseau, who taught himself to paint while working as a customs official, often explored the edges of Paris. Crisp outlines and even detail give this modest place a dreamlike clarity.', [
    sp(0.183, 0.473, 0.09, 'Timber stacks', 'Pale planks form a geometric hill among the autumn trees.'),
    sp(0.854, 0.7, 0.06, 'Two walkers', 'A small adult and child emphasise the quiet of the road.'),
], ['Art Institute of Chicago: Sawmill, Outskirts of Paris', 'https://www.artic.edu/artworks/68433'])
A('AIC16367', 'Portrait of Isidoro Máiquez', 'A man with tousled dark hair and long side whiskers sits in a grey coat against a deep brown background.\nMáiquez was the most celebrated Spanish actor of his day. Goya dispenses with any theatrical prop and concentrates on the alert eyes and mobile face of his sitter. The plain setting keeps all attention on him.', [
    sp(0.494, 0.397, 0.08, 'Alert eyes', 'The steady, searching look carries the whole force of the portrait.'),
    sp(0.467, 0.73, 0.08, 'Grey coat', 'Loose, pale strokes suggest the cloth and white cravat with great economy.'),
], ['Art Institute of Chicago: Portrait of Isidoro Máiquez', 'https://www.artic.edu/artworks/16367'])
A('AIC95993', 'Pond in the Woods', 'A dark pool lies in a clearing ringed by oaks, with a small figure at its edge and bright clouds beyond.\nDiaz painted the forest of Fontainebleau again and again. He loved the play of sudden light among deep greens, which he suggests with thick, jewel-like touches. The mood is secluded and very quiet.', [
    sp(0.203, 0.885, 0.11, 'Still water', 'The pond mirrors patches of sky and trunk in the shadowed foreground.'),
    sp(0.443, 0.659, 0.05, 'Figure', 'A touch of white marks someone standing by the water.'),
], ['Art Institute of Chicago: Pond in the Woods', 'https://www.artic.edu/artworks/95993'])
A('AIC55621', 'The Church of Santa Maria della Salute, Venice', 'The great domed church rises across the water, with gondolas and lively figures on the near quay.\nMarieschi was a Venetian painter of views who also designed stage scenery. A wide angle and brisk, sparkling touches make the scene theatrical and full of movement. Boats and passers-by crowd the foreground on every side.', [
    sp(0.472, 0.308, 0.07, 'The dome', 'Its white bulk dominates the skyline at the entrance to the Grand Canal.'),
    sp(0.671, 0.817, 0.09, 'Quayside crowd', 'Small figures in bright coats and skirts gesture, work and talk.'),
], ['Art Institute of Chicago: The Church of Santa Maria della Salute, Venice', 'https://www.artic.edu/artworks/55621'])
A('AIC18743', 'A Roadside Tavern', 'A ramshackle inn with painted signs stands beside a pale, rutted road where a horse cart has stopped.\nJongkind, a Dutch painter working in France, captured changing skies with quick, broken strokes. His freshness of touch was an important example for the young Monet. Signs on the walls offer drink and food to travellers.', [
    sp(0.569, 0.716, 0.07, 'Horse and cart', 'A dark group on the road gives weight to the middle of the view.'),
    sp(0.569, 0.215, 0.14, 'Restless sky', 'Streaks of blue, cream and grey suggest wind driving the clouds.'),
], ['Art Institute of Chicago: A Roadside Tavern', 'https://www.artic.edu/artworks/18743'])
A('AIC12658', 'Mrs. Hugh Morgan and Her Daughter', 'A woman in a red gown sits close to her young daughter, who holds a basket of flowers, while a dog rests at their feet.\nKauffmann was a founding member of the Royal Academy in London. Linked arms and exchanged glances make affection the subject as much as likeness. The soft woodland behind them frames the pair.', [
    sp(0.366, 0.345, 0.09, 'Exchanged looks', 'The two heads incline towards each other in gentle conversation.'),
    sp(0.761, 0.901, 0.08, 'Sleeping dog', 'Curled in the corner, it adds a note of loyalty and calm.'),
], ['Art Institute of Chicago: Mrs. Hugh Morgan and Her Daughter', 'https://www.artic.edu/artworks/12658'])
A('AIC69533', "Bird's Nest and Ferns", 'A nest holding small blue eggs rests among fern fronds and leaves in deep shade.\nBridges was close to the American followers of John Ruskin, who urged painters to study nature with complete fidelity. Every twig and leaflet is observed, making a hidden corner of the woodland floor seem precious.', [
    sp(0.546, 0.532, 0.07, 'Blue eggs', 'The brightest spot of colour sits safely in the woven hollow.'),
    sp(0.827, 0.24, 0.1, 'Fern frond', 'Each small division of the leaf is picked out against the darkness.'),
], ["Art Institute of Chicago: Bird's Nest and Ferns", 'https://www.artic.edu/artworks/69533'])
A('AIC64979', 'The Cloisters, San Lorenzo fuori le mura', 'Sunlight falls in bright patches across a vaulted cloister where friars stand and read.\nEckersberg, a founder of the golden age of Danish painting, spent formative years in Rome. Clear geometry and exact observation of light turn an ordinary corner of a monastery into a calm, ordered space. Silence seems to fill it.', [
    sp(0.447, 0.167, 0.14, 'Vaults', 'The repeating arches lead the eye deep into the building.'),
    sp(0.372, 0.698, 0.06, 'Friar', 'A single brown-robed figure marks the middle distance. He is very small.'),
], ['Art Institute of Chicago: The Cloisters, San Lorenzo fuori le mura', 'https://www.artic.edu/artworks/64979'])
A('AIC46092', 'Canal in Venice', 'A quiet canal runs between garden walls and tall houses under a brilliant blue sky.\nRico, a Spanish painter, made Venice one of his favourite subjects. Small, crisp strokes catch the glitter on the water, the dense green of overhanging trees and the warm light on old plaster. A gondola waits by the wall.', [
    sp(0.244, 0.23, 0.09, 'Overhanging tree', 'Thick foliage spills over the wall and shades the left side.'),
    sp(0.593, 0.856, 0.08, 'Reflections', 'Broken dabs of white and green shimmer across the still surface.'),
], ['Art Institute of Chicago: Canal in Venice', 'https://www.artic.edu/artworks/46092'])
A('AIC880', 'The Marsh', 'Reeds and water lilies spread across a still marsh, with a line of trees reflected beneath an evening sky.\nDaubigny often painted from a boat fitted out as a floating studio. The long, low format and level viewpoint give the sense of looking across the water. Nothing disturbs the peaceful scene at dusk.', [
    sp(0.732, 0.47, 0.08, 'Tall tree', 'One dark crown breaks the horizon and is mirrored below.'),
    sp(0.386, 0.852, 0.08, 'Reeds', 'Fine upright strokes mark the shallow margins of the pool.'),
], ['Art Institute of Chicago: The Marsh', 'https://www.artic.edu/artworks/880'])
A('AIC81521', 'The Woodchopper', 'A labourer swings a heavy maul high above his head beside stacks of split logs.\nMillet gave rural work a monumental dignity. The figure is caught at the top of the stroke, the whole body braced, while the dim colours of wood and earth bind him to his surroundings. No face distracts us.', [
    sp(0.316, 0.23, 0.07, 'Raised tool', 'The head of the maul hangs for an instant before it falls.'),
    sp(0.158, 0.605, 0.1, 'Log pile', 'Stacked billets record the effort already spent. Each one took effort.'),
], ['Art Institute of Chicago: The Woodchopper', 'https://www.artic.edu/artworks/81521'])
A('AIC20534', 'Roses in a Bowl', 'Cream and pink roses crowd a dark glass bowl, with two white blooms lying beside it.\nFantin-Latour arranged flowers simply and painted them in the quiet of his studio. A warm brown ground lets the pale petals glow, and the loose stems keep the group from seeming formal. The effect is quiet and close.', [
    sp(0.447, 0.207, 0.09, 'Cream rose', 'Its full, ruffled head catches the strongest light. Petals curl softly.'),
    sp(0.153, 0.78, 0.09, 'White blooms', 'Set apart on the table, they balance the bowl. They feel casual.'),
], ['Art Institute of Chicago: Roses in a Bowl', 'https://www.artic.edu/artworks/20534'])
A('AIC75393', 'Sir John Shaw and his Family in the Park at Eltham Lodge, Kent', "A baronet and his family gather on a broad lawn, with a carriage, a tent and long avenues of trees behind them.\nDevis's small, doll-like figures are placed with care in their own grounds, so that the portrait records property as much as people. Children and a dog add movement to the calm, carefully ordered scene.", [
    sp(0.61, 0.731, 0.09, 'The father', 'Seated with a drawing board, he forms the centre of the family.'),
    sp(0.285, 0.699, 0.09, 'Horse and chaise', 'A waiting vehicle speaks of leisure and means. Both are shown clearly.'),
], ['Art Institute of Chicago: Sir John Shaw and his Family in the Park at Eltham Lodge, Kent', 'https://www.artic.edu/artworks/75393'])
A('AIC97890', 'Ceremony of the Fastest Horse', 'Two riders gallop side by side across stony ground, painted almost entirely in black, white and grey.\nRemington produced many monochrome pictures to be reproduced as illustrations. The stretched legs of the horses and flying hair convey headlong speed against the empty hills. The pale rocks scattered across the ground make the dark figures stand out sharply.', [
    sp(0.508, 0.33, 0.09, 'Riders', 'Leaning close together, they move as a single shape. They ride in step.'),
    sp(0.447, 0.465, 0.1, 'Galloping horses', 'Outflung legs barely seem to touch the ground. Dust hardly rises.'),
], ['Art Institute of Chicago: Ceremony of the Fastest Horse', 'https://www.artic.edu/artworks/97890'])
A('AIC160032', 'The Festival', 'In a tall, narrow panel, one woman on a ladder hands down a garland to another kneeling among roses.\nPoynter was a master of the Victorian taste for classical antiquity. Marble, red walls and flowing drapery are rendered with scholarly care, and the chain of blossoms links the two figures.', [
    sp(0.502, 0.25, 0.07, 'Reaching down', 'The upper figure stretches from the ladder with the flowers.'),
    sp(0.604, 0.509, 0.07, 'Upturned face', 'Her companion raises both arms to receive the garland. Roses surround her.'),
], ['Art Institute of Chicago: The Festival', 'https://www.artic.edu/artworks/160032'])
A('AIC180711', 'The Gulf of Salerno', 'Rugged cliffs glow in low golden light above a calm bay with a single small sail.\nWright of Derby travelled in Italy and painted this from memory and sketches some years after his return. The hazy sky and warm rock create a mood of great stillness. The water mirrors the warm tones of the sky.', [
    sp(0.773, 0.464, 0.11, 'Sunlit crags', 'Layers of orange and brown rock catch the last of the sun.'),
    sp(0.081, 0.846, 0.06, 'Small boat', 'A tiny sail gives the measure of the towering coast.'),
], ['Art Institute of Chicago: The Gulf of Salerno', 'https://www.artic.edu/artworks/180711'])
A('AIC69844', 'The Lonely Farm, Nantucket', 'A weathered barn stands on a flat green plain under a dark, gathering sky, with a band of light on the horizon.\nThis late work shows Inness reducing a landscape to a few broad zones. Soft edges and deep colour convey solitude more than any particular detail. No figures disturb it.', [
    sp(0.183, 0.429, 0.09, 'The barn', 'Its steep roof is the one firm shape in the wide emptiness.'),
    sp(0.773, 0.444, 0.09, 'Strip of light', 'A pale glow beneath the clouds holds the last of the day.'),
], ['Art Institute of Chicago: The Lonely Farm, Nantucket', 'https://www.artic.edu/artworks/69844'])
A('AIC16490', 'The Brook of Les Puits-Noir', 'A deer pauses beside a rocky stream in a deeply shaded wood.\nCourbet returned many times to this secluded valley near Ornans. He lays on dark greens and browns thickly, letting small flashes of white show the water, so that the animal is almost discovered by chance. The scene feels cool and hidden.', [
    sp(0.576, 0.76, 0.06, 'Deer', 'It stands alert in the one patch of warmer light.'),
    sp(0.407, 0.852, 0.08, 'Falling water', 'Short pale strokes show the brook tumbling over stones. It adds sound and movement.'),
], ['Art Institute of Chicago: The Brook of Les Puits-Noir', 'https://www.artic.edu/artworks/16490'])
A('AIC8097', 'Landscape with Rock and Fortress', 'A ruined stone stronghold towers over a rocky shore, with boats in the hazy distance and goats among the boulders.\nGargiulo worked in Naples, painting lively views peopled with small figures. The massive walls and tumbled rocks dwarf the life going on beneath them. Small figures and animals move about at the water’s edge.', [
    sp(0.569, 0.29, 0.11, 'Fortress', 'Broken towers rise in warm light against the pale sky.'),
    sp(0.814, 0.853, 0.08, 'Goats', 'Animals wander at the foot of the rocks in the foreground.'),
], ['Art Institute of Chicago: Landscape with Rock and Fortress', 'https://www.artic.edu/artworks/8097'])
A('AIC21914', 'The Storm', 'Dark clouds roll over a windmill as birds scatter and a team hauls a load along a sandy rise.\nMichel painted the then rural hills around Paris, taking his example from Dutch landscape. Sweeping brushwork and sharp contrasts make the whole countryside seem to brace against the wind. The road glows in a last burst of light.', [
    sp(0.661, 0.412, 0.08, 'Windmill', 'Its black sails stand out against the storm. Birds wheel around it.'),
    sp(0.447, 0.773, 0.12, 'Straining team', 'Horses and driver struggle to move the heavy timber. The slope is steep.'),
], ['Art Institute of Chicago: The Storm', 'https://www.artic.edu/artworks/21914'])
A('AIC118979', 'El Zocodover, Toledo, Spain', "Seen from a high window, a busy square fills with crowds beneath pale houses and dry hills.\nHassam, a leading American Impressionist, travelled to Spain in 1910. Short, broken strokes render awnings, balconies and people alike, catching the dazzle and bustle of the old city's main meeting place. The high viewpoint flattens the hills into bands.", [
    sp(0.54, 0.668, 0.11, 'The crowd', 'Countless dark dabs become a moving throng of townspeople. They fill the street.'),
    sp(0.283, 0.313, 0.11, 'Balconied houses', 'Sunlit fronts in cream and pink line the square. Awnings shade the windows.'),
], ['Art Institute of Chicago: El Zocodover, Toledo, Spain', 'https://www.artic.edu/artworks/118979'])
A('AIC27163', 'Niagara Falls in Winter', 'A pale sun hangs over the frozen falls, where spray rises between mounds of snow and ice.\nCropsey, a painter of the Hudson River school, shows the famous cataract in an unusual season. The restricted range of white, gold and green conveys both cold and brilliance. Green water flows past the snowy banks below.', [
    sp(0.407, 0.135, 0.07, 'Winter sun', 'A soft disc and halo light the whole scene. It barely warms.'),
    sp(0.285, 0.541, 0.12, 'Spray and ice', 'Clouds of vapour billow above heaped frozen masses. Trees line the rim.'),
], ['Art Institute of Chicago: Niagara Falls in Winter', 'https://www.artic.edu/artworks/27163'])
A('AIC65908', 'The Dark Mountain', 'A great black-green mountain fills the canvas beneath streaks of white cloud, with tiny farm buildings at its foot.\nHartley painted this in Maine, using short stitched strokes and influenced by the brooding visions of Albert Pinkham Ryder. The crooked dead trunk adds to the sense of unease. The effect is both bold and solemn.', [
    sp(0.163, 0.661, 0.09, 'Dead trunk', 'A twisted tree stands like a warning in the foreground.'),
    sp(0.58, 0.926, 0.05, 'Farmhouses', 'Small white walls emphasise the looming mass above. They seem fragile.'),
], ['Art Institute of Chicago: The Dark Mountain', 'https://www.artic.edu/artworks/65908'])
A('AIC81515', 'The Little Shepherdess', 'A girl in a heavy cape stands in shade at the edge of a slope, with cattle behind her and a wide plain beyond.\nMillet painted the people of the countryside without prettiness. Her bowed head and stillness, set against the glowing distance, suggest the long hours of watching. The mood is deeply still.', [
    sp(0.593, 0.198, 0.07, 'Bowed head', 'The face is lost in shadow beneath a blue headcloth.'),
    sp(0.178, 0.605, 0.08, 'Cattle', 'The animals graze just behind, half hidden by the slope.'),
], ['Art Institute of Chicago: The Little Shepherdess', 'https://www.artic.edu/artworks/81515'])
A('AIC111645', 'The Abduction of Europa', 'A princess rides a white bull into the water while her companions call from the shore and a young herdsman pipes.\nThe bull is Jupiter in disguise. Teniers made small, lively versions after Italian pictures in a great collection that he looked after in Brussels. The wide bay glows under a cloudy evening sky.', [
    sp(0.405, 0.555, 0.08, 'Europa', 'Seated on the bull, she raises an arm as she is carried away.'),
    sp(0.173, 0.58, 0.09, 'Piper', 'Absorbed in his music, he seems not to notice the drama.'),
], ['Art Institute of Chicago: The Abduction of Europa', 'https://www.artic.edu/artworks/111645'])
A('AIC80540', 'Portrait of Don Juan of Austria', 'A youth in a slashed and gold-striped doublet with a white ruff turns to meet the viewer.\nThe sitter was the son of the Emperor Charles V, born outside marriage and only recently recognised. He later commanded the fleet at Lepanto. Sánchez Coello served as painter at the Spanish court.', [
    sp(0.512, 0.292, 0.1, 'Youthful face', 'Smooth modelling gives the boy a serious, watchful expression. He looks very composed.'),
    sp(0.822, 0.835, 0.07, 'The hand', 'Raised across the chest, it makes a courtly and self-aware gesture.'),
], ['Art Institute of Chicago: Portrait of Don Juan of Austria', 'https://www.artic.edu/artworks/80540'])
A('AIC81562', 'Woman from Brittany', 'A young woman in a broad white headdress and collar looks up from her needlework.\nDagnan-Bouveret was fascinated by Breton dress and custom, and worked with the help of photographs as well as models. The starched linen stands out sharply against the dark bodice and background. Her direct, calm gaze holds the viewer.', [
    sp(0.551, 0.125, 0.11, 'Headdress', 'Its wide wings are a distinctive part of regional costume.'),
    sp(0.551, 0.835, 0.08, 'Needlework', 'Her fingers rest on the white cloth in her lap.'),
], ['Art Institute of Chicago: Woman from Brittany', 'https://www.artic.edu/artworks/81562'])
A('AIC64007', 'The Beautiful Greek Woman', 'A young woman in a flame-coloured gown edged with fur steps lightly through a park.\nLancret followed Watteau in painting elegant figures in gardens. The exotic costume reflects the French taste of the time for eastern fashions, which was often more fanciful than accurate. She seems caught in mid step, like a performer on a stage.', [
    sp(0.558, 0.386, 0.07, 'Turned head', 'She glances upward and aside as though hearing something. Her lips are parted.'),
    sp(0.471, 0.71, 0.11, 'Orange skirt', 'The broad, glowing shape stands out against cool foliage. Fur trims the edges.'),
], ['Art Institute of Chicago: The Beautiful Greek Woman', 'https://www.artic.edu/artworks/64007'])
A('AIC111746', 'The Harvesters', 'Three farm workers bind and stack sheaves of wheat as the sun sinks red on the horizon.\nLhermitte came from a rural background and became a celebrated painter of field labour. Firm drawing gives the bending figures weight, while the pale evening sky softens the end of a hard day.', [
    sp(0.356, 0.496, 0.09, 'Binding sheaves', 'Two women stoop to gather and tie the cut grain.'),
    sp(0.687, 0.361, 0.04, 'Setting sun', 'A small red disc tells us that evening has come.'),
], ['Art Institute of Chicago: The Harvesters', 'https://www.artic.edu/artworks/111746'])
A('AIC4791', 'Mrs. Francis Russell', 'A woman in a flowing white dress and wide hat sits before a dark landscape, holding a flower.\nRomney rivalled Reynolds and Gainsborough as a painter of London society. Broad, clear shapes and fluent handling give the sitter an easy elegance. The pale dress shines against the stormy sky, and the pose is relaxed but dignified.', [
    sp(0.544, 0.23, 0.08, 'Under the brim', 'The large hat frames a rosy face and powdered hair.'),
    sp(0.119, 0.897, 0.06, 'Flower', 'A single bloom hangs loosely from her fingers. It adds a touch of colour.'),
], ['Art Institute of Chicago: Mrs. Francis Russell', 'https://www.artic.edu/artworks/4791'])
A('AIC12535', 'The Schooner Jane of Bath, Maine', 'Sailing vessels lie on a green sea beneath a glowing yellow sky.\nBradford began his career painting careful portraits of ships for their owners along the New England coast. The rigging of the schooner is exact, while the low sun and calm water give the picture a gentle radiance. Other craft drift nearby.', [
    sp(0.671, 0.544, 0.1, 'The schooner', "Its masts and ropes are drawn with a shipwright's precision."),
    sp(0.346, 0.663, 0.07, 'Distant steamer', 'A trail of smoke hints at the coming age of steam.'),
], ['Art Institute of Chicago: The Schooner Jane of Bath, Maine', 'https://www.artic.edu/artworks/12535'])
A('AIC160029', 'Fountain and Pergola in Italy', 'A vine-covered pergola frames a wide view of sunlit fields and blue hills, with a ladder propped against one pillar.\nPetzholdt, a Danish pupil of Eckersberg, painted with great clarity during his years in Italy. The empty terrace invites the viewer to step in and rest. Distant mountains fade into the haze.', [
    sp(0.173, 0.531, 0.09, 'Ladder', 'It leans beneath the vines as though someone has just left.'),
    sp(0.854, 0.769, 0.08, 'Stone basin', 'A simple fountain sits in the shade at the right.'),
], ['Art Institute of Chicago: Fountain and Pergola in Italy', 'https://www.artic.edu/artworks/160029'])
A('AIC111632', 'Douarnenez in Sunshine', "Fishing boats with russet sails cross a sparkling harbour below a rocky shore, with the town on the far side.\nMaufra worked in Brittany and knew Gauguin's circle, but stayed close to Impressionism. Firm separate strokes give both water and stone a lively texture. The town sits bright and small beyond the moving boats.", [
    sp(0.092, 0.397, 0.09, 'Red sails', 'Warm triangles stand out against the blue water. They lean with the wind.'),
    sp(0.712, 0.818, 0.12, 'Rocky shore', 'Pale boulders step down to the sea in the foreground.'),
], ['Art Institute of Chicago: Douarnenez in Sunshine', 'https://www.artic.edu/artworks/111632'])
A('AIC16473', 'Cigar Making in Seville', 'Rows of women roll cigars at crowded tables beneath a high vault.\nThe tobacco factory of Seville employed thousands of women and caught the imagination of many artists. Canals, a painter from Barcelona, uses quick, bright strokes to convey the noise, shawls and flowers of the workroom. Coats and shawls hang along the walls.', [
    sp(0.487, 0.355, 0.11, 'The vault', 'A tall pale arch opens above the packed tables. Light falls from above.'),
    sp(0.603, 0.803, 0.09, 'At work', 'A woman in the foreground bends intently over the leaves.'),
], ['Art Institute of Chicago: Cigar Making in Seville', 'https://www.artic.edu/artworks/16473'])
A('AIC45829', 'Landscape with a Herdsman and Goats', 'A herdsman drives goats along a path between slender trees, with a broad valley and jagged peaks beyond.\nDughet, brother-in-law of Poussin, painted the hills around Rome throughout his life. He orders nature into clear stages that lead the eye gradually into the distance. Rocky slopes and woods fill the middle ground between them.', [
    sp(0.193, 0.695, 0.08, 'Herdsman', 'A small figure in white strides beside his animals. The path winds ahead.'),
    sp(0.504, 0.348, 0.06, 'Distant peak', 'A pale mountain closes the view far away. It looks remote and cold.'),
], ['Art Institute of Chicago: Landscape with a Herdsman and Goats', 'https://www.artic.edu/artworks/45829'])
A('AIC59823', 'La Touques near Deauville', 'Rooftops and gardens spread below a hill, with the river winding away under a cloudy sky.\nBoudin was famous for Normandy beaches and skies, and he encouraged the young Monet to paint out of doors. Here the moving clouds take up much of the canvas. The village feels small beneath that wide sky.', [
    sp(0.529, 0.567, 0.08, 'The river', 'A bright ribbon of water carries the eye into the distance.'),
    sp(0.529, 0.207, 0.12, 'Cloudy sky', 'Layered greys convey damp, shifting coastal weather. Rain seems possible.'),
], ['Art Institute of Chicago: La Touques near Deauville', 'https://www.artic.edu/artworks/59823'])
A('AIC81522', 'The Sheepshearers', 'A woman shears a sheep laid across a barrel while a man holds it steady.\nMillet shows the task with great concentration. The two workers lean together over the pale fleece, and the plain, muted colours of clothes and shed give their routine a solemn weight. Behind them stands a rough shelter.', [
    sp(0.448, 0.344, 0.07, 'Shearer', 'Her bent head follows every movement of the blades. The work needs care.'),
    sp(0.613, 0.543, 0.07, 'Pale fleece', 'The half-shorn animal is the light centre of the picture.'),
], ['Art Institute of Chicago: The Sheepshearers', 'https://www.artic.edu/artworks/81522'])
A('AIC52180', 'Washerwomen at the Edge of the Pond', "Women kneel at the water's edge to beat and rinse linen, with a dark barn and low fields behind.\nBoudin painted washerwomen many times. A few quick touches of white and colour describe their caps and bundles, while the grey sky is reflected in the pond. Their labour is steady and shared.", [
    sp(0.325, 0.667, 0.09, 'Kneeling women', 'Bowed backs and white caps form a busy line. They work side by side.'),
    sp(0.504, 0.306, 0.09, 'Barn', 'Its dark roof stands out above the far bank. Fields stretch beyond it.'),
], ['Art Institute of Chicago: Washerwomen at the Edge of the Pond', 'https://www.artic.edu/artworks/52180'])
A('AIC24674', 'The Oude Kerk, Delft', 'Tall white columns and arches rise in an old Dutch church, hung with painted memorial boards.\nPainters in Delft made such interiors a speciality. Cornelis de Man uses a slanting view and clear daylight, and adds people and a dog to show the church as a public place. The mood is calm and airy.', [
    sp(0.447, 0.386, 0.08, 'White column', 'It gives a strong upright that measures the height of the nave.'),
    sp(0.671, 0.918, 0.07, 'Dog', 'The animal wanders freely near a seated woman and child.'),
], ['Art Institute of Chicago: The Oude Kerk, Delft', 'https://www.artic.edu/artworks/24674'])
A('AIC47153', 'Mother and Child on a Seashore', 'A woman sits on the sand with a child standing beside her, both looking out over grey waves.\nIsraëls, leader of the Hague school, painted the lives of fishing families with deep sympathy. The turned backs suggest waiting, perhaps for a boat that has not yet come home. The light is soft and grey.', [
    sp(0.478, 0.438, 0.11, 'Watching together', 'Their closeness contrasts with the empty horizon. Neither turns around.'),
    sp(0.61, 0.828, 0.08, 'Basket', 'It reminds us of the work that supports the family.'),
], ['Art Institute of Chicago: Mother and Child on a Seashore', 'https://www.artic.edu/artworks/47153'])
A('AIC185775', 'View on the Grounds of a Villa near Florence', 'A tall pine, old stone walls and a peacock bask in a warm Italian evening.\nBonington, who trained in France, was admired for his fresh and fluid touch. He travelled to Italy in 1826, only two years before his early death. Thin, luminous paint suggests the heat of the sky.', [
    sp(0.285, 0.333, 0.09, 'Umbrella pine', 'Its spreading crown is the landmark of the composition. It stands out sharply.'),
    sp(0.606, 0.859, 0.06, 'Peacock', 'A flash of deep blue rests on the path. Its tail trails behind.'),
], ['Art Institute of Chicago: View on the Grounds of a Villa near Florence', 'https://www.artic.edu/artworks/185775'])
A('AIC93783', 'Adam Rolland of Gask II', 'An elderly man in black sits beside a table piled with books, a quill in his hand and a finger against his chin.\nRolland was a prominent Edinburgh lawyer. Raeburn places him in a setting of study and lets light fall strongly on the thoughtful face. His black clothes make the face stand out.', [
    sp(0.413, 0.303, 0.07, 'Thoughtful face', 'The pose suggests a mind weighing an argument. His gaze is steady.'),
    sp(0.757, 0.49, 0.09, 'Books', 'Bound volumes and papers speak of a life in the law.'),
], ['Art Institute of Chicago: Adam Rolland of Gask II', 'https://www.artic.edu/artworks/93783'])
A('AIC62393', 'Snow Field, Morning, Roxbury', 'A wide field of snow lies empty but for two small evergreens, beneath a band of pale blue sky.\nLa Farge, later famous for stained glass, studied the effects of light on snow with unusual subtlety. The bold, simple design shows his early interest in Japanese prints. No footprints mark the surface.', [
    sp(0.671, 0.449, 0.08, 'Fir tree', 'A dark shape stands alone against the whiteness. It is sharply drawn.'),
    sp(0.579, 0.72, 0.09, 'Coloured snow', 'Faint pinks, greens and violets vary the surface. The white is never flat.'),
], ['Art Institute of Chicago: Snow Field, Morning, Roxbury', 'https://www.artic.edu/artworks/62393'])
A('AIC22153', 'Water Carriers on the Nile', 'Women in dark robes gather with jars at the riverbank as a pale moon rises over green fields.\nSargent painted this study while travelling in Egypt to prepare for mural work. Rapid strokes set down the groups as silhouettes, with the jars catching small points of light. Green fields glow behind them in the fading light.', [
    sp(0.397, 0.136, 0.05, 'Moon', 'A single bright disc sits above the far bank. It is just rising.'),
    sp(0.488, 0.654, 0.09, 'Water jars', 'Pale vessels stand out among the dark figures. Some rest on heads.'),
], ['Art Institute of Chicago: Water Carriers on the Nile', 'https://www.artic.edu/artworks/22153'])
A('AIC111646', 'Woman Feeding Chickens', 'A woman scatters grain to hens while a small child stands close against her skirt.\nThis comes from the years when Millet was turning towards rural subjects. The broad, warm paint and simple gesture give a household chore a sense of tenderness and ceremony. The pale wall behind sets off both figures clearly.', [
    sp(0.463, 0.188, 0.08, 'Outstretched arm', 'The sweeping movement of the hand leads down to the birds.'),
    sp(0.175, 0.835, 0.09, 'Hens', 'The flock crowds in to peck at the scattered grain.'),
], ['Art Institute of Chicago: Woman Feeding Chickens', 'https://www.artic.edu/artworks/111646'])
A('AIC111630', 'The Church of Overschie', 'A tall church tower and red roofs line a canal near Rotterdam, where a moored sailing boat rides on rippling water.\nJongkind often returned to his native Netherlands for subjects. Short, lively strokes set water and sky in motion around the steady tower. Cloud and sky are reflected in the broken surface.', [
    sp(0.529, 0.413, 0.08, 'Church tower', 'Its ornate spire rises well above the village. It marks the village.'),
    sp(0.203, 0.688, 0.09, 'Moored boat', 'The dark hull and mast balance the tower. Its sails are furled.'),
], ['Art Institute of Chicago: The Church of Overschie', 'https://www.artic.edu/artworks/111630'])
A('AIC48719', 'Robert Hyde, Squire of Hyde', 'A grey-haired man in a dark red coat sits beside a fluted column, holding his hat.\nCopley left Boston for London shortly before the American Revolution and painted this a few years later. The firm modelling and gleaming buttons keep the precision of his colonial portraits. The plain background adds gravity.', [
    sp(0.481, 0.292, 0.08, 'Sideways look', 'He gazes past us with a composed and shrewd expression.'),
    sp(0.443, 0.678, 0.1, 'Gilt buttons', 'Each catches the light down the front of the coat.'),
], ['Art Institute of Chicago: Robert Hyde, Squire of Hyde', 'https://www.artic.edu/artworks/48719'])

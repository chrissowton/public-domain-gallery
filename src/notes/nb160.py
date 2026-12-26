# Batch 160: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC16327', 'The Annunciation', 'The archangel Gabriel kneels to greet Mary as the dove of the Holy Spirit descends into a richly furnished room.\nThe panel was once part of a larger altarpiece, and examination shows that another figure stood at the left edge. Jean Hey, long known only as the Master of Moulins, painted it with jewel-like colour and precise architecture.', [
    sp(0.381, 0.313, 0.11, 'Gabriel', 'The angel in a vivid green cope holds a sceptre and raises two fingers in blessing.'),
    sp(0.731, 0.313, 0.07, 'Dove', 'A small white bird in a glow of light flies towards the Virgin.'),
    sp(0.838, 0.897, 0.14, 'Red cloak', "Mary's long crimson mantle pools across the tiled floor beside her reading desk."),
], ['Art Institute of Chicago: The Annunciation', 'https://www.artic.edu/artworks/16327'])
A('AIC44892', 'Fish (Still Life)', 'A carp, a red gurnard, oysters, an eel, a lemon and a copper pot are laid out on a white cloth.\nÉdouard Manet turned to still life with particular energy in 1864 and 1865, a time when the genre was winning back respect. He paints with swift, confident strokes that make the wet scales and gleaming metal feel fresh from the market.', [
    sp(0.559, 0.487, 0.12, 'Carp', 'The large silvery fish lies diagonally across the middle of the table.'),
    sp(0.864, 0.672, 0.07, 'Lemon', 'A bright yellow fruit gives the cool greys and browns a sharp accent.'),
    sp(0.702, 0.231, 0.14, 'Copper pot', 'The warm metal vessel stands behind the catch and reflects the light.'),
], ['Art Institute of Chicago: Fish (Still Life)', 'https://www.artic.edu/artworks/44892'])
A('AIC23972', 'Virgin and Child with the Young Saint John', 'The Virgin smiles down as the infant Jesus blesses the little John the Baptist.\nThe young Correggio built the group as a pyramid, a lesson from Raphael, while the soft edges and gentle smile recall Leonardo. A trellis of fruit on one side and a distant blue landscape on the other frame this intimate devotional panel.', [
    sp(0.47, 0.22, 0.12, 'Soft smile', 'Lowered eyes and a faint smile give Mary a calm, tender expression.'),
    sp(0.32, 0.62, 0.1, 'Saint John', "The kneeling child looks up eagerly towards the infant in his mother's lap."),
    sp(0.134, 0.125, 0.11, 'Fruit trellis', 'A wooden lattice hung with leaves and pale fruit rises behind her shoulder.'),
], ['Art Institute of Chicago: Virgin and Child with the Young Saint John', 'https://www.artic.edu/artworks/23972'])
A('AIC28560', 'The Bedroom', 'A wooden bed, two straw chairs and a small table crowd a blue-walled room with tilted floorboards.\nVincent van Gogh painted his own bedroom in the Yellow House at Arles three times, the first in 1888. This version dates from 1889. Strong flat colour was meant to suggest rest, though the steep perspective makes the room feel alive.', [
    sp(0.732, 0.494, 0.14, 'The bed', 'A sturdy yellow frame with a red blanket fills the right side of the room.'),
    sp(0.305, 0.156, 0.09, 'Green window', 'A half-open shutter and window glow with yellow light at the back.'),
    sp(0.264, 0.377, 0.08, 'Washstand', 'A jug, basin and bottles stand ready on the little wooden table.'),
], ['Art Institute of Chicago: The Bedroom', 'https://www.artic.edu/artworks/28560'])
A('AIC100829', 'Magnolias on Light Blue Velvet Cloth', 'Creamy magnolia blooms and glossy leaves lie on a fold of velvet.\nMartin Johnson Heade, who had painted salt marshes on the American east coast and travelled three times to Brazil, produced a series of these sensuous flower pieces late in his career, after settling in Florida. The smooth petals are set off by the soft, deep cloth.', [
    sp(0.651, 0.612, 0.1, 'Open bloom', 'The widest flower shows its pale green centre among thick white petals.'),
    sp(0.417, 0.76, 0.06, 'Bud', 'A tight, unopened flower rests at the front of the arrangement.'),
    sp(0.092, 0.727, 0.11, 'Velvet', 'Deep folds of blue-green fabric catch a gentle sheen along their ridges.'),
], ['Art Institute of Chicago: Magnolias on Light Blue Velvet Cloth', 'https://www.artic.edu/artworks/100829'])
A('AIC59787', 'Mrs. Daniel Hubbard (Mary Greene)', 'A woman in a golden silk gown rests her arm on a ledge holding a sheet of paper.\nMary Greene Hubbard came from a Boston merchant family. John Singleton Copley, largely self-taught, became the most sought-after portraitist in the American colonies before the Revolution, admired for the convincing shine of silk, lace and polished wood.', [
    sp(0.479, 0.23, 0.09, 'Composed face', 'Dark hair swept up, she looks out with a calm and direct gaze.'),
    sp(0.632, 0.689, 0.09, 'Crossed hands', 'Her hands lie gracefully over one another beside the loose pattern sheet.'),
    sp(0.474, 0.584, 0.09, 'Lace and ribbons', 'Ruffles of fine white lace and bows trim the front of her gown.'),
], ['Art Institute of Chicago: Mrs. Daniel Hubbard (Mary Greene)', 'https://www.artic.edu/artworks/59787'])
A('AIC97910', 'The Advance-Guard, or The Military Sacrifice', 'A cavalry scout slumps in the saddle while a comrade turns and rides back through a dry gully.\nFrederic Remington painted this ambush for eastern audiences who pictured the West as a place of danger. An unseen Sioux warrior has fired. The title presents the lead rider as the one who pays to save the column behind.', [
    sp(0.32, 0.4, 0.14, 'Wounded scout', 'The leading rider sags on his horse, struck by a shot from hiding.'),
    sp(0.59, 0.37, 0.11, 'The alarm', 'A second horseman wheels round and signals to the troops behind him.'),
    sp(0.545, 0.7, 0.09, 'Puffs of dust', 'Small bursts on the stony ground show where bullets are striking.'),
], ['Art Institute of Chicago: The Advance-Guard, or The Military Sacrifice', 'https://www.artic.edu/artworks/97910'])
A('AIC76571', 'View of Cotopaxi', 'A snow-capped volcano rises beyond a waterfall, palms and dense tropical forest.\nInspired by the naturalist Alexander von Humboldt, who saw nature as one connected whole, Frederic Edwin Church travelled to South America to study its landscapes closely. He combined minute detail with a sweeping view that moves from river to summit.', [
    sp(0.285, 0.306, 0.1, 'Cotopaxi', 'The white cone of the volcano stands clear against the hazy sky.'),
    sp(0.386, 0.719, 0.09, 'Waterfall', 'A broad white cascade plunges into the still river below the cliffs.'),
    sp(0.814, 0.337, 0.11, 'Palm trees', 'Tall slender palms frame the view and mark its tropical setting.'),
], ['Art Institute of Chicago: View of Cotopaxi', 'https://www.artic.edu/artworks/76571'])
A('AIC56905', 'Nocturne: Blue and Gold, Southampton Water', "A golden moon hangs over a still inlet where boats and shore dissolve into blue-grey dusk.\nJames McNeill Whistler's Nocturnes of the early 1870s took a bold step towards abstraction. Borrowing a musical title, he sought a mood rather than a detailed record, spreading thin washes of closely matched colour across the canvas.", [
    sp(0.31, 0.28, 0.07, 'Moon', 'A small orange-gold disc is the one warm note in the picture.'),
    sp(0.26, 0.58, 0.09, 'Shadowy boats', 'Dim shapes of vessels float on the water, barely separated from it.'),
    sp(0.77, 0.34, 0.13, 'Far shore', 'A dark band with faint lights marks the land across the water.'),
], ['Art Institute of Chicago: Nocturne: Blue and Gold, Southampton Water', 'https://www.artic.edu/artworks/56905'])
A('AIC105466', 'The Battle between the Gods and the Giants', 'The Olympian gods attack from the clouds as giants sprawl and struggle among the rocks below.\nJoachim Wtewael seized the chance to show athletic bodies in every twisting pose, with sharp contrasts of light and distance. Jupiter hurls thunderbolts and Neptune brandishes his trident in this crowded, brilliantly coloured Mannerist display.', [
    sp(0.5, 0.13, 0.1, 'Jupiter', 'The king of the gods leans from the clouds with a thunderbolt.'),
    sp(0.81, 0.18, 0.11, 'Armoured goddess', 'A helmeted figure in blue and red strides into the fray.'),
    sp(0.38, 0.86, 0.12, 'Fallen giants', 'Tangled bodies lie overthrown among the rocks at the bottom.'),
], ['Art Institute of Chicago: The Battle between the Gods and the Giants', 'https://www.artic.edu/artworks/105466'])
A('AIC30709', 'Bar-room Scene', 'A man in ragged clothes dances with a bottle for the amusement of seated drinkers while a Black man watches from the corner.\nWilliam Sidney Mount was one of the first Americans to specialise in everyday scenes. His pictures mix humour with the social and racial tensions of life before the Civil War.', [
    sp(0.51, 0.54, 0.12, 'Dancer', 'Arm raised, the drinker capers in the middle of the bare floor.'),
    sp(0.9, 0.565, 0.08, 'Onlooker apart', 'A Black man stands by the door, excluded from the seated company.'),
    sp(0.23, 0.66, 0.12, 'Audience', 'Men lean forward on their chairs, laughing and urging him on.'),
], ['Art Institute of Chicago: Bar-room Scene', 'https://www.artic.edu/artworks/30709'])
A('AIC120154', 'Still Life: Strawberries, Nuts, &c.', 'A glass jar of strawberries, an orange, a dish of nuts and fine china stand against darkness.\nRaphaelle Peale, born into a family of artists, was among the first painters in the United States to specialise in still life. Influenced by older Dutch and Spanish examples, he arranged each object with great exactness.', [
    sp(0.336, 0.255, 0.11, 'Strawberry jar', 'Hundreds of tiny red berries glow inside a tall lidded glass.'),
    sp(0.498, 0.553, 0.07, 'Orange', 'A single yellow fruit with its green leaf sits at the centre.'),
    sp(0.742, 0.539, 0.09, 'Cream jug', 'A white porcelain pitcher catches the light on its curved side.'),
], ['Art Institute of Chicago: Still Life: Strawberries, Nuts, &c.', 'https://www.artic.edu/artworks/120154'])
A('AIC4788', 'Lady Sarah Bunbury Sacrificing to the Graces', 'A young woman in flowing pink robes pours an offering before a statue of the Three Graces.\nSir Joshua Reynolds often lifted his sitters into an antique world to give portraits the dignity of history painting. Charles Bunbury commissioned it around the time of their marriage, linking his bride with the attendants of Venus.', [
    sp(0.166, 0.371, 0.08, 'The offering', 'She holds a shallow dish over the smoking altar with a steady hand.'),
    sp(0.224, 0.146, 0.11, 'Three Graces', 'A marble group of the goddesses stands high above the smoke.'),
    sp(0.855, 0.574, 0.09, 'Attendant', "A seated girl in green prepares a garland at her mistress's feet."),
], ['Art Institute of Chicago: Lady Sarah Bunbury Sacrificing to the Graces', 'https://www.artic.edu/artworks/4788'])
A('AIC4773', 'Isabella Wolff', "A woman in gleaming white satin rests her head on her hand and studies a large open book.\nSir Thomas Lawrence worked on this portrait of a close friend for some twelve years. She contemplates a print of the Delphic Sibyl from Michelangelo's Sistine ceiling, and her twisting pose echoes another of those prophetesses.", [
    sp(0.476, 0.303, 0.1, 'Absorbed reader', 'Her lowered eyes and hand at her brow show deep concentration.'),
    sp(0.317, 0.553, 0.13, 'Engraving', "The open volume shows a print after Michelangelo's painted ceiling."),
    sp(0.502, 0.793, 0.16, 'White satin', 'Broad strokes of light make the folds of her gown shine.'),
], ['Art Institute of Chicago: Isabella Wolff', 'https://www.artic.edu/artworks/4773'])
A('AIC81564', 'Husking Bee, Island of Nantucket', 'Neighbours sit in long rows among heaps of pale stalks, stripping corn under an autumn sky.\nEastman Johnson painted this in 1876, the centennial of American independence, when rapid industrial change stirred nostalgia for rural customs. A husking bee turned a heavy seasonal task into a social gathering for young and old.', [
    sp(0.478, 0.68, 0.14, 'The huskers', 'Two facing lines of workers chat as they strip the ears.'),
    sp(0.6, 0.577, 0.07, 'Standing woman', 'A figure in a white bonnet rises above the seated company.'),
    sp(0.285, 0.887, 0.1, 'Hens', 'Chickens peck for loose kernels among the discarded husks in front.'),
], ['Art Institute of Chicago: Husking Bee, Island of Nantucket', 'https://www.artic.edu/artworks/81564'])
A('AIC111559', 'Boy on a Ram', 'A boy in a fine costume and wide hat sits astride a dark ram, waving a switch.\nFrancisco Goya painted this full-scale cartoon as a model for weavers at the royal tapestry works, part of a series for a palace. Bright colour and simple shapes were designed to read clearly once translated into wool.', [
    sp(0.4, 0.282, 0.1, 'Young rider', 'His shaded face and broad white hat make him look very grown up.'),
    sp(0.616, 0.48, 0.12, 'Ram', 'A curled horn and a bell mark the patient animal he rides.'),
    sp(0.235, 0.209, 0.08, 'Switch', 'He raises a thin stick as though urging his mount forward.'),
], ['Art Institute of Chicago: Boy on a Ram', 'https://www.artic.edu/artworks/111559'])
A('AIC4081', 'Gian Lodovico Madruzzo', 'A young cleric in long black robes stands full length on a chequered floor beside a spotted dog.\nGiovanni Battista Moroni, one of the great portraitists of Lombardy, painted him along with his brother. The plain grey wall and direct realism give the sitter a commanding presence without flattery or elaborate display.', [
    sp(0.489, 0.125, 0.09, 'Steady look', 'He fixes the viewer with a serious, unsmiling and watchful gaze.'),
    sp(0.885, 0.689, 0.11, 'Spotted dog', 'The hound at his side waits quietly and looks out at us.'),
    sp(0.254, 0.877, 0.11, 'Tiled floor', 'Squares of pink, green and white lead the eye into the room.'),
], ['Art Institute of Chicago: Gian Lodovico Madruzzo', 'https://www.artic.edu/artworks/4081'])
A('AIC31285', 'Portrait of Mary Adeline Williams', 'A middle-aged woman in a dark ribbed dress and high white collar looks thoughtfully aside.\nThomas Eakins pursued an uncompromising realism that dwells on inner life. Mary Adeline Williams was a family friend, who moved in with the painter and his wife the year after this quiet, searching portrait was made.', [
    sp(0.451, 0.292, 0.13, 'Thoughtful face', 'Lines around her eyes and mouth are recorded frankly and with sympathy.'),
    sp(0.463, 0.511, 0.09, 'High collar', 'Crisp white fabric separates her head from the dark dress.'),
    sp(0.326, 0.783, 0.15, 'Dark dress', 'Narrow pleats are barely visible against the deep brown background.'),
], ['Art Institute of Chicago: Portrait of Mary Adeline Williams', 'https://www.artic.edu/artworks/31285'])
A('AIC28849', 'A City Park', 'A woman in pink rests on a bench beside a wide gravel path bordered by lawns and planting.\nIn the late 1880s William Merritt Chase painted a series of views in the public parks of Brooklyn and Manhattan. Influenced by French Impressionism, he shows these new green spaces as places of rest and leisurely sociability.', [
    sp(0.443, 0.469, 0.09, 'Woman on the bench', 'She pauses in the shade with her hat and pink skirts.'),
    sp(0.183, 0.381, 0.09, 'Spiky plant', 'A large blue-green agave adds an exotic note to the flower bed.'),
    sp(0.651, 0.704, 0.17, 'Broad path', 'A sweep of pale gravel carries the eye far into the distance.'),
], ['Art Institute of Chicago: A City Park', 'https://www.artic.edu/artworks/28849'])
A('AIC43145', 'View of Delphi with a Procession', 'A procession crosses the foreground below a great rock crowned with a round temple.\nClaude Lorrain, a Frenchman working in Italy, imagined the ancient sanctuary of Delphi as a serene pastoral world. Delicate gradations of light and air lead from the dark trees in front to the glowing sea on the horizon.', [
    sp(0.305, 0.195, 0.08, 'Hilltop temple', 'A domed, columned building stands on the summit above the town.'),
    sp(0.712, 0.74, 0.14, 'Procession', 'Small figures lead animals to be offered at the sacred place.'),
    sp(0.834, 0.286, 0.14, 'Framing tree', 'A tall spreading tree balances the rock on the other side.'),
], ['Art Institute of Chicago: View of Delphi with a Procession', 'https://www.artic.edu/artworks/43145'])
A('AIC111377', "For Sunday's Dinner", 'A plucked chicken hangs by its feet against a weathered green-black door.\nWilliam Michael Harnett was a master of painting that fools the eye. The pimpled skin, the last clinging feathers, the iron hinges and keyhole are rendered so exactly that the flat canvas seems to be a real door.', [
    sp(0.444, 0.417, 0.13, 'Plucked bird', 'Pale, puckered flesh still carries a few stray downy feathers.'),
    sp(0.119, 0.501, 0.07, 'Keyhole plate', 'An ornate brass fitting adds to the illusion of a real door.'),
    sp(0.852, 0.073, 0.07, 'Hinge', 'A metal corner hinge with its screws is painted with sharp shadows.'),
], ["Art Institute of Chicago: For Sunday's Dinner", 'https://www.artic.edu/artworks/111377'])
A('AIC62042', 'Still Life with Dead Game, Fruits and Vegetables in a Market', "A market stall overflows with a deer, a swan, a boar's head, birds and vegetables as the seller doffs his hat.\nFrans Snyders was among the first to enliven sumptuous still life with animals and people. A pickpocket, fighting cocks and a cat add mischief to this large display of plenty.", [
    sp(0.214, 0.342, 0.09, 'Stallholder', 'A white-bearded man in red lifts his black hat in greeting.'),
    sp(0.193, 0.824, 0.14, 'Swan', 'The great white bird hangs limply over the front edge of the counter.'),
    sp(0.458, 0.886, 0.1, 'Fighting cocks', 'Roosters scrap beneath the table among the fallen market produce.'),
], ['Art Institute of Chicago: Still Life with Dead Game, Fruits and Vegetables in a Market', 'https://www.artic.edu/artworks/62042'])
A('AIC60755', 'Landscape with the Ruins of the Castle of Egmond', 'A broken brick tower rises beside still water under a sky of heavy dark clouds.\nThe castle of Egmond was destroyed by the Dutch themselves during the revolt against Spain, so that it could not serve the enemy. Jacob van Ruisdael painted its ruins decades later as a reminder of the struggle for independence.', [
    sp(0.498, 0.438, 0.13, 'Ruined tower', 'The jagged shell of red brick still stands high above the trees.'),
    sp(0.447, 0.876, 0.1, 'Reflection', 'The broken tower is mirrored faintly in the dark, still water below.'),
    sp(0.325, 0.186, 0.15, 'Storm clouds', 'Towering grey masses add to the sombre and reflective mood.'),
], ['Art Institute of Chicago: Landscape with the Ruins of the Castle of Egmond', 'https://www.artic.edu/artworks/60755'])
A('AIC65916', 'Movement', 'Circles, pointed forms, zigzags and chevrons in hot red, yellow and blue jostle across the canvas.\nMarsden Hartley painted this in Berlin in 1913, on the eve of the First World War, drawing on German Expressionism. Its restless energy evokes both the life of the modern city and the movements of a piece of music.', [
    sp(0.41, 0.762, 0.15, 'Red sphere', 'A huge glowing disc anchors the whirl of shapes around it.'),
    sp(0.378, 0.23, 0.11, 'Black peak', 'A tall pointed form rises through the centre like a flame.'),
    sp(0.736, 0.689, 0.11, 'Chevrons', 'A column of white arrowheads marches down the orange band.'),
], ['Art Institute of Chicago: Movement', 'https://www.artic.edu/artworks/65916'])
A('AIC27984', 'Woman before an Aquarium', 'A woman rests her chin on her folded arms and gazes at goldfish in a glass bowl.\nHenri Matisse, who had travelled to North Africa and admired Islamic art, sets the quiet scene against a boldly patterned blue screen. Painting in Nice in the early 1920s, he made stillness and contemplation his real subject.', [
    sp(0.58, 0.382, 0.11, 'Dreaming face', 'Her heavy-lidded eyes are fixed on the bowl in reverie.'),
    sp(0.295, 0.42, 0.11, 'Goldfish bowl', 'Orange fish swim in the clear globe at the centre.'),
    sp(0.305, 0.65, 0.11, 'Pine cones', 'Cones and a green sprig lie across the brown tabletop.'),
], ['Art Institute of Chicago: Woman before an Aquarium', 'https://www.artic.edu/artworks/27984'])
A('AIC146953', 'Two Cows and a Young Bull beside a Fence', 'Three cattle rest and stand beneath an enormous sky beside a fence and a bare tree.\nPaulus Potter, who died young, made farm animals majestic. He studied the texture and colour of their hides and their habitual poses with a loving attention, and the low horizon lets them tower like monuments.', [
    sp(0.277, 0.803, 0.13, 'Resting cow', 'The brown and white animal lies with legs folded in front.'),
    sp(0.554, 0.543, 0.1, 'Young bull', 'His dark head turns to look directly out at the viewer.'),
    sp(0.885, 0.522, 0.11, 'Bare willow', 'A dry, twisted trunk rises beside the wooden fence rails.'),
], ['Art Institute of Chicago: Two Cows and a Young Bull beside a Fence', 'https://www.artic.edu/artworks/146953'])
A('AIC869', 'The Watermill with the Great Red Roof', 'Water spills past a mill with a broad red roof, half screened by dark, feathery trees.\nMeindert Hobbema learned the motif from his teacher Jacob van Ruisdael and returned to watermills more than thirty times. To his contemporaries they could suggest both the passing of human life and Dutch hard work.', [
    sp(0.74, 0.64, 0.11, 'Red roof', 'The warm tiles stand out against the cool greens and greys.'),
    sp(0.7, 0.77, 0.07, 'Spillway', 'A white sheet of water falls from the sluice into the pool.'),
    sp(0.15, 0.745, 0.06, 'Walker in red', 'A small figure on the path gives the wide view its scale.'),
], ['Art Institute of Chicago: The Watermill with the Great Red Roof', 'https://www.artic.edu/artworks/869'])
A('AIC111318', 'Stack of Wheat', 'A single conical stack stands in a frosty field before a band of blue hills.\nClaude Monet painted his series of stacks just outside his house at Giverny in 1890 and 1891, working on several canvases at once as the light changed. The huge stacks, holding the harvest until threshing, became studies of weather and hour.', [
    sp(0.376, 0.477, 0.14, 'The stack', 'Reddish browns flecked with white suggest frost on the straw.'),
    sp(0.508, 0.694, 0.13, 'Frosted ground', 'Short strokes of blue, pink and white cover the winter field.'),
    sp(0.325, 0.26, 0.11, 'Distant hills', 'Cool blue slopes and trees close off the horizon behind.'),
], ['Art Institute of Chicago: Stack of Wheat', 'https://www.artic.edu/artworks/111318'])
A('AIC16560', 'Stack of Wheat (Snow Effect, Overcast Day)', "A dark stack looms on snow-covered ground under a pale, clouded winter sky.\nThis is one of Claude Monet's series painted near his home at Giverny in 1890 and 1891. By returning to the same simple shape in different seasons and weathers, he made light and atmosphere the true subject of each canvas.", [
    sp(0.325, 0.58, 0.14, 'Shadowed stack', 'Deep russet and violet tones give the form its solid weight.'),
    sp(0.386, 0.116, 0.09, 'Veiled sun', 'A faint warm patch glows through the cloud above the hills.'),
    sp(0.854, 0.478, 0.09, 'Village roofs', 'Snowy houses are just visible across the field at the right.'),
], ['Art Institute of Chicago: Stack of Wheat (Snow Effect, Overcast Day)', 'https://www.artic.edu/artworks/16560'])
A('AIC14634', 'Vétheuil', 'The village of Vétheuil and its church glow in soft pinks above their reflection in the Seine.\nIn the summer of 1901 Claude Monet rented a house across the river and painted fifteen views from its balcony. Each keeps the same outlook, recording how light and haze transform it through the day.', [
    sp(0.386, 0.152, 0.09, 'Church tower', 'The pale church rises above the clustered roofs of the village.'),
    sp(0.427, 0.697, 0.14, 'Reflections', 'Broken strokes of cream and rose shimmer on the slow river.'),
    sp(0.203, 0.19, 0.14, 'Hillside', 'Strips of pastel green and pink pattern the slope behind.'),
], ['Art Institute of Chicago: Vétheuil', 'https://www.artic.edu/artworks/14634'])
A('AIC4887', 'Irises', 'Violet irises and long blade-like leaves float in a dense field of green and blue.\nThis almost square canvas belongs to the large paintings Claude Monet began during the First World War. With no horizon or clear depth, the viewer seems both to look down on the garden and to be submerged in it.', [
    sp(0.521, 0.376, 0.13, 'Iris blooms', 'Loose dabs of lilac mark the flowers among the leaves.'),
    sp(0.333, 0.835, 0.13, 'Leaves', 'Long curving yellow-green strokes sweep up from the bottom edge.'),
    sp(0.25, 0.188, 0.17, 'Blue water', 'Deep blues and greens merge so that depth is uncertain.'),
], ['Art Institute of Chicago: Irises', 'https://www.artic.edu/artworks/4887'])
A('AIC93900', 'Portrait of a Man in Costume', 'An old man with a flushed face and dark cap turns sharply from his seat in a russet costume.\nJean-Honoré Fragonard was celebrated for playful scenes of love and leisure. Around 1767 he painted a group of lively figures in fancy dress with astonishing speed, leaving each sweep of the brush plain to see.', [
    sp(0.503, 0.334, 0.13, 'Ruddy features', 'Bold touches of pink and red build the nose and cheeks.'),
    sp(0.413, 0.73, 0.16, 'Slashing strokes', 'The costume is dashed in with broad, visible sweeps of paint.'),
    sp(0.903, 0.689, 0.08, 'Clenched hand', 'His fist at the right adds to the sense of sudden movement.'),
], ['Art Institute of Chicago: Portrait of a Man in Costume', 'https://www.artic.edu/artworks/93900'])
A('AIC55706', 'Cornelius Allerton', 'A stern man in a black coat holds a large book, with a tiny horse standing beside him.\nAmmi Phillips taught himself to paint and travelled through western New England and New York recording its prospering families. Crisp outlines and areas of flat colour give the likeness a striking directness.', [
    sp(0.592, 0.23, 0.11, 'Firm gaze', 'Ruddy cheeks, wisps of hair and a level stare suggest authority.'),
    sp(0.076, 0.699, 0.06, 'Little horse', "The miniature grey animal is a curious clue to the sitter's interests."),
    sp(0.366, 0.887, 0.13, 'Thick volume', 'A weighty leather-bound book with coloured labels rests under his hand.'),
], ['Art Institute of Chicago: Cornelius Allerton', 'https://www.artic.edu/artworks/55706'])
A('AIC4575', 'Judith', 'A powerfully built nude raises a sword, with the severed head of her enemy in the shadows.\nJudith saved her people by winning the confidence of the general Holofernes and then beheading him. Jan Sanders van Hemessen, influenced by Italian art, shows her as a heroine to be both admired and feared.', [
    sp(0.58, 0.146, 0.1, 'Braided crown', 'Plaited hair circles the head of the calm, watchful heroine.'),
    sp(0.189, 0.075, 0.09, 'Raised sword', 'Her muscular arm lifts the weapon high above her shoulder.'),
    sp(0.905, 0.856, 0.09, 'Bag', 'In her other hand she grips dark cloth at her hip.'),
], ['Art Institute of Chicago: Judith', 'https://www.artic.edu/artworks/4575'])
A('AIC150054', 'Elizabeth Beatty and Her Daughter', "A young mother in a brown dress sits on a green sofa beside her daughter in white muslin.\nJoshua Johnson, who worked in Baltimore, is among the earliest known African American professional painters. He records the mother's beaded circlet and the child's coral necklace with care, and often gave young sitters a strawberry to hold.", [
    sp(0.33, 0.23, 0.11, 'Mother', 'Grey eyes look out steadily beneath curls bound with beads.'),
    sp(0.562, 0.835, 0.09, 'Strawberries', 'A sprig of the prized fruit links mother and child.'),
    sp(0.622, 0.532, 0.1, 'Child', 'The solemn little girl holds a berry up to her chest.'),
], ['Art Institute of Chicago: Elizabeth Beatty and Her Daughter', 'https://www.artic.edu/artworks/150054'])
A('AIC184371', 'The Nativity', 'Mary and Joseph kneel in prayer over the infant Jesus before a wide, luminous landscape.\nFra Bartolommeo formed his serene style in Florence by studying Leonardo, Michelangelo and Raphael, and was deeply moved by the preaching of Savonarola. Balanced figures and three hovering angels give the scene a lyrical calm.', [
    sp(0.45, 0.104, 0.11, 'Three angels', 'Winged figures in pink and blue dance together in the sky.'),
    sp(0.421, 0.866, 0.07, 'Infant Jesus', 'The newborn lies on a white cloth and raises one hand.'),
    sp(0.552, 0.417, 0.11, 'Distant town', 'Sunlit buildings and hills stretch away behind the holy family.'),
], ['Art Institute of Chicago: The Nativity', 'https://www.artic.edu/artworks/184371'])
A('AIC90062', 'Ghost Dance (The Vision of Life)', 'Shimmering golden forms seem to move in a ring within a dark woodland clearing.\nRalph Albert Blakelock drew on the Ghost Dance, a Native American religious movement of the late 1880s that looked to the renewal of Indigenous life. The figures dissolve into thick, glowing paint, more vision than description.', [
    sp(0.569, 0.637, 0.13, 'Dancers', 'Flickering patches of gold merge into one another like flames.'),
    sp(0.437, 0.289, 0.1, 'Opening sky', 'A small patch of pale blue sky breaks through between the dark trees.'),
    sp(0.773, 0.232, 0.12, 'Dark foliage', 'Dense brown masses of leaves closely enclose the glowing clearing.'),
], ['Art Institute of Chicago: Ghost Dance (The Vision of Life)', 'https://www.artic.edu/artworks/90062'])
A('AIC196282', 'The Prairie on Fire', "Travellers gather with their horses in a cleared patch while flames redden the sky all around.\nAlvan Fisher, an early American landscape painter, took the scene from James Fenimore Cooper's novel The Prairie of 1827. The frontiersman Natty Bumppo has burned a firebreak to save the party from the advancing blaze.", [
    sp(0.59, 0.536, 0.11, 'The party', 'A white horse and huddled figures stand safe on burnt ground.'),
    sp(0.203, 0.734, 0.08, 'Frontiersman', 'A man with a gun and a dog keeps watch.'),
    sp(0.183, 0.395, 0.14, 'Glowing horizon', 'Fire and smoke roll across the grassland in the distance.'),
], ['Art Institute of Chicago: The Prairie on Fire', 'https://www.artic.edu/artworks/196282'])
A('AIC110661', 'Self-Portrait', 'A bearded young man turns over his shoulder, palette and brushes in hand.\nFrédéric Bazille was in his mid-twenties when he painted this startlingly direct likeness. The dark ground leaves only the tools of his trade to identify him; the easel must stand just out of sight in front of him.', [
    sp(0.516, 0.24, 0.1, 'Sideways glance', 'His sharp eyes meet ours as though interrupted at work.'),
    sp(0.194, 0.647, 0.11, 'Palette', 'Smears of fresh colour crowd the wooden board he holds.'),
    sp(0.625, 0.584, 0.13, 'White sleeve', 'A broad passage of shirt catches the light against the black.'),
], ['Art Institute of Chicago: Self-Portrait', 'https://www.artic.edu/artworks/110661'])
A('AIC19336', 'The Resurrection', "Christ rises with a banner above an angel and a heap of startled, armoured guards.\nFrancesco Boneri, nicknamed Cecco del Caravaggio, was one of Caravaggio's closest followers and may have modelled for him. Hard light, crowded bodies and gleaming armour make the miracle feel startlingly physical and very close to the viewer.", [
    sp(0.479, 0.23, 0.11, 'Risen Christ', 'He floats above the tomb, holding a banner of victory.'),
    sp(0.405, 0.428, 0.08, 'Angel', 'A winged youth in white points upward amid the confusion.'),
    sp(0.276, 0.918, 0.1, 'Fallen arms', 'A shield and pieces of armour lie abandoned in the foreground.'),
], ['Art Institute of Chicago: The Resurrection', 'https://www.artic.edu/artworks/19336'])
A('AIC59944', 'The Laundress', "A woman stands with her hands on her hips beside a basket of washing.\nPierre-Auguste Renoir's model, Nini Lopez, posed for many of his scenes of modern life. He painted this soon after illustrating Émile Zola's novel about a laundress, yet gives the subject charm, colour and confidence rather than grim hardship.", [
    sp(0.431, 0.146, 0.09, 'Rosy face', 'Pink cheeks and auburn hair glow warmly against the cool blues.'),
    sp(0.277, 0.417, 0.07, 'Hands on hips', 'Her relaxed stance suggests a short pause between two tiring household tasks.'),
    sp(0.831, 0.73, 0.12, 'Laundry basket', 'White linen is heaped high in loose, lively broken strokes.'),
], ['Art Institute of Chicago: The Laundress', 'https://www.artic.edu/artworks/59944'])
A('AIC79777', 'Portrait of a Donor', 'A young man with long hair joins his hands in prayer before a window overlooking a river.\nHans Memling painted this as one wing of a hinged diptych, with the Virgin and Child facing the sitter. The reverse shows Saint Anthony of Padua. The landscape and vase of carnations are typical of his calm precision.', [
    sp(0.224, 0.756, 0.09, 'Praying hands', 'His fingers are pressed together in devotion above an open prayer book.'),
    sp(0.14, 0.225, 0.09, 'River view', 'A church tower and water appear through the little window.'),
    sp(0.89, 0.12, 0.08, 'Carnations', 'Red flowers stand in a vase on the ledge behind him.'),
], ['Art Institute of Chicago: Portrait of a Donor', 'https://www.artic.edu/artworks/79777'])
A('AIC8969', 'Beggar with Oysters (Philosopher)', 'A bearded man wrapped in a dark blue cloak stands against blank shadow, oyster shells at his feet.\nÉdouard Manet painted a set of poor men he called philosophers, echoing old images of Stoic sages whose poverty signalled wisdom. The life-size format, inspired by Velázquez, gives the figure unexpected dignity.', [
    sp(0.466, 0.188, 0.09, 'Knowing look', 'Under a battered hat he eyes the viewer with wry amusement.'),
    sp(0.537, 0.417, 0.14, 'Blue cloak', 'A heavy wrap falls in broad, simple folds around him.'),
    sp(0.86, 0.929, 0.09, 'Oyster shells', 'A small still life of shells and straw lies beside him.'),
], ['Art Institute of Chicago: Beggar with Oysters (Philosopher)', 'https://www.artic.edu/artworks/8969'])
A('AIC21937', 'Adoration of the Magi', 'Three richly dressed kings bring gifts to the infant Jesus among classical ruins.\nThis is one of the earliest known works by Jan van Scorel, who later travelled to Italy. It joins northern delight in fine landscape, costume and faces with ornamented columns that look to the art of the south.', [
    sp(0.386, 0.525, 0.11, 'Mother and child', 'Mary holds the baby as the eldest king kneels to kiss him.'),
    sp(0.244, 0.613, 0.14, 'Golden robe', 'A brilliant yellow brocade spreads richly across the steps in the foreground.'),
    sp(0.641, 0.225, 0.13, 'Far army', 'Tiny riders wind through the hills behind the ruined wall.'),
], ['Art Institute of Chicago: Adoration of the Magi', 'https://www.artic.edu/artworks/21937'])
A('AIC864', 'Portrait of a Man with a Pink', "A man in a broad grey hat holds a small flower against a blue background with a painted arch.\nQuentin Massys painted this fairly early in his career for Antwerp's growing market of patrons. The pink was often a token of engagement or devotion, and the sitter's lined face is observed with unusual frankness.", [
    sp(0.509, 0.397, 0.11, 'Lined face', 'Sharp eyes, a long nose and firm mouth are minutely drawn.'),
    sp(0.223, 0.772, 0.07, 'The pink', 'A tiny dark flower is held delicately between his fingers.'),
    sp(0.477, 0.188, 0.14, 'Grey hat', 'The wide brim frames his head like a soft halo.'),
], ['Art Institute of Chicago: Portrait of a Man with a Pink', 'https://www.artic.edu/artworks/864'])
A('AIC16564', 'Branch of the Seine near Giverny (Mist)', 'Trees and their reflections melt into a veil of lilac and blue morning mist.\nIn 1897 Claude Monet rose before dawn and rowed to the same spot on the Seine for months, working on fourteen canvases in turn as the light shifted. The hazy calm is the result of patient, deliberate reworking.', [
    sp(0.264, 0.23, 0.15, 'Willow mass', 'Soft dark foliage hangs down on the left above the water.'),
    sp(0.508, 0.503, 0.12, 'Open mist', 'Pale pink and blue dissolve the line between river and sky.'),
    sp(0.285, 0.838, 0.12, 'Reflection', 'The shapes of the bank are doubled faintly in the stream.'),
], ['Art Institute of Chicago: Branch of the Seine near Giverny (Mist)', 'https://www.artic.edu/artworks/16564'])
A('AIC133859', 'Lady Reading the Letters of Heloise and Abelard', "A young woman leans back in reverie, an open book in her hand and her gown slipping from her shoulder.\nShe has been reading the letters of the doomed medieval lovers Heloise and Abelard. Bernard d'Agesci surrounds her with a letter, music and love poetry that hint at leisure and longing.", [
    sp(0.512, 0.23, 0.11, 'Rapt expression', 'Upturned eyes and parted lips show how the story moves her.'),
    sp(0.661, 0.783, 0.09, 'Open book', 'Her fingers still carefully keep the page she was just reading.'),
    sp(0.661, 0.918, 0.08, 'Pearls', 'A string of pearls trails carelessly over the near edge of the table.'),
], ['Art Institute of Chicago: Lady Reading the Letters of Heloise and Abelard', 'https://www.artic.edu/artworks/133859'])
A('AIC191183', 'Madame Paul Escudier (Louise Lefevre)', 'A woman in a deep blue gown stands in a dim Parisian room, lit from behind by tall windows.\nJohn Singer Sargent set aside the usual flattering clarity of portraiture and made the drama of light and shadow the main event. The approach grew from his studies of darkened interiors painted on his travels.', [
    sp(0.584, 0.271, 0.07, 'Shadowed face', 'Her features emerge softly from the dusk of the room.'),
    sp(0.793, 0.188, 0.09, 'Window curtains', 'Brilliant white drapes are slashed in with a few rapid strokes.'),
    sp(0.224, 0.689, 0.11, 'Green chair', 'A plush teal seat glows against the red patterned carpet.'),
], ['Art Institute of Chicago: Madame Paul Escudier (Louise Lefevre)', 'https://www.artic.edu/artworks/191183'])
A('AIC159722', 'Mrs. Charles Deering (Marion Denison Whipple)', "A young woman in a russet jacket and white lace front rests her arm on a chair and looks directly out.\nHer husband, a Chicago businessman, was a lifelong friend and patron of John Singer Sargent and a benefactor of the city's art museum. The brushwork is loose and sure around a carefully painted face.", [
    sp(0.542, 0.313, 0.12, 'Direct gaze', 'Her large dark eyes engage the viewer with calm, steady attention.'),
    sp(0.466, 0.772, 0.09, 'Hanging hand', 'Long fingers drop with easy grace from the chair back.'),
    sp(0.643, 0.689, 0.11, 'Lace front', 'Quick, broken touches of white paint suggest the delicate frills.'),
], ['Art Institute of Chicago: Mrs. Charles Deering (Marion Denison Whipple)', 'https://www.artic.edu/artworks/159722'])
A('AIC57191', 'On the Nile', 'A long houseboat with tall slanting spars is moored on the river shore as travellers rest beside their animals.\nEugène Fromentin, painter and writer, visited Egypt and recorded it in a diary as well as in paint. The low horizon leaves most of the canvas to a clear, fading sky.', [
    sp(0.427, 0.766, 0.1, 'Houseboat', 'The dark hull of the sailing boat sits low on the water.'),
    sp(0.264, 0.392, 0.13, 'Long yard', 'A great slanting spar cuts across the pale evening sky.'),
    sp(0.732, 0.819, 0.11, 'Caravan', 'Camels, donkeys and robed figures gather together on the sand nearby.'),
], ['Art Institute of Chicago: On the Nile', 'https://www.artic.edu/artworks/57191'])
A('AIC59956', 'The Wedding of Peleus and Thetis', 'Gods feast around a table as a golden apple brings trouble to the wedding.\nPeter Paul Rubens made this rapid oil sketch for the decoration of a hunting lodge of King Philip IV of Spain. The goddess of discord has thrown the apple into the gathering, a quarrel that will lead to the Trojan War.', [
    sp(0.22, 0.16, 0.11, 'Helmeted goddess', 'An armed figure with a tall spear rises at the left.'),
    sp(0.47, 0.11, 0.1, 'Winged figures', 'Airy shapes hover above the company, sketched in thin paint.'),
    sp(0.7, 0.61, 0.11, 'White cloth', 'The table with its basket of fruit anchors the lively group.'),
], ['Art Institute of Chicago: The Wedding of Peleus and Thetis', 'https://www.artic.edu/artworks/59956'])
A('AIC9672', 'Christ Receiving the Children', 'Jesus reclines on stone steps as mothers bring their children to him, while the disciples stand by.\nIn the Gospel story he rebukes those who would keep the little ones away. Sébastien Bourdon dresses everyone in antique drapery and sets them among clear geometric buildings, much in the manner of Poussin.', [
    sp(0.407, 0.541, 0.1, 'Christ', 'Reclining in blue, he turns towards the women and children.'),
    sp(0.692, 0.392, 0.1, 'Disciples', 'Tall figures in white and orange robes look on and confer.'),
    sp(0.427, 0.811, 0.09, 'Two boys', 'A pair of small children wait shyly on the lower step.'),
], ['Art Institute of Chicago: Christ Receiving the Children', 'https://www.artic.edu/artworks/9672'])
A('AIC235046', 'The Harvest of Buckwheat', 'Women in black work among red sheaves and flowering buckwheat below dark fields and a pink sky.\nPaul Sérusier, a founder of the group called the Nabis, painted rural Brittany in simplified shapes. The high, narrow format and asymmetry reflect his interest in Japanese prints, then circulating widely in France.', [
    sp(0.678, 0.501, 0.09, 'Stooping woman', 'A dark figure bends to her task amid the harvest.'),
    sp(0.504, 0.814, 0.14, 'Buckwheat flowers', 'Countless pale dots carpet the lower part of the field.'),
    sp(0.243, 0.292, 0.09, 'Poplars', 'Two slender dark trees rise sharply against the patterned hills.'),
], ['Art Institute of Chicago: The Harvest of Buckwheat', 'https://www.artic.edu/artworks/235046'])
A('AIC2156', 'Lights of Other Days', 'Old lanterns, candlesticks, lamps and tattered books crowd a narrow wooden shelf.\nJohn Frederick Peto often painted worn and discarded things with a mood of nostalgia. Nearly spent candles and rusty lamps speak quietly of older ways of life that were fading as electric light spread into ordinary American homes.', [
    sp(0.24, 0.33, 0.09, 'Tall lantern', 'A tall glass lantern stands prominently towards the left of the shelf.'),
    sp(0.61, 0.2, 0.1, 'Tin lantern', 'A pierced metal lantern still holds a short stub of candle.'),
    sp(0.56, 0.745, 0.08, 'Hanging pot', 'A dented can juts precariously over the edge of the shelf.'),
], ['Art Institute of Chicago: Lights of Other Days', 'https://www.artic.edu/artworks/2156'])
A('AIC11434', 'Salome with the Head of Saint John the Baptist', 'A young woman in pale pink and gold receives a severed head on a platter from a kneeling page.\nSalome asked for the head of John the Baptist as her reward for dancing before Herod. Guido Reni treats the gruesome moment with poised grace, soft colour and a strange stillness.', [
    sp(0.42, 0.2, 0.09, 'Salome', 'Her calm, lowered gaze is unsettling given what she receives.'),
    sp(0.7, 0.425, 0.08, 'The head', 'The pale face of the prophet rests on the dish.'),
    sp(0.76, 0.62, 0.11, 'Kneeling page', 'A boy in green drops to one knee to present it.'),
], ['Art Institute of Chicago: Salome with the Head of Saint John the Baptist', 'https://www.artic.edu/artworks/11434'])
A('AIC16298', 'Portrait of Jean Gros', 'A young man with a neat fringe joins his hands in prayer against a deep blue ground.\nThe panel once formed half of a small folding diptych, and the coat of arms and motto on its back identify Jean Gros, an official of the court of Burgundy. It comes from the workshop of Rogier van der Weyden.', [
    sp(0.493, 0.323, 0.13, 'Devout face', 'His eyes look past us towards the object of his prayer.'),
    sp(0.215, 0.835, 0.11, 'Ringed hands', 'Long fingers meet in prayer, one wearing a gold ring.'),
    sp(0.573, 0.574, 0.1, 'Red collar', 'A band of crimson and white separates the face from black.'),
], ['Art Institute of Chicago: Portrait of Jean Gros', 'https://www.artic.edu/artworks/16298'])

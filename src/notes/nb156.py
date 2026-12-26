# Batch 156: more paintings not yet in the library.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('Q106549467', 'The Grand Canal', "Venice's great waterway curves away between palaces under a soft, hazy sky.\nArthur Streeton, one of the leading Australian painters of his generation, worked in Venice in 1908. He looks down on the canal from a height, breaking the water and the pink and white house fronts into quick touches of bright paint.", [
    sp(0.193, 0.821, 0.11, 'Gondolas', 'Long black boats glide across the water at the lower left.'),
    sp(0.854, 0.402, 0.12, 'Red roofs', 'Warm tiled roofs step back along the right bank of the canal.'),
    sp(0.478, 0.318, 0.07, 'Distant bridge', 'A pale arch closes the view where the canal turns out of sight.'),
], ['Wikidata: The Grand Canal', 'https://www.wikidata.org/wiki/Q106549467'])
A('Q119043211', 'The Royal Procession at the Opening of the New London Bridge', 'Crowds press round a royal party beneath huge billowing flags.\nGeorge Jones painted this to record the first of August 1831, when William IV and Queen Adelaide opened the new London Bridge. The tall column commemorating the Great Fire rises behind, and a church tower stands at the right. Buildings crowd in on both sides.', [
    sp(0.486, 0.762, 0.09, 'Royal party', 'Figures in white and blue stand in an open space at the centre.'),
    sp(0.205, 0.24, 0.13, 'Great flag', 'A red banner swells across the sky and dominates the scene.'),
    sp(0.742, 0.459, 0.07, 'The Monument', 'The slender column in memory of the Great Fire stands against the sky.'),
], ['Wikidata: The Royal Procession at the Opening of the New London Bridge', 'https://www.wikidata.org/wiki/Q119043211'])
A('Q112967923', 'Burial on the Plains', 'Riders pause beside a fresh mound of earth on an endless prairie.\nRichard Lorenz, born in Germany, made his name painting the American West. Here the horses, dogs and weary men wait quietly around the grave, and the flat horizon makes their loss seem very lonely. Rifles hang ready beside the saddles.', [
    sp(0.203, 0.807, 0.09, 'The grave', 'A low heap of dark soil is marked by short wooden stakes.'),
    sp(0.559, 0.308, 0.09, 'Mounted man', 'A bearded rider in a broad hat bows his head on a pale horse.'),
    sp(0.342, 0.689, 0.07, 'Dog', 'A white dog with a brown head stands beside the freshly turned earth.'),
], ['Wikidata: Burial on the Plains', 'https://www.wikidata.org/wiki/Q112967923'])
A('Q119007803', "Blackfriars Bridge and St Paul's, London", "The dome of St Paul's rises behind the arches of a new stone bridge over the Thames.\nWilliam Marlow painted many views of London's river. Blackfriars Bridge, designed by Robert Mylne, was one of the great works of the age, and Marlow sets its elegant arches against a broad cloudy sky.", [
    sp(0.559, 0.363, 0.09, 'The dome', "St Paul's stands high above the roofs on the north bank."),
    sp(0.529, 0.626, 0.12, 'The arches', 'Rounded stone spans with paired columns stride across the river.'),
    sp(0.336, 0.831, 0.07, 'Rowing boat', 'Watermen work a small boat in the foreground on the calm river.'),
], ["Wikidata: Blackfriars Bridge and St Paul's, London", 'https://www.wikidata.org/wiki/Q119007803'])
A('Q119011143', 'David Garrick as Richard III', 'An actor strides forward with sword raised, a fur-trimmed royal robe swinging from his shoulders.\nNathaniel Dance-Holland painted David Garrick in 1771 in the part that first made him famous. Behind him a battle rages, so that the stage performance is shown as if it were the field of Bosworth itself.', [
    sp(0.486, 0.313, 0.07, 'His face', 'Wide eyes and a tense mouth convey the desperate king.'),
    sp(0.436, 0.177, 0.1, 'The sword', 'A long blade cuts diagonally up across the dark sky.'),
    sp(0.168, 0.605, 0.08, 'Battle', 'Tiny horsemen and soldiers clash in the distance at the left.'),
], ['Wikidata: David Garrick as Richard III', 'https://www.wikidata.org/wiki/Q119011143'])
A('Q119021457', "The Earl of Warwick's Vow Previous to the Battle of Towton", 'An armoured man holds his sword to his lips beside a fallen white horse.\nHenry Tresham shows the Earl of Warwick during the Wars of the Roses. The story tells that before the Battle of Towton in 1461 he killed his own horse and swore on the sword to fight on foot with his men.', [
    sp(0.557, 0.198, 0.07, 'Warwick', 'He bends over the hilt of his sword as he makes his oath.'),
    sp(0.778, 0.626, 0.13, 'Fallen horse', 'The white charger sinks to the ground at the right of the picture.'),
    sp(0.674, 0.084, 0.1, 'Red cloak', 'A scarlet cloak flies out behind him like a banner.'),
], ["Wikidata: The Earl of Warwick's Vow Previous to the Battle of Towton", 'https://www.wikidata.org/wiki/Q119021457'])
A('Q119032865', 'The Cheat Detected', 'A card game has ended in uproar, with a table overturned and a man seized by the throat.\nEdward Bird, a Bristol painter of everyday life, made this in 1814. Every face reacts differently, from the angry man in red to the startled onlookers and the barking dog. Crockery lines the shelf behind.', [
    sp(0.386, 0.358, 0.09, 'The accuser', 'A man in a red waistcoat lunges and grabs the other by the neck.'),
    sp(0.549, 0.716, 0.1, 'Upset table', 'The table tips over and throws things across the floor.'),
    sp(0.712, 0.588, 0.06, 'The dog', 'A brown dog joins the quarrel from behind the chairs.'),
], ['Wikidata: The Cheat Detected', 'https://www.wikidata.org/wiki/Q119032865'])
A('Q117253037', 'The Signing of the National Covenant in Greyfriars Kirkyard', 'A great crowd gathers in an Edinburgh churchyard to sign a document spread on a tombstone.\nWilliam Allan painted this in 1838, two hundred years after the event. The Covenant of 1638 pledged Scots to defend their Presbyterian church against changes ordered by Charles I. The castle rock looms at the right.', [
    sp(0.549, 0.654, 0.09, 'The signing', 'People lean over the flat tomb to add their names.'),
    sp(0.78, 0.245, 0.09, 'Banner', 'A pale blue flag with lettering rises above the heads.'),
    sp(0.264, 0.719, 0.08, 'Kneeling woman', 'Women and children at the front watch with solemn faces.'),
], ['Wikidata: The Signing of the National Covenant in Greyfriars Kirkyard', 'https://www.wikidata.org/wiki/Q117253037'])
A('Q119022558', 'The Death of Archbishop Sharpe', 'Armed men close in on an elderly clergyman as a young woman tries to protect him.\nJohn Opie painted this in 1797. Archbishop James Sharp of St Andrews was killed in 1679 by Covenanters who saw him as a traitor to their cause, and his daughter was with him on the road.', [
    sp(0.735, 0.376, 0.09, 'The archbishop', 'His white hair and pale face stand out as he looks up in fear.'),
    sp(0.544, 0.47, 0.09, 'His daughter', 'She throws herself between her father and the men attacking him.'),
    sp(0.585, 0.177, 0.08, 'Raised weapon', 'A man in red lifts his arms to strike from behind.'),
], ['Wikidata: The Death of Archbishop Sharpe', 'https://www.wikidata.org/wiki/Q119022558'])
A('Q119032882', 'Brutus Exhorting the Romans to Revenge the Death of Lucretia', "A Roman raises his arm before a crowd on the steps of a temple, where a woman's body lies.\nCharles Lock Eastlake painted this in 1814, as a young man. In the old story Lucretia took her own life after being wronged by a king's son, and Brutus swore to drive the kings from Rome.", [
    sp(0.285, 0.42, 0.09, 'Brutus', 'Helmeted and cloaked in red, he calls on the people with arm raised.'),
    sp(0.498, 0.447, 0.08, 'Lucretia', 'Her body lies on white cloth at the top of the steps.'),
    sp(0.508, 0.813, 0.07, 'Seated child', 'A child sits alone on the steps, turned away from the clamour.'),
], ['Wikidata: Brutus Exhorting the Romans to Revenge the Death of Lucretia', 'https://www.wikidata.org/wiki/Q119032882'])
A('Q132153627', 'The Return of the Holy Family from the Flight into Egypt', 'Mary and Joseph walk home with the child Jesus between them.\nJacob Jordaens, one of the leading painters of Antwerp, gives the holy family the look of sturdy country people. Strong light, rich red drapery and a little dog at their feet make the journey feel close and real. A dark stormy sky fills the left side.', [
    sp(0.433, 0.25, 0.09, 'Mary', 'She holds her straw hat against the wind and glances down.'),
    sp(0.555, 0.616, 0.07, 'The child', "The fair-haired boy looks up as he holds his parents' hands."),
    sp(0.135, 0.897, 0.07, 'The dog', 'A spaniel trots along at the lower left of the picture.'),
], ['Wikidata: The Return of the Holy Family from the Flight into Egypt', 'https://www.wikidata.org/wiki/Q132153627'])
A('Q17276273', 'The Violin Player', "A smiling young woman with feathers in her hair holds a violin and bow.\nGerard van Honthorst painted this in 1626. He had studied in Rome and brought back Caravaggio's strong lighting, and in Utrecht he became famous for life-size musicians who seem to lean out towards the viewer. A striped sash is wrapped round her.", [
    sp(0.52, 0.292, 0.09, 'Her smile', 'Bright eyes and parted lips invite the viewer to join in.'),
    sp(0.413, 0.104, 0.11, 'Feathers', 'Red and yellow plumes make a lively crown above her dark hair.'),
    sp(0.707, 0.605, 0.11, 'Violin', 'The pale wooden instrument catches the light across her front.'),
], ['Wikidata: The Violin Player', 'https://www.wikidata.org/wiki/Q17276273'])
A('Q21617762', 'Minerva Visits the Muses', 'The armed goddess arrives where the Muses are making music in a wide mountain landscape.\nHendrick van Balen painted the figures of this Antwerp work around 1617, when painters often shared a picture with a landscape specialist. Above the rocks the winged horse Pegasus strikes the spring of inspiration. A waterfall tumbles down at the right.', [
    sp(0.183, 0.707, 0.08, 'Minerva', 'In helmet and with shield, the goddess of wisdom approaches from the left.'),
    sp(0.539, 0.736, 0.1, 'The Muses', 'Women play instruments and sing together around a small organ.'),
    sp(0.854, 0.317, 0.07, 'Pegasus', 'A white winged horse rears above the waterfall on the rocks.'),
], ['Wikidata: Minerva Visits the Muses', 'https://www.wikidata.org/wiki/Q21617762'])
A('Q21716705', 'Glass of Lemonade', 'A young man stirs a drink in a glass held by a young woman while an older woman watches.\nGerard ter Borch painted this around 1663. His quiet scenes of courtship leave much unsaid, and the shimmering satin shows the skill in painting cloth for which he was admired. The room around them is left dim.', [
    sp(0.222, 0.397, 0.08, 'The young woman', 'She lowers her eyes beneath a dark hood tied under her chin.'),
    sp(0.288, 0.616, 0.08, 'The glass', 'Their hands meet around the glass at the centre of the picture.'),
    sp(0.235, 0.73, 0.1, 'Satin skirt', 'Glossy folds of pale gold satin spill down to the floor.'),
], ['Wikidata: Glass of Lemonade', 'https://www.wikidata.org/wiki/Q21716705'])
A('Q19905326', 'Portrait of an Old Woman', 'An elderly woman sits with her hands folded, wearing a white ruff and lace-edged cap.\nJacob Adriaensz Backer worked in Amsterdam at the same time as Rembrandt. He records the lined skin and alert eyes with sympathy, against a plain brown ground that keeps all attention on her. Her dark gown is edged with fur.', [
    sp(0.513, 0.397, 0.08, 'Her face', 'Bright, watchful eyes look to one side from under the lace cap.'),
    sp(0.518, 0.522, 0.09, 'Ruff', 'A broad pleated collar frames the face in crisp white.'),
    sp(0.513, 0.877, 0.09, 'Folded hands', 'Her clasped hands are painted with close attention to age.'),
], ['Wikidata: Portrait of an Old Woman', 'https://www.wikidata.org/wiki/Q19905326'])
A('Q19911426', 'The Martyrdom of Saint Barbara', 'A young woman in a red dress kneels calmly as a swordsman seizes her hair.\nLucas Cranach the Elder painted this around 1510. Legend says that Barbara was imprisoned and finally beheaded by her own father for becoming a Christian, and Cranach dresses everyone in the finery of his own day.', [
    sp(0.533, 0.522, 0.08, 'Saint Barbara', 'She joins her hands and bows her head without struggling.'),
    sp(0.602, 0.344, 0.09, 'The executioner', 'A man in striped clothes swings back a great curved blade.'),
    sp(0.88, 0.918, 0.07, 'Coat of arms', 'A painted shield in the corner records the family linked with the work.'),
], ['Wikidata: The Martyrdom of Saint Barbara', 'https://www.wikidata.org/wiki/Q19911426'])
A('Q20010722', 'Musical Party in a Hall', 'Fashionable people make music in a lofty marble hall.\nPieter de Hooch painted this around 1664, when he lived in Amsterdam and turned to grander settings. The receding floor tiles and tall arches show his delight in perspective, while a small dog adds an informal note. A man in black stands watching at the left.', [
    sp(0.452, 0.689, 0.09, 'Woman in yellow', 'She sits with a sheet of music spread across her glowing satin skirt.'),
    sp(0.565, 0.417, 0.13, 'Great arch', 'A monumental round-headed doorway opens in the wall behind the company.'),
    sp(0.803, 0.835, 0.06, 'Little dog', 'A small brown dog stands alone on the chequered floor near a railing.'),
], ['Wikidata: Musical Party in a Hall', 'https://www.wikidata.org/wiki/Q20010722'])
A('Q20083777', 'Crucifixion', 'Christ hangs on the cross under a darkened sky while mourners gather below.\nAnthony van Dyck, the gifted follower of Rubens, painted this altarpiece around 1630. Mary Magdalene embraces the foot of the cross in yellow silk, and the slender pale body stands out against storm clouds. A horseman can be seen below at the left.', [
    sp(0.315, 0.303, 0.08, 'Christ', 'His head is turned upwards towards the darkened sky and pale sun.'),
    sp(0.45, 0.73, 0.08, 'Magdalene', 'Kneeling with loosened golden hair, she clings to the wood.'),
    sp(0.76, 0.57, 0.08, 'Mourners', 'Figures in red and blue look up in grief at the right.'),
], ['Wikidata: Crucifixion', 'https://www.wikidata.org/wiki/Q20083777'])
A('Q20184860', 'Pictura (An Allegory of Painting)', 'A young woman holds a palette and brushes and wears a mask on a golden chain.\nFrans van Mieris the Elder painted this small arched panel in 1661. She stands for the art of painting itself: the mask suggests imitation, and the little statue shows that painters learn from sculpture.', [
    sp(0.534, 0.323, 0.08, 'Her gaze', 'She looks straight out, calm and wide-eyed, with hair drawn back.'),
    sp(0.234, 0.829, 0.09, 'Palette', 'Dabs of pigment sit ready beside a bunch of brushes.'),
    sp(0.489, 0.685, 0.08, 'Statue and mask', 'A small white figure and a face mask are held close to her body.'),
], ['Wikidata: Pictura (An Allegory of Painting)', 'https://www.wikidata.org/wiki/Q20184860'])
A('Q20421229', 'Mount St Michael, Cornwall', 'A castle-crowned island towers over a rough sea where small boats struggle.\nClarkson Stanfield had served at sea before becoming a painter, and he knew how waves behave. In this work of 1830 the Cornish landmark stands firm while clouds and water churn around it. Wreckage floats in the foreground.', [
    sp(0.285, 0.263, 0.09, 'The castle', 'Towers and walls of pale stone crown the steep rock above the shore.'),
    sp(0.59, 0.69, 0.1, 'Struggling boat', 'Men crouch in a heavily tossed boat beside broken masts and timbers.'),
    sp(0.671, 0.133, 0.13, 'Storm clouds', 'Great white and grey masses of cloud pile up behind the island.'),
], ['Wikidata: Mount St Michael, Cornwall', 'https://www.wikidata.org/wiki/Q20421229'])
A('Q20991666', 'Blue Pacific', 'A tall, narrow view looks along sandstone cliffs to a deep blue sea.\nArthur Streeton painted this in 1890, when he and his friends were working outdoors around Sydney. Tiny figures and a toy boat give scale to the glaring rock, the bright water and the wide summer sky. A far headland closes the horizon.', [
    sp(0.116, 0.71, 0.113, 'The ocean', 'Intense blue fills the left side and meets the pale horizon.'),
    sp(0.478, 0.532, 0.08, 'Figures', 'Small people stand and sit along the edge of the cliff.'),
    sp(0.707, 0.845, 0.07, 'Toy boat', 'A little sailing boat rests on the pink rock near the bottom.'),
], ['Wikidata: Blue Pacific', 'https://www.wikidata.org/wiki/Q20991666'])
A('Q21012279', 'Landscape with a Windmill near a Town Moat', 'A windmill stands above a quiet waterway beneath towering white clouds.\nJacob van Ruisdael was the most versatile Dutch landscape painter of the seventeenth century. Dark trees, a plank bridge and the still moat lead the eye towards the edge of a town. A moored boat lies in the shadows at the left.', [
    sp(0.854, 0.5, 0.08, 'Windmill', 'Its sails show pale against the sky above the rooftops.'),
    sp(0.59, 0.744, 0.08, 'Plank bridge', 'A figure crosses the narrow plank footbridge with a dog trotting ahead.'),
    sp(0.712, 0.221, 0.14, 'Heaped clouds', 'Heaped white and grey clouds take up much of the picture and set its mood.'),
], ['Wikidata: Landscape with a Windmill near a Town Moat', 'https://www.wikidata.org/wiki/Q21012279'])
A('Q21075794', 'Travellers near a Village', 'A rider on a white horse passes an old house shaded by a great oak.\nIsaac van Ostade, younger brother of Adriaen, painted village life and roadside halts in the few years before his early death. Warm light picks out the travellers on the rough track. Country people stand talking by the doorway.', [
    sp(0.335, 0.803, 0.07, 'The rider', 'A man on a pale horse pauses on the road.'),
    sp(0.502, 0.23, 0.14, 'Great oak', 'Its spreading green crown rises high against the pale cloudy sky.'),
    sp(0.873, 0.553, 0.09, 'Dead tree', 'Bare twisted branches reach out sharply across the right side.'),
], ['Wikidata: Travellers near a Village', 'https://www.wikidata.org/wiki/Q21075794'])
A('Q24930037', 'Portrait of an Aristocratic Saxon Lady', "A young woman in slashed sleeves and heavy gold chains looks coolly out from a blue ground.\nLucas Cranach the Elder, court painter in Saxony, dated this 1534. The sharp outlines and rich ornament show off the sitter's rank, though her name is no longer known. A net cap holds back the hair.", [
    sp(0.478, 0.25, 0.1, 'Her face', 'A pale, smooth face with narrow eyes gives little away.'),
    sp(0.448, 0.501, 0.11, 'Gold chains', 'Layers of necklaces and links cover her shoulders and chest.'),
    sp(0.836, 0.71, 0.11, 'Slashed sleeves', 'Puffs of white fabric burst through openings cut in the brown sleeves.'),
], ['Wikidata: Portrait of an Aristocratic Saxon Lady', 'https://www.wikidata.org/wiki/Q24930037'])
A('Q25444058', 'Visitation', "Two women meet on a winding path, each laying a hand on the other's body.\nRogier van der Weyden painted this around 1437. Mary visits her elderly cousin Elizabeth, and both are expecting children: Jesus and John the Baptist. A detailed castle and garden stretch behind them. A small tree rises at the left.", [
    sp(0.363, 0.49, 0.07, 'The greeting', 'Their hands reach out to feel for the unborn children they carry.'),
    sp(0.588, 0.334, 0.07, 'Elizabeth', 'The older woman in red and a white veil leans towards her guest.'),
    sp(0.657, 0.188, 0.13, 'The house', 'Gables and a tower rise on the hill behind the women.'),
], ['Wikidata: Visitation', 'https://www.wikidata.org/wiki/Q25444058'])
A('Q25569090', 'The Chess Players', 'A man and a woman bend over a chessboard in a panelled room with a tiled floor.\nCornelis de Man, a painter from Delft, shared the interest of his neighbours Vermeer and de Hooch in light and space. The man raises his hand as if the game has taken a surprising turn.', [
    sp(0.641, 0.417, 0.08, 'Raised hand', 'His open raised palm suggests surprise at a move, or perhaps surrender.'),
    sp(0.181, 0.814, 0.07, 'The cat', 'A grey cat sits on the floor and looks out at the viewer.'),
    sp(0.69, 0.605, 0.09, 'The woman', 'In a green jacket trimmed with fur, she leans over the board.'),
], ['Wikidata: The Chess Players', 'https://www.wikidata.org/wiki/Q25569090'])
A('Q26493012', 'A Woman Singing and a Man with a Cittern', 'A young woman sings from a sheet of music while a man plays beside her.\nGodfried Schalcken was a pupil of Gerrit Dou and learned from him to paint with a very fine finish. Fur, satin and a patterned table carpet are all rendered with great care inside the painted arch.', [
    sp(0.367, 0.511, 0.08, 'The singer', 'She looks up with parted lips while marking time with her hand.'),
    sp(0.719, 0.699, 0.09, 'Cittern', 'The man plucks a small long-necked stringed instrument held against his chest.'),
    sp(0.768, 0.877, 0.05, 'Flower', 'A single pink bloom lies on the richly patterned table carpet.'),
], ['Wikidata: A Woman Singing and a Man with a Cittern', 'https://www.wikidata.org/wiki/Q26493012'])
A('Q26693136', 'An Estuary with Fishing Boats and Two Frigates', 'Small boats lie on a flat grey estuary under an enormous sky of rolling cloud.\nJan van Goyen painted many such views of Dutch waterways, using a few muted colours laid on thinly and quickly. In this work of 1653 the far shore is barely more than a line. Low light silvers the water.', [
    sp(0.346, 0.675, 0.09, 'Sailing boat', 'A tall brown sail stands up against the pale water.'),
    sp(0.641, 0.637, 0.07, 'Frigate', 'A larger ship fires a gun, sending up a puff of white smoke.'),
    sp(0.488, 0.928, 0.068, 'Rowing boat', 'Men crowd into a low boat near the shore in front.'),
], ['Wikidata: An Estuary with Fishing Boats and Two Frigates', 'https://www.wikidata.org/wiki/Q26693136'])
A('Q26526455', 'Portrait of François Langlois', 'A bearded man in red plays the bagpipe and turns with a lively smile.\nAnthony van Dyck painted his friend François Langlois, a French publisher and art dealer who was also a keen musician. Dressed like a wandering player, he seems caught in the middle of a tune. A cloudy blue sky opens behind.', [
    sp(0.442, 0.313, 0.09, 'His face', 'Under a wide hat he glances sideways with evident good humour.'),
    sp(0.714, 0.563, 0.1, 'Bagpipe', 'His fingers cover the holes of the pipe beneath the bag.'),
    sp(0.104, 0.918, 0.06, 'The dog', "A hound's head peers in at the lower left corner."),
], ['Wikidata: Portrait of François Langlois', 'https://www.wikidata.org/wiki/Q26526455'])
A('Q27346819', 'The Vegetable Market in Amsterdam', 'Sellers and shoppers crowd beneath a large tree beside a canal.\nGabriel Metsu painted this around 1660, the best known of his market scenes. A gossiping woman, a stylish man, a maid with her pail, dogs and a rooster each add their own small story. Tall brick house fronts line the far bank.', [
    sp(0.616, 0.72, 0.07, 'The maid', 'A young woman in a white apron stands with a metal pail.'),
    sp(0.9, 0.77, 0.06, 'Rooster', 'A cock perches on an upturned basket at the lower right.'),
    sp(0.362, 0.23, 0.15, 'Market shade', 'Spreading branches full of leaves shade the sellers gathered beside the canal.'),
], ['Wikidata: The Vegetable Market in Amsterdam', 'https://www.wikidata.org/wiki/Q27346819'])
A('Q27699461', 'Flemish Market and Washing Place', 'A busy village market stands beside a long field spread with white linen.\nJan Brueghel the Elder painted this kind of crowded scene with tiny, precise figures, often sharing the work with the landscape painter Joos de Momper. Washed cloth is laid out on the grass to bleach in the sun.', [
    sp(0.773, 0.618, 0.12, 'Bleaching field', 'Rows of pale sheets lie flat on the green meadow.'),
    sp(0.285, 0.784, 0.07, 'White horse', 'A pale horse stands among the carts and traders in the market square.'),
    sp(0.325, 0.333, 0.14, 'Bare tree', 'A tall leafless tree divides the village from the fields.'),
], ['Wikidata: Flemish Market and Washing Place', 'https://www.wikidata.org/wiki/Q27699461'])
A('Q9191516', 'Christ Blessing the Children', 'Mothers crowd around Christ, holding up their babies to be blessed.\nLucas Cranach the Elder and his workshop painted this subject many times from the 1530s. It was favoured by Lutherans, who used the words of Christ about little children to defend the baptism of infants. The figures fill the panel to its edges.', [
    sp(0.478, 0.192, 0.07, 'Christ', 'He cradles a baby tenderly so that its face touches his cheek.'),
    sp(0.051, 0.32, 0.078, 'The disciples', 'Frowning men at the left seem to think the children should be kept away.'),
    sp(0.74, 0.84, 0.08, 'Small child', 'A little girl in white holds a doll near the front.'),
], ['Wikidata: Christ Blessing the Children', 'https://www.wikidata.org/wiki/Q9191516'])

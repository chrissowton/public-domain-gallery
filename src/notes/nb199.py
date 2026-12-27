# Batch 199: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435576', 'Saint Alexander', 'A bishop saint in a jewelled mitre raises his hand in blessing inside a painted roundel.\nFra Angelico, a Dominican friar, became one of the great painters of early Renaissance Florence. The deep blue circle, gilded scrollwork and rich red cope give this small panel a devout, jewel-like glow. The bishop seems to look out thoughtfully from his window of gold.', [
    sp(0.492, 0.190, 0.06, 'Mitre', "A tall embroidered bishop's hat rests above the golden halo. It is richly decorated."),
    sp(0.301, 0.436, 0.05, 'Blessing hand', 'Two raised fingers make the traditional gesture of blessing. A ring is visible.'),
    sp(0.716, 0.308, 0.06, 'Crozier', 'The curled head of the pastoral staff shines at the right. Its gold gleams.'),
], ['Metropolitan Museum of Art: Saint Alexander', 'https://www.metmuseum.org/art/collection/search/435576'])
A('MET435668', 'Saint Nicholas Providing Dowries', 'A young man secretly drops gold through a window to help three poor sisters.\nBicci di Lorenzo ran one of the busiest painting workshops in Florence. This small panel from the base of an altarpiece tells the story of Saint Nicholas with bright colour and a house opened to view. Trees and a garden wall close the scene at the sides.', [
    sp(0.262, 0.274, 0.05, 'Secret gift', 'The youth with a halo reaches up to the small window. He drops a golden ball.'),
    sp(0.673, 0.780, 0.07, 'Grateful family', 'The father and his daughters react inside the lit room. Their gestures show surprise.'),
    sp(0.704, 0.405, 0.07, 'Red bed', 'A broad crimson coverlet fills the middle of the chamber. Curtains hang around it.'),
], ['Metropolitan Museum of Art: Saint Nicholas Providing Dowries', 'https://www.metmuseum.org/art/collection/search/435668'])
A('MET435855', 'The First Communion', 'A young girl in a flowing white veil emerges softly from deep shadow.\nEugène Carrière was known for hazy, nearly colourless pictures of family life. The thin, smoky paint turns a church celebration into a quiet vision, with only the face and clasped hands clearly suggested. The effect is tender, private and wonderfully still.', [
    sp(0.599, 0.191, 0.07, 'Face', 'Her features appear gently through the soft brown haze. The eyes are downcast.'),
    sp(0.539, 0.554, 0.06, 'Folded hands', 'Small hands rest together against the pale dress. They anchor the composition.'),
    sp(0.612, 0.693, 0.1, 'White veil', 'The long drapery spreads into a broad luminous shape. It glows faintly.'),
], ['Metropolitan Museum of Art: The First Communion', 'https://www.metmuseum.org/art/collection/search/435855'])
A('MET435856', 'Self-Portrait', "A man's face looms out of a warm brown mist, eyes narrowed.\nEugène Carrière developed a personal manner of soft, nearly single-colour painting that was much admired by Symbolist writers. His own likeness is built from light and shadow rather than sharp lines. The signature alone is written with a sharp, clear edge.", [
    sp(0.493, 0.373, 0.08, 'Searching eyes', 'The gaze is direct though the edges stay blurred. One brow lifts.'),
    sp(0.493, 0.565, 0.06, 'Moustache', 'A few darker strokes mark the mouth and moustache. Shadow deepens around them.'),
    sp(0.186, 0.918, 0.06, 'Painted name', "The painter's name is written in pale script below. It slants slightly upward."),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/435856'])
A('MET435902', 'Three Saints: Roch, Anthony Abbot, and Lucy', 'Three saints stand side by side, each with a sign of their story.\nCima da Conegliano worked chiefly in Venice and was admired for clear light and calm dignity. A pilgrim with a staff, an old hermit and a young woman form a balanced, quiet group. A green cloth of honour hangs behind the hermit at the centre.', [
    sp(0.176, 0.417, 0.06, 'Saint Roch', 'The pilgrim carries a long staff and wears a travelling cloak. His hat hangs behind.'),
    sp(0.596, 0.25, 0.07, 'Saint Anthony', 'The white-bearded hermit stands raised on a stone block. He holds a small bell.'),
    sp(0.849, 0.438, 0.06, 'Saint Lucy', "She holds her attributes and a martyr's palm. Her red cloak glows."),
], ['Metropolitan Museum of Art: Three Saints: Roch, Anthony Abbot, and Lucy', 'https://www.metmuseum.org/art/collection/search/435902'])
A('MET436041', 'Samson and Delilah', 'A sleeping hero rests in the lap of a woman who cuts his hair.\nLucas Cranach the Elder, court painter in Saxony, often painted stories of strong men overcome by women. Soldiers creep through the dark orchard, ready to seize Samson once his strength is gone. Ripe apples hang overhead, while a castle stands on the distant hill.', [
    sp(0.698, 0.501, 0.07, 'Delilah', 'Her calm face bends over the man as she works. Her red gown spreads wide.'),
    sp(0.635, 0.616, 0.06, 'Samson', 'The bearded hero sleeps, unaware of the danger. His legs stretch out.'),
    sp(0.381, 0.23, 0.07, 'Waiting soldiers', 'Armed men with ropes approach through the leaves. Their armour glints.'),
], ['Metropolitan Museum of Art: Samson and Delilah', 'https://www.metmuseum.org/art/collection/search/436041'])
A('MET436115', 'The Good Samaritan', 'Helpers carry a wounded man up the steps of an inn beneath tall sunlit walls.\nAlexandre-Gabriel Decamps travelled in the East and brought its light and buildings into biblical scenes. The familiar parable becomes a quiet moment within a shadowed courtyard. Onlookers watch from the balcony, and horses wait below in the shade.', [
    sp(0.524, 0.772, 0.06, 'Wounded man', 'Figures lift the injured traveller up the stair. His body hangs limp.'),
    sp(0.314, 0.772, 0.07, 'Waiting horse', 'The pale animal stands where it has just been unloaded. Its head is lowered.'),
    sp(0.419, 0.417, 0.08, 'Dark arch', 'A deep passage opens between the weathered walls. Beyond it lies shadow.'),
], ['Metropolitan Museum of Art: The Good Samaritan', 'https://www.metmuseum.org/art/collection/search/436115'])
A('MET436189', "Gendarmes d'Ordonnance", 'A column of mounted soldiers passes a village house while two men point the way.\nÉdouard Detaille was the foremost French painter of military life in his generation. Painted in 1894, the dusty road, green uniforms and church spire make a bright, everyday scene. A small white dog sits by the gate and clouds pile up above.', [
    sp(0.764, 0.543, 0.07, 'Mounted column', 'Riders in dark coats and tall hats advance down the road. Their plumes nod.'),
    sp(0.245, 0.689, 0.06, 'Villagers', 'A man at the gate raises an arm to direct them. Another watches closely.'),
    sp(0.314, 0.292, 0.05, 'Church spire', 'A slate steeple rises behind the red roof. It tops the village.'),
], ["Metropolitan Museum of Art: Gendarmes d'Ordonnance", 'https://www.metmuseum.org/art/collection/search/436189'])
A('MET436264', 'A Man Riding a Horse', 'A rider sits astride a rearing horse, drawn in quick golden-brown strokes.\nAnthony van Dyck used such oil sketches to plan grand equestrian portraits. The unfinished panel shows how movement, mane and posture were worked out before any colour was added. The warm ground of the panel serves as a middle tone.', [
    sp(0.577, 0.229, 0.06, 'Rider', "Loose lines suggest the man's head and upright body. He turns his head."),
    sp(0.277, 0.334, 0.07, "Horse's head", 'The arched neck and flowing mane convey energy. Its eye is wide.'),
    sp(0.505, 0.877, 0.08, 'Hind legs', 'The horse rears back on its bending legs. Its tail sweeps down.'),
], ['Metropolitan Museum of Art: A Man Riding a Horse', 'https://www.metmuseum.org/art/collection/search/436264'])
A('MET436284', 'A Donor Presented by a Saint', "A man in blue kneels in prayer as a hand rests behind him.\nDieric Bouts, active in Louvain, was a master of quiet devotion. This fragment from a larger work preserves the donor's careful likeness before a rich red curtain, with only part of the saint. The blue robe stands out strongly against the deep red cloth behind.", [
    sp(0.527, 0.346, 0.08, "Donor's face", "Every line of the man's features is observed closely. His hair is cropped short."),
    sp(0.209, 0.479, 0.05, "Saint's hand", 'Slender fingers touch him gently from behind. It presents him.'),
    sp(0.789, 0.212, 0.08, 'Red curtain', 'Deep folds of crimson cloth form the backdrop. It hangs in folds.'),
], ['Metropolitan Museum of Art: A Donor Presented by a Saint', 'https://www.metmuseum.org/art/collection/search/436284'])
A('MET436301', 'The Parable of the Mote and the Beam', "Two men argue among ruins, while a great wooden beam reaches toward one eye.\nDomenico Fetti painted many of the Gospel parables as small, lively scenes. Here the saying about noticing a speck in another's eye while ignoring a plank in one's own becomes visible. A tall urn and hanging leaves frame the broken brickwork around them.", [
    sp(0.285, 0.650, 0.06, 'Critic', "The bearded man points out his neighbour's small fault. He raises a finger."),
    sp(0.53, 0.501, 0.05, 'Great beam', 'A heavy timber crosses the gap between the two men. It points at the eye.'),
    sp(0.335, 0.198, 0.09, 'Cloudy sky', 'Broad strokes paint an open sky over the broken walls. Pale light spreads there.'),
], ['Metropolitan Museum of Art: The Parable of the Mote and the Beam', 'https://www.metmuseum.org/art/collection/search/436301'])
A('MET436302', 'The Good Samaritan', 'A traveller lifts a wounded man onto a donkey among wild trees.\nDomenico Fetti worked for the court of Mantua and painted parables with soft, free brushwork. The small figures are wrapped in a brooding landscape that makes the act of mercy feel urgent. Rocks and a winding path suggest a lonely and dangerous road.', [
    sp(0.479, 0.560, 0.07, 'Rescue', 'The Samaritan holds the injured man against him. Both lean together.'),
    sp(0.635, 0.695, 0.06, 'Donkey', 'The patient animal waits to carry its burden. Its head hangs low.'),
    sp(0.578, 0.25, 0.1, 'Windblown palms', 'Tall feathery branches fill the upper part of the canvas. They toss in the wind.'),
], ['Metropolitan Museum of Art: The Good Samaritan', 'https://www.metmuseum.org/art/collection/search/436302'])
A('MET436332', 'Saint Roch', 'A young pilgrim in red walks with a staff through a bright landscape.\nFrancesco Francia, a Bolognese goldsmith turned painter, is admired for smooth clarity. God the Father leans from a golden disc, while the saint lifts his hand in wonder. A river, hills and a small town stretch away behind the young traveller.', [
    sp(0.476, 0.328, 0.06, 'Upturned face', 'The saint looks up toward the heavenly vision. His lips are parted.'),
    sp(0.170, 0.144, 0.07, 'God the Father', 'A bearded figure appears in a circle of light. Rays surround him.'),
    sp(0.629, 0.696, 0.05, "Pilgrim's staff", 'A long wooden rod steadies the traveller. It rests against his shoulder.'),
], ['Metropolitan Museum of Art: Saint Roch', 'https://www.metmuseum.org/art/collection/search/436332'])
A('MET436486', 'The Burial of Saint Zenobius', "Clergy and citizens carry a bier covered in red cloth past a tree.\nDavide Ghirlandaio worked with his brother Domenico in Florence. The panel recalls a legend that a withered elm burst into leaf when the body of the city's bishop touched it. Each mourner is given an individual face, much like a portrait.", [
    sp(0.458, 0.442, 0.06, 'Red pall', 'A crimson cloth drapes the bier at the centre. Bearers support it.'),
    sp(0.458, 0.208, 0.05, 'Flowering elm', 'A slim trunk rises in front of the procession. Its bare branches fan out.'),
    sp(0.814, 0.519, 0.07, 'Mourners', 'Men in red and blue robes follow along. Some seem deep in talk.'),
], ['Metropolitan Museum of Art: The Burial of Saint Zenobius', 'https://www.metmuseum.org/art/collection/search/436486'])
A('MET436488', 'Tobias and the Angel', 'A boy kneels to open a fish while a winged companion watches.\nDavide Ghirlandaio painted this small panel around 1479. The angel Raphael guides the young Tobias through a spacious landscape of hills and water, part of a story of healing and safe return. A small white dog waits beside them on the sandy ground.', [
    sp(0.254, 0.388, 0.07, 'The angel', 'Raphael stands tall in yellow and pink robes. Red wings rise behind him.'),
    sp(0.712, 0.647, 0.06, 'Tobias', 'The youth bends over the great fish on the ground. His cloak lies nearby.'),
    sp(0.529, 0.284, 0.06, 'Distant hills', 'Peaks and a walled town stretch behind the pair. Pale water winds between them.'),
], ['Metropolitan Museum of Art: Tobias and the Angel', 'https://www.metmuseum.org/art/collection/search/436488'])
A('MET436513', 'The Presentation of Christ in the Temple', 'The infant Jesus is offered to an old priest under a many-sided temple.\nGiovanni di Paolo of Siena delighted in intricate buildings and pattern. Arches, tiled floor and crowds of small figures frame the solemn moment, with poor people shown at the right. Pink and blue buildings stretch away at both sides of the temple.', [
    sp(0.504, 0.515, 0.06, 'Simeon', 'The aged man in pink receives the child. He holds him gently.'),
    sp(0.395, 0.577, 0.06, 'Mary', 'Her blue cloak makes a focal point beside the altar. She stretches out her hands.'),
    sp(0.508, 0.172, 0.09, 'Temple roof', 'A polygonal dome rises above pointed and rounded arches. Gilded figures decorate it.'),
], ['Metropolitan Museum of Art: The Presentation of Christ in the Temple', 'https://www.metmuseum.org/art/collection/search/436513'])
A('MET436515', 'Saints Matthew and Francis', 'Two saints stand side by side against a shining gold ground.\nGiovanni di Paolo painted this panel as part of an altarpiece in fifteenth-century Siena. Matthew, in yellow and blue, reads a red book, while Francis shows the wounds of his hands. Carved arches divide the panel and set each figure in its own space.', [
    sp(0.271, 0.163, 0.07, 'Saint Matthew', 'An old bearded man bows over his book. His feet are bare.'),
    sp(0.713, 0.163, 0.06, 'Saint Francis', 'A tonsured friar in a brown habit looks out. A red book is held.'),
    sp(0.599, 0.435, 0.05, 'Red book', 'The bright binding stands out against the yellow cloak. He reads it intently.'),
], ['Metropolitan Museum of Art: Saints Matthew and Francis', 'https://www.metmuseum.org/art/collection/search/436515'])
A('MET436519', 'Before the Mirror', 'A young woman in a long fur-trimmed robe turns before a standing mirror.\nPierre-Paul-Léon Glaize painted polished scenes of modern Parisian life. Patterned curtains, a carpet and the tall mirror surround her as she pauses to study her appearance. Clothes spill from a chest behind her, adding to the sense of dressing.', [
    sp(0.425, 0.223, 0.05, 'Face', 'She tilts her head and considers the reflection. Curls frame her brow.'),
    sp(0.439, 0.651, 0.1, 'Trailing gown', 'Pale fabric edged with white fur sweeps the floor. Her hand rests on her hip.'),
    sp(0.902, 0.523, 0.06, 'Standing mirror', 'A tall frame on carved feet stands at the right. Only its side is shown.'),
], ['Metropolitan Museum of Art: Before the Mirror', 'https://www.metmuseum.org/art/collection/search/436519'])
A('MET436520', 'Marie Adélaïde de Savoie (1685–1712), Duchesse de Bourgogne', 'A young duchess with flowers in her powdered hair looks out from an oval.\nPierre Gobert was a favoured portraitist of the French royal family. Painted in 1710, the pale silk, pink drapery and soft rosy cheeks express courtly elegance. A gold inscription around the edge names her and gives the date.', [
    sp(0.489, 0.323, 0.07, 'Face', 'Calm dark eyes and a small mouth give a poised expression. Her cheeks are rouged.'),
    sp(0.451, 0.145, 0.06, 'Flowered hair', 'Blossoms are tucked into the high powdered curls. A long lock falls down.'),
    sp(0.283, 0.626, 0.07, 'Pink drape', 'Rosy silk wraps around her shoulder and arm. It is loosely tied.'),
], ['Metropolitan Museum of Art: Marie Adélaïde de Savoie (1685–1712), Duchesse de Bourgogne', 'https://www.metmuseum.org/art/collection/search/436520'])
A('MET436672', 'Christ among the Doctors', 'A young Jesus sits on a dais teaching a crowd of learned elders.\nAbraham Hondius, born in Rotterdam, later settled in London and is known chiefly for animal scenes. Columns and curtains frame the moment when Mary and Joseph find their missing son. Scholars crowd the steps with books, while a small dog rests on the floor.', [
    sp(0.702, 0.542, 0.05, 'Young Christ', 'A haloed boy in blue and red sits above the scholars. He speaks with calm gestures.'),
    sp(0.163, 0.608, 0.07, 'Mary and Joseph', 'The anxious parents hurry in at the left. They point toward him.'),
    sp(0.559, 0.621, 0.06, 'High priest', 'A tall figure in white turns toward the child. He wears a pointed hat.'),
], ['Metropolitan Museum of Art: Christ among the Doctors', 'https://www.metmuseum.org/art/collection/search/436672'])
A('MET436705', 'Head of Saint John the Evangelist', 'A young man with flowing hair looks down in quiet thought.\nJean-Auguste-Dominique Ingres, the great French draughtsman, made this study for a larger religious painting. Smooth modelling, a red cloak and a fine halo give the face a serene dignity. The dark green ground sets off the warm flesh and the red cloth.', [
    sp(0.538, 0.454, 0.07, 'Lowered eyes', 'Heavy lids and soft shadows suggest contemplation. The mouth is small.'),
    sp(0.577, 0.205, 0.07, 'Halo', 'A thin golden ring circles the parted hair. It is barely visible.'),
    sp(0.162, 0.787, 0.06, 'Hand', 'Fingers are lifted gently near the shoulder. The gesture is delicate.'),
], ['Metropolitan Museum of Art: Head of Saint John the Evangelist', 'https://www.metmuseum.org/art/collection/search/436705'])
A('MET436769', 'Portrait of a Young Man', 'A youth with thick auburn hair gazes upward against black.\nJacometto Veneziano was a Venetian painter of small, exquisitely finished portraits. The smooth skin, clear eyes and plain dark tunic give this likeness a jewel-like precision. A narrow line of white collar divides the face from the dress.', [
    sp(0.483, 0.323, 0.08, 'Clear eyes', 'The pale gaze is turned sharply to one side. The irises are blue.'),
    sp(0.497, 0.157, 0.08, 'Auburn hair', 'A thick rounded bob frames the face. Each strand is fine.'),
    sp(0.483, 0.699, 0.09, 'Dark tunic', 'The black garment merges with the background. Its pleats barely show.'),
], ['Metropolitan Museum of Art: Portrait of a Young Man', 'https://www.metmuseum.org/art/collection/search/436769'])
A('MET436834', 'Portrait of a Young Man', 'A young man with long reddish hair and a cap looks upward.\nHans von Kulmbach, a pupil of Albrecht Dürer in Nuremberg, painted this around 1508. The back of the panel shows a girl making a garland, perhaps hinting at love or betrothal. The soft modelling and dark ground give the youth a quiet, thoughtful presence.', [
    sp(0.474, 0.323, 0.08, 'Upward look', 'Wide eyes and parted lips give a dreamy expression. His brows are faint.'),
    sp(0.474, 0.177, 0.08, 'Cap', 'A soft cap covers the top of the hair. It is dull green.'),
    sp(0.487, 0.71, 0.09, 'Brown coat', 'Broad lapels and a striped scarf complete the dress. The cloth looks heavy.'),
], ['Metropolitan Museum of Art: Portrait of a Young Man', 'https://www.metmuseum.org/art/collection/search/436834'])
A('MET436913', 'Moses', 'Moses sits enthroned, holding the two tablets of the law.\nLorenzo Monaco, a monk and leading Florentine painter, filled such panels with flowing drapery and glowing colour. The pink mantle and blue tunic stand out against the gold arch. He sits on a stone bench set on a band of green and pink.', [
    sp(0.499, 0.273, 0.07, "Prophet's face", 'A long beard and halo mark the lawgiver. Two small rays show.'),
    sp(0.276, 0.480, 0.06, 'Tablets', 'The stone slabs bear lines of writing. He rests them on his knees.'),
    sp(0.425, 0.632, 0.09, 'Pink mantle', 'Sweeping folds cover his knees and feet. It covers the bench.'),
], ['Metropolitan Museum of Art: Moses', 'https://www.metmuseum.org/art/collection/search/436913'])
A('MET436914', 'Noah', 'Noah sits on a bench, holding a model of the ark.\nLorenzo Monaco painted this as one of a set of Old Testament figures around 1408. Blue and coral drapery curves gracefully beneath a pointed golden arch. The unpainted wood around the arch shows where a frame once covered it.', [
    sp(0.486, 0.241, 0.07, 'Old man', 'A bearded face looks out from a blue hood. He raises one finger.'),
    sp(0.748, 0.448, 0.07, 'The ark', 'A small wooden house stands for the great boat. It has a pitched roof.'),
    sp(0.477, 0.611, 0.1, 'Blue robe', 'Long rhythmic folds pool around his feet. Its coral lining shows.'),
], ['Metropolitan Museum of Art: Noah', 'https://www.metmuseum.org/art/collection/search/436914'])
A('MET437000', 'Portrait of a Woman', 'A woman is shown in strict profile with fair hair bound high in pearls.\nThis unnamed Florentine master worked in the middle of the fifteenth century. The dark ground sharpens the clean outline of forehead, nose and long neck, and the jewels display family wealth. A red bodice with a green sleeve adds warmth below the pale face.', [
    sp(0.304, 0.417, 0.07, 'Profile', 'A smooth pale face is drawn with a single pure contour. The brow is very high.'),
    sp(0.622, 0.292, 0.07, 'Jewelled hair', 'Strings of pearls wind through the elaborate headdress. A jewel crowns it.'),
    sp(0.535, 0.647, 0.05, 'Necklace', 'A small chain of beads circles the slender neck. Pearls are threaded on it.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437000'])
A('MET437061', 'Salvator Mundi', 'Christ raises his hand in blessing and holds a crystal orb topped by a cross.\nHans Memling, born in Germany, became the leading painter of Bruges. The round panel sets the calm figure against a tranquil landscape, seen as if through a window. The gilded frame follows the circle and adds to the sense of a window.', [
    sp(0.477, 0.269, 0.07, 'Face', 'Steady dark eyes address the viewer directly. A short beard frames the chin.'),
    sp(0.443, 0.653, 0.06, 'Blessing hand', 'Two fingers are raised in the traditional gesture. The wrist wears red.'),
    sp(0.607, 0.774, 0.07, 'Orb', 'The glass sphere stands for the world he rules. A landscape reflects faintly.'),
], ['Metropolitan Museum of Art: Salvator Mundi', 'https://www.metmuseum.org/art/collection/search/437061'])
A('MET437065', 'Saint Paul', "A bearded apostle holds an upright sword and his letters against gold.\nLippo Memmi of Siena was a close collaborator of Simone Martini. The long sword recalls Paul's martyrdom, and the pages his epistles to the early churches. A purple cloak wraps over a teal tunic in heavy, simple folds.", [
    sp(0.514, 0.355, 0.06, 'Stern face', 'A dark beard and fixed gaze convey authority. The head is nearly bald.'),
    sp(0.247, 0.626, 0.05, 'Sword', 'The tall blade stands upright in his hand. Its hilt rests low.'),
    sp(0.748, 0.668, 0.05, 'Letters', 'A sheaf of pages is held close to his side. Writing covers the top one.'),
], ['Metropolitan Museum of Art: Saint Paul', 'https://www.metmuseum.org/art/collection/search/437065'])
A('MET437145', 'Saint Justina of Padua', 'A richly dressed young saint holds a palm, with a thin halo above her head.\nBartolomeo Montagna was the leading painter of Vicenza. Gilded embroidery, jewels and braided hair make the martyr look like a fashionable woman of the 1490s. A necklace and a jewelled band at the waist complete her rich costume.', [
    sp(0.420, 0.372, 0.07, 'Face', 'A cool, lowered glance meets the viewer sidelong. Loose curls hang beside it.'),
    sp(0.173, 0.650, 0.06, 'Palm', 'The long leaf signals her death for the faith. She holds it delicately.'),
    sp(0.447, 0.842, 0.08, 'Embroidered gown', 'Gold brocade and green velvet glow in the dark. White sleeves puff out.'),
], ['Metropolitan Museum of Art: Saint Justina of Padua', 'https://www.metmuseum.org/art/collection/search/437145'])
A('MET437234', 'Dog Guarding Dead Game', 'A pale hound bristles beside a hanging fox and a scatter of birds.\nJean-Baptiste Oudry, painter of hunting scenes to Louis XV, rendered fur and feathers with great skill. Painted in 1753, this arrangement sets the trophies against stone and greenery. Berries and broad leaves grow at the foot of the old masonry.', [
    sp(0.732, 0.681, 0.08, 'Guard dog', 'The hound crouches with its mouth open in warning. Its tail is raised.'),
    sp(0.285, 0.655, 0.07, 'Fox', 'A red-brown body hangs head down by a cord. The muzzle touches the ground.'),
    sp(0.468, 0.353, 0.07, 'Hanging birds', 'Jay and woodcock dangle against the stone blocks. Their wings hang open.'),
], ['Metropolitan Museum of Art: Dog Guarding Dead Game', 'https://www.metmuseum.org/art/collection/search/437234'])
A('MET437352', 'A Party of Merrymakers', 'Fashionable young people drink and flirt beside a doorway.\nPieter Quast, active in Amsterdam and The Hague, painted lively companies of dandies and revellers. Satin, lace collars and a hat flung to the floor suggest a party well under way. At the left a figure slips out through the open door.', [
    sp(0.62, 0.511, 0.07, 'Yellow satin', 'A reclining woman in a golden gown draws every eye. She leans back laughing.'),
    sp(0.295, 0.632, 0.07, 'Young dandy', 'A man in pale breeches and boots stands boldly. His sword hangs low.'),
    sp(0.631, 0.861, 0.05, 'Dropped hat', 'A broad-brimmed hat lies forgotten on the floor. It has a pale crown.'),
], ['Metropolitan Museum of Art: A Party of Merrymakers', 'https://www.metmuseum.org/art/collection/search/437352'])
A('MET437415', 'The Sibyl', 'A woman in a jewelled turban emerges from shadow, looking down.\nWillem Drost studied with Rembrandt before moving to Venice, where he died young. The deep brown tones and glints of gold give this prophetess an air of mystery. The painting rewards slow looking as forms gradually appear from the darkness.', [
    sp(0.501, 0.302, 0.08, 'Turban', 'A wound headdress edged with beads catches the light. Beads glint along it.'),
    sp(0.514, 0.417, 0.06, 'Downcast face', 'Her features are half veiled in warm shadow. She seems absorbed.'),
    sp(0.794, 0.554, 0.07, 'Hand', 'Her fingers are dimly visible over the edge. It rests on something dark.'),
], ['Metropolitan Museum of Art: The Sibyl', 'https://www.metmuseum.org/art/collection/search/437415'])
A('MET437467', "Pallas Athena and the Herdsman's Dogs", 'A white-robed goddess stands calmly while dogs crouch and snarl around her.\nBriton Riviere was a British painter famous for animals. Painted in 1876, the scene illustrates an episode from Homer in a wide, sunlit land of sand and sea. The quiet figure and restless animals make a striking contrast.', [
    sp(0.356, 0.243, 0.06, 'Goddess', 'A tall figure wrapped in white stands alone on the rise. Her arms are folded.'),
    sp(0.468, 0.744, 0.08, 'Wary dog', 'A tawny hound slinks forward with head lowered. Its ears are pricked.'),
    sp(0.844, 0.647, 0.07, 'Pale dog', 'A light-coloured animal drops back at the right. It looks back up.'),
], ["Metropolitan Museum of Art: Pallas Athena and the Herdsman's Dogs", 'https://www.metmuseum.org/art/collection/search/437467'])
A('MET437649', 'Christ Blessing', 'Christ holds a closed book and raises his hand against a tooled gold ground.\nSegna di Buonaventura was a follower of Duccio in Siena. This pointed panel probably topped an altarpiece, its solemn face and fine drapery lines meant to be seen from below. A red mantle falls over one shoulder of his dark blue tunic.', [
    sp(0.525, 0.357, 0.06, 'Solemn face', 'Long eyes and a short beard give a grave presence. A tooled halo surrounds it.'),
    sp(0.340, 0.728, 0.06, 'Blessing', 'His right hand is lifted before his chest. Two fingers are raised.'),
    sp(0.653, 0.792, 0.05, 'Book', 'A closed volume with clasps rests in his other hand. Its edges are gilded.'),
], ['Metropolitan Museum of Art: Christ Blessing', 'https://www.metmuseum.org/art/collection/search/437649'])
A('MET437677', 'Saint Bartholomew', 'The apostle holds a knife and a book, with his name inscribed in gold.\nSimone Martini of Siena brought a graceful line to panel painting. This is one of a series of saints for an altarpiece, set within a rounded frame. The black rounded moulding frames the figure like an arched window.', [
    sp(0.486, 0.266, 0.08, 'Face', 'Curled hair and a forked beard surround calm features. His gaze is level.'),
    sp(0.389, 0.498, 0.05, 'Knife', 'The blade is the instrument of his martyrdom. He holds it point upward.'),
    sp(0.626, 0.667, 0.06, 'Book', 'A blue volume is held in both hands. Red straps close it.'),
], ['Metropolitan Museum of Art: Saint Bartholomew', 'https://www.metmuseum.org/art/collection/search/437677'])
A('MET437678', 'Saint Matthias', 'The apostle turns in three-quarter view, holding a green book on gold.\nSimone Martini painted this around 1320 as part of a set of apostles. The pink cloak and tooled halo show the elegance for which Sienese art was admired. The warm gold ground makes the colours of his clothing glow.', [
    sp(0.503, 0.271, 0.08, 'Turned glance', 'His eyes look sideways toward an unseen companion. His beard is brown.'),
    sp(0.601, 0.699, 0.07, 'Green book', 'The closed volume sits firmly in his hand. Metal clasps fasten it.'),
    sp(0.28, 0.397, 0.07, 'Inscription', 'Gilded letters on the gold ground name the saint. They flank his head.'),
], ['Metropolitan Museum of Art: Saint Matthias', 'https://www.metmuseum.org/art/collection/search/437678'])
A('MET437679', 'Saint Thomas', "A youthful apostle raises one hand and holds a red cloth-bound book.\nSimone Martini's apostle panels are notable for their refined faces and punched gold haloes. The blue mantle and inscribed name make Thomas easy to recognise. His fair hair and pale skin are modelled with delicate green shadows.", [
    sp(0.515, 0.24, 0.08, 'Young face', 'A smooth, beardless face has a reserved expression. Fair hair frames it.'),
    sp(0.265, 0.678, 0.05, 'Raised finger', 'A gesture of speech recalls his doubting question. The hand is at the left.'),
    sp(0.64, 0.73, 0.07, 'Red bundle', 'Bright binding adds a strong note of colour. It rests in his palm.'),
], ['Metropolitan Museum of Art: Saint Thomas', 'https://www.metmuseum.org/art/collection/search/437679'])
A('MET437793', 'Allegorical Figure Representing Arithmetic', 'A woman painted as a marble statue stands between tall columns.\nGiovanni Battista Tiepolo designed this grisaille illusion for a palace room in 1760. Fictive stone, a marble pedestal and a panel above make a flat wall seem to open into a niche. Ivy and a painted relief complete the illusion of a garden niche.', [
    sp(0.464, 0.334, 0.07, 'Statue', 'The draped figure seems carved in pale stone. She holds a tablet.'),
    sp(0.479, 0.814, 0.07, 'Marble pedestal', 'A veined block with a label supports her. Its veins are boldly painted.'),
    sp(0.202, 0.417, 0.06, 'Column', 'Fluted shafts frame the niche on either side. It rises past the frame.'),
], ['Metropolitan Museum of Art: Allegorical Figure Representing Arithmetic', 'https://www.metmuseum.org/art/collection/search/437793'])
A('MET437799', 'Allegorical Figure Representing Grammar', 'A veiled woman in flowing robes poses as a statue between columns.\nGiovanni Battista Tiepolo painted these illusionistic figures of the liberal arts late in life. The grey tones imitate sculpture, contrasting with the rich coloured marble below. Ionic capitals crown the columns at either side of the recess.', [
    sp(0.479, 0.323, 0.06, 'Face', 'She turns her head in a gentle, thoughtful pose. A veil covers her hair.'),
    sp(0.479, 0.543, 0.08, 'Drapery', 'Deep folds of painted cloth fall like carved marble. One hand gathers it.'),
    sp(0.479, 0.835, 0.07, 'Coloured base', 'A red and brown marble block lifts her above the floor. A moulding caps it.'),
], ['Metropolitan Museum of Art: Allegorical Figure Representing Grammar', 'https://www.metmuseum.org/art/collection/search/437799'])
A('MET437839', 'Émilie', 'A woman in a small hat and yellow jacket stands in profile before a pale landscape.\nHenri de Toulouse-Lautrec sketched Parisians with swift, economical strokes. Much of the surface is left open, and a rider on horseback passes lightly in the distance. The bare cream ground becomes sunlight and open air around the figure.', [
    sp(0.473, 0.282, 0.08, 'Feathered hat', 'A dark little hat tops the bright red hair. Feathers stick upward.'),
    sp(0.46, 0.522, 0.07, 'Yellow jacket', 'The figure is built from loose, quick strokes. It glows against the ground.'),
    sp(0.788, 0.376, 0.07, 'Rider', 'A man on a horse trots across the background. He is barely sketched.'),
], ['Metropolitan Museum of Art: Émilie', 'https://www.metmuseum.org/art/collection/search/437839'])
A('MET437909', 'Saint Peter Martyr Healing the Leg of a Young Man', "A friar kneels in a timber yard to bless a youth's injured leg.\nAntonio Vivarini of Murano painted this panel around 1450 as part of a series on the Dominican saint. Stacked planks and careful faces give the miracle a plain, workaday setting. A woman, a child and a nun in black gather close by.", [
    sp(0.329, 0.72, 0.06, 'Saint Peter', 'The haloed friar in black and white leans over. He makes the sign of blessing.'),
    sp(0.148, 0.772, 0.06, 'Young man', 'A youth in red holds out his wounded leg. He sits on a bench.'),
    sp(0.592, 0.668, 0.06, 'Onlookers', 'A woman in pink and others watch in wonder. Her tall white headdress stands out.'),
], ['Metropolitan Museum of Art: Saint Peter Martyr Healing the Leg of a Young Man', 'https://www.metmuseum.org/art/collection/search/437909'])
A('MET438020', 'Saint Julian', "A fair-haired saint in red holds a sword against a tooled gold ground.\nTaddeo Gaddi was Giotto's long-time assistant and a leading painter in Florence. The solid form and direct glance show what he learned from his master. His bright red tunic is edged with a fine white and gold band.", [
    sp(0.581, 0.292, 0.08, 'Face', 'Long hair and a short beard frame a sidelong look. His eyes turn aside.'),
    sp(0.634, 0.845, 0.06, 'Gloved hand', 'He grips the hilt of the sheathed sword. The blade is wrapped in its belt.'),
    sp(0.541, 0.146, 0.08, 'Halo', 'Punched patterns encircle his head with light. It shines around him.'),
], ['Metropolitan Museum of Art: Saint Julian', 'https://www.metmuseum.org/art/collection/search/438020'])
A('MET438032', 'Study for "Portrait of an Indian"', 'A young man in turban and long robes stands against a pale blue sky.\nAnne-Louis Girodet, a pupil of Jacques-Louis David, painted this lively study around 1807. Bright orange, red and green fabrics and a curved sword are set off by the light background. Distant palms and blue hills suggest a faraway setting behind him.', [
    sp(0.464, 0.182, 0.07, 'Turban', 'A wound red-orange headcloth tops his face. He has a dark moustache.'),
    sp(0.556, 0.606, 0.06, 'Sword hilt', 'His hand rests on the grip of a weapon. The blade curves downward.'),
    sp(0.226, 0.628, 0.07, 'Green coat', 'Long flowing cloth edged in red falls to the side. It reaches his ankles.'),
], ['Metropolitan Museum of Art: Study for "Portrait of an Indian"', 'https://www.metmuseum.org/art/collection/search/438032'])
A('MET438824', 'Saint John the Baptist Preaching', 'A lean saint sits on a rock and raises his hand as he speaks.\nMattia Preti, known as the Knight of Calabria, painted with bold contrasts of light. A lamb, a reed cross and a banner identify John as the herald of Christ. The sunset sky glows orange behind the dark trunk and the banner.', [
    sp(0.625, 0.261, 0.07, "Preacher's face", 'Shadowed eyes and a dark beard give him intensity. His mouth is open.'),
    sp(0.203, 0.083, 0.05, 'Raised hand', 'His uplifted arm points toward heaven. The gesture is emphatic.'),
    sp(0.799, 0.814, 0.06, 'Lamb', 'The woolly animal rests beside him. It gazes out calmly.'),
], ['Metropolitan Museum of Art: Saint John the Baptist Preaching', 'https://www.metmuseum.org/art/collection/search/438824'])
A('MET440900', 'Saint Dominic in Penitence', 'A bare-shouldered saint kneels before a crucifix, praying in a dim chapel.\nFilippo Tarchiani painted in Florence at the beginning of the seventeenth century. Roses, an hourglass and a white robe fallen about the waist emphasise devotion and passing time. A discarded cloth lies on the step beside the kneeling figure.', [
    sp(0.476, 0.219, 0.07, 'Devout face', 'He raises his eyes toward the crucifix. His mouth is slightly open.'),
    sp(0.088, 0.282, 0.06, 'Roses', 'Blooms in a vase stand on the draped table. Red and white petals show.'),
    sp(0.907, 0.313, 0.05, 'Hourglass', 'The glass marks the passage of time. Sand runs inside it.'),
], ['Metropolitan Museum of Art: Saint Dominic in Penitence', 'https://www.metmuseum.org/art/collection/search/440900'])
A('MET441230', 'A Female Martyr Saint', 'A young woman in a striped turban lowers her eyes, holding a palm frond.\nCarlo Francesco Nuvolone of Milan was admired for soft, hazy light. The gentle face and rose drapery turn a symbol of martyrdom into a tender study. The brown background keeps all attention on the face and hand.', [
    sp(0.451, 0.323, 0.08, 'Lowered face', 'Her heavy lids suggest calm resignation. Her lips are full.'),
    sp(0.476, 0.157, 0.08, 'Turban', 'A striped cloth is wrapped over auburn hair. A loose end falls behind.'),
    sp(0.85, 0.814, 0.07, 'Palm and hand', 'Her fingers hold the leaf of martyrdom. The fingers are long.'),
], ['Metropolitan Museum of Art: A Female Martyr Saint', 'https://www.metmuseum.org/art/collection/search/441230'])
A('MET441371', 'Study of a Man, Bust-Length, in Moorish Costume', 'A bearded man in a red turban looks sharply to the side.\nWilliam James Müller of Bristol travelled to Egypt and Turkey and painted with great freshness. Quick strokes of colour record the earring, embroidered tunic and pale sky. The blue and white sky is brushed in freely around the head.', [
    sp(0.499, 0.198, 0.08, 'Red turban', 'A bright wound cloth crowns the head. Folds wind around it.'),
    sp(0.55, 0.376, 0.07, 'Alert eyes', 'The sideways glance gives the study its energy. The whites flash brightly.'),
    sp(0.32, 0.501, 0.06, 'Earring', 'A gold hoop hangs beside the long dark hair. It catches the light.'),
], ['Metropolitan Museum of Art: Study of a Man, Bust-Length, in Moorish Costume', 'https://www.metmuseum.org/art/collection/search/441371'])
A('MET692597', 'Saint Francis of Assisi', 'A friar in grey holds a crucifix and a red book on a narrow panel.\nAntoniazzo Romano was the leading painter in Rome in the later fifteenth century. An inscription and coat of arms at the foot record the family connected with the work. The dark blue field and narrow frame emphasise his upright, still pose.', [
    sp(0.472, 0.134, 0.06, 'Face', 'A bearded head is encircled by a golden halo. He tilts his head.'),
    sp(0.206, 0.232, 0.05, 'Crucifix', 'He holds a small cross with the figure of Christ. It is painted finely.'),
    sp(0.585, 0.855, 0.05, 'Bare feet', 'His feet stand on a rose-coloured floor. They show the wounds.'),
], ['Metropolitan Museum of Art: Saint Francis of Assisi', 'https://www.metmuseum.org/art/collection/search/692597'])
A('MET695496', 'Bust of a Man (Saint Matthias?)', 'A broad-shouldered man bows his head over folded cloth in warm light.\nGiovanni Battista Piazzetta of Venice was famous for dramatic light and shade. Bold strokes model the face, hands and bare shoulder, turning a study of a model into a saint. The dark background makes the warm flesh and white cloth stand forward.', [
    sp(0.717, 0.428, 0.08, 'Bent head', 'He looks down, his features half in shadow. His hair is cropped.'),
    sp(0.239, 0.49, 0.08, 'Lit shoulder', 'Strong light falls on the bare skin. Muscles are firmly modelled.'),
    sp(0.579, 0.772, 0.07, 'Hands', 'Thick fingers gather the white cloth. The knuckles are prominent.'),
], ['Metropolitan Museum of Art: Bust of a Man (Saint Matthias?)', 'https://www.metmuseum.org/art/collection/search/695496'])

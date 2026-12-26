# Batch 197: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET436025', 'View of Ornans', 'A river winds past a small town with a slender church tower, under high limestone cliffs.\nGustave Courbet was born in Ornans, in eastern France, and returned to paint its valley throughout his life. Deep greens, a stone bridge and a broad cloudy sky present a familiar place with solid, unsentimental affection.', [
    sp(0.647, 0.431, 0.04, 'Church tower', 'A thin tower rises above the roofs beside the quiet river.'),
    sp(0.478, 0.286, 0.09, 'Limestone cliffs', 'Pale bare rock forms a long wall above the wooded slopes.'),
    sp(0.488, 0.763, 0.06, 'Stone bridge', 'A low arch spans the shallow stream in the foreground of the town.'),
], ['Metropolitan Museum of Art: View of Ornans', 'https://www.metmuseum.org/art/collection/search/436025'])
A('MET436024', "Woman in a Riding Habit (L'Amazone)", 'A woman in a black riding habit and tall hat stands against a deep blue evening sky.\nGustave Courbet painted this portrait in the later 1850s. White gloves, a white collar and rosy cheeks stand out sharply from the dark silhouette, while her lowered eyes give her a thoughtful, private air.', [
    sp(0.484, 0.282, 0.08, 'Lowered gaze', 'Her tilted face and dark eyes suggest that she is lost in thought.'),
    sp(0.416, 0.878, 0.06, 'White glove', 'The bright glove holds a slim riding crop against the dark skirt.'),
    sp(0.538, 0.197, 0.07, 'Riding hat', 'A tall black hat with a ribbon frames the top of the figure.'),
], ["Metropolitan Museum of Art: Woman in a Riding Habit (L'Amazone)", 'https://www.metmuseum.org/art/collection/search/436024'])
A('MET436014', 'Hunting Dogs with Dead Hare', 'Two spotted hounds stoop toward a hare lying on the forest floor.\nGustave Courbet was himself a keen hunter and painted many scenes drawn from the chase. Warm browns and russet leaves surround the animals, whose bright white patches and alert bodies bring the dim woodland clearing to life. The light is warm and low.', [
    sp(0.261, 0.692, 0.08, 'Fallen hare', 'The pale body lies stretched out on the dark earth at the left.'),
    sp(0.579, 0.595, 0.08, 'First hound', 'A brown and white dog lowers its nose with a wary look.'),
    sp(0.815, 0.611, 0.07, 'Second hound', 'Its raised tail and spotted coat lead the eye back to the hare.'),
], ['Metropolitan Museum of Art: Hunting Dogs with Dead Hare', 'https://www.metmuseum.org/art/collection/search/436014'])
A('MET436046', 'Johann I (1468–1532), the Constant, Elector of Saxony', "A broad, bearded man in a black cap looks out from a bright blue ground.\nLucas Cranach the Elder served the Saxon court for decades and painted its rulers many times. This likeness was made about the time of the elector's death, with printed verses below that praise his life and faith.", [
    sp(0.548, 0.271, 0.08, 'Stern face', 'Heavy brows, a full beard and steady eyes give a sober likeness.'),
    sp(0.577, 0.146, 0.08, 'Black cap', 'The wide soft hat stands out crisply against the blue background.'),
    sp(0.404, 0.814, 0.1, 'Verses', 'Columns of German text fill the lower panel beneath the portrait.'),
], ['Metropolitan Museum of Art: Johann I (1468–1532), the Constant, Elector of Saxony', 'https://www.metmuseum.org/art/collection/search/436046'])
A('MET436054', 'Saint Dominic', 'A tonsured friar in black and white holds a lily and a book against a gold ground.\nCarlo Crivelli, born in Venice, spent most of his career in the Marches. This panel of 1472 once formed part of an altarpiece. The sharp outlines and thin, expressive hands are typical of his precise style.', [
    sp(0.472, 0.131, 0.06, 'Tonsured head', 'A ring of hair and a keen profile mark the founder of the friars.'),
    sp(0.212, 0.218, 0.05, 'Lily', 'The white flower is a sign of the purity of the saint.'),
    sp(0.439, 0.435, 0.05, 'Red book', 'He clasps a volume bound in red against his white habit.'),
], ['Metropolitan Museum of Art: Saint Dominic', 'https://www.metmuseum.org/art/collection/search/436054'])
A('MET436061', 'Landscape with the Flight into Egypt', 'The holy family travels along a path as a pale pink sky glows over distant water.\nAelbert Cuyp of Dordrecht was famous for bathing his landscapes in warm, hazy light. The small travellers with their donkey are almost lost among tall trees, cattle and the wide, calm river valley. The evening is calm.', [
    sp(0.159, 0.776, 0.06, 'Travellers', 'A woman rides a donkey while a man walks beside her.'),
    sp(0.610, 0.332, 0.11, 'Tall trees', 'Dark leafy crowns rise against the soft evening sky. They tower over everyone.'),
    sp(0.775, 0.750, 0.05, 'Cattle', 'A few cows stand by a fence near the water.'),
], ['Metropolitan Museum of Art: Landscape with the Flight into Egypt', 'https://www.metmuseum.org/art/collection/search/436061'])
A('MET436217', 'Boy with a Black Spaniel', 'A rosy child in a pink coat holds a small black dog and looks out with a smile.\nFrançois-Hubert Drouais was a favourite portraitist of the French court, especially of its children. Powdery curls, a lace collar and a green sash are painted with soft, polished charm inside an oval.', [
    sp(0.486, 0.259, 0.07, "Child's face", 'Rosy cheeks and bright eyes give a lively, confident expression.'),
    sp(0.697, 0.486, 0.06, 'Spaniel', 'The little black dog is cradled close against the coat.'),
    sp(0.447, 0.443, 0.06, 'Lace collar', 'Delicate white lace spreads over the soft pink cloth. It is frilled.'),
], ['Metropolitan Museum of Art: Boy with a Black Spaniel', 'https://www.metmuseum.org/art/collection/search/436217'])
A('MET436223', 'Landing the Shore End of the Atlantic Cable', 'Lines of men haul a heavy cable through the shallows toward a rocky shore.\nRobert Charles Dudley accompanied the expeditions that laid the telegraph cable across the Atlantic and recorded their progress. Onlookers in Victorian dress watch beneath a broad, stormy sky as a ship waits offshore. The work is slow and heavy.', [
    sp(0.478, 0.760, 0.08, 'Hauling crew', 'A long chain of workers drags the cable ashore from the sea.'),
    sp(0.896, 0.686, 0.04, 'Waiting ship', 'A masted vessel rides at anchor near the horizon. Its sails are furled.'),
    sp(0.223, 0.866, 0.07, 'Spectators', 'Men and women in dark coats and crinolines gather on the rocks.'),
], ['Metropolitan Museum of Art: Landing the Shore End of the Atlantic Cable', 'https://www.metmuseum.org/art/collection/search/436223'])
A('MET747607', 'Woman Playing a Guitar', 'A woman in golden sleeves and a red skirt strums a guitar in strong light.\nSimon Vouet painted this around 1618, during his years in Rome, when he absorbed the dramatic contrasts of Caravaggio. Her parted lips and direct look suggest that she is singing to someone just before her.', [
    sp(0.43, 0.261, 0.07, 'Singing face', 'Loose curls frame eyes that turn toward the listener. Her cheeks glow.'),
    sp(0.563, 0.616, 0.07, 'Guitar', 'Her fingers pluck the strings above the carved rose of the instrument.'),
    sp(0.77, 0.835, 0.08, 'Red skirt', 'Rich crimson cloth glows at the bottom of the dark canvas.'),
], ['Metropolitan Museum of Art: Woman Playing a Guitar', 'https://www.metmuseum.org/art/collection/search/747607'])
A('MET928532', "Interior of the Sint-Pieterskerk, 's-Hertogenbosch", 'Cool light fills a tall church with white arches, a carved screen and an organ.\nPieter Saenredam was the great master of Dutch church interiors, working from careful measured drawings made on the spot. Painted in 1632, the calm geometry and pale colours make the building feel still and spacious.', [
    sp(0.520, 0.408, 0.05, 'Organ', 'Gilded pipes and a wooden case rise above the screen.'),
    sp(0.615, 0.641, 0.1, 'Choir screen', 'A white stone screen with slender columns divides the space.'),
    sp(0.764, 0.188, 0.08, 'Wooden vault', 'A warm curved ceiling arches high over the choir. Ribs divide it.'),
], ["Metropolitan Museum of Art: Interior of the Sint-Pieterskerk, 's-Hertogenbosch", 'https://www.metmuseum.org/art/collection/search/928532'])
A('MET641257', 'Head of Christ', 'Christ looks out directly, his long hair falling to his shoulders beneath a golden halo.\nFernando Yáñez de la Almedina brought the soft modelling of Italian Renaissance art back to Spain. The original frame carries Latin words in praise of the Virgin, linking the picture to devotion to mother and son.', [
    sp(0.480, 0.402, 0.06, 'Direct gaze', 'Sorrowful, steady eyes draw the viewer into quiet contemplation. They are heavy lidded.'),
    sp(0.508, 0.213, 0.08, 'Halo', 'A fine gilded pattern hovers over the parted hair. It circles the crown.'),
    sp(0.508, 0.922, 0.07, 'Inscribed frame', 'Gold lettering surrounds the panel on every side. It frames the face.'),
], ['Metropolitan Museum of Art: Head of Christ', 'https://www.metmuseum.org/art/collection/search/641257'])
A('MET436847', "André François Alloys de Theys d'Herculais (1692–1779)", 'An officer in a breastplate and crimson velvet coat poses with easy confidence.\nNicolas de Largillierre was one of the leading portraitists of France, admired for colour and rich textures. Painted in 1727, the armour, leopard skin and glowing sky present the sitter with theatrical splendour. A distant battle smoulders behind.', [
    sp(0.473, 0.24, 0.06, 'Powdered wig', 'White curls frame a pink, self-assured face. They fall behind.'),
    sp(0.514, 0.563, 0.07, 'Breastplate', 'Polished steel catches bright reflections over the velvet coat. Gold edges it.'),
    sp(0.257, 0.73, 0.05, 'Resting hand', 'His fingers lie on a helmet beside the spotted fur.'),
], ["Metropolitan Museum of Art: André François Alloys de Theys d'Herculais (1692–1779)", 'https://www.metmuseum.org/art/collection/search/436847'])
A('MET436877', 'Prince Regent Luitpold of Bavaria (1821–1912)', 'An elderly man with a long white beard turns his head in profile.\nFranz von Lenbach was the most sought-after portraitist in Germany of his day. Painted in 1902, this likeness of the Bavarian regent sets a brightly lit head against broad, dark and freely brushed shadows. The effect is very direct.', [
    sp(0.401, 0.286, 0.08, 'Lit profile', 'Strong light picks out the brow, nose and sharp eye.'),
    sp(0.420, 0.436, 0.08, 'White beard', 'Loose strokes render the long beard flowing over his coat.'),
    sp(0.673, 0.696, 0.09, 'Dark coat', 'The clothing melts almost entirely into the background. Only the collar stands out.'),
], ['Metropolitan Museum of Art: Prince Regent Luitpold of Bavaria (1821–1912)', 'https://www.metmuseum.org/art/collection/search/436877'])
A('MET436884', 'The Chess Players', 'A young man and woman play chess while elegant companions gather around.\nLiberale da Verona was celebrated for his work as a painter of manuscripts. This panel probably once decorated a chest, and its golden curls, striped hose and marble columns show courtly life as a graceful game. Every face is turned or tilted.', [
    sp(0.549, 0.543, 0.06, 'Chessboard', 'Small pieces stand ready on the squared board between the players.'),
    sp(0.305, 0.459, 0.07, 'Male player', 'A youth in pale brocade leans in to make a move.'),
    sp(0.61, 0.386, 0.06, 'Female player', 'Her opponent sits calmly with a white scarf across her shoulder.'),
], ['Metropolitan Museum of Art: The Chess Players', 'https://www.metmuseum.org/art/collection/search/436884'])
A('MET436908', 'Saint Catherine of Alexandria', "A crowned saint in pink and blue holds a martyr's palm against shining gold.\nPietro Lorenzetti was one of the leading painters of Siena in the earlier fourteenth century. This panel probably belonged to an altarpiece, and its patterned dress and calm face combine solid form with rich decoration. The gold leaf catches light.", [
    sp(0.504, 0.157, 0.07, 'Crown', "A golden crown marks her as a king's daughter. Gems are set in it."),
    sp(0.084, 0.689, 0.06, 'Palm branch', 'The long green frond is the traditional sign of martyrdom.'),
    sp(0.504, 0.73, 0.08, 'Patterned gown', 'A blue and gold design covers the front of her dress.'),
], ['Metropolitan Museum of Art: Saint Catherine of Alexandria', 'https://www.metmuseum.org/art/collection/search/436908'])
A('MET436912', 'David', 'King David sits enthroned in flowing green robes, holding a psaltery.\nLorenzo Monaco was a monk as well as the foremost painter in Florence in the early fifteenth century. The gold ground, curving drapery and bright colour give the biblical singer a solemn, otherworldly presence. A pink floor lies below him.', [
    sp(0.483, 0.136, 0.07, 'Crowned head', 'A bearded face wears a crown beneath a tooled halo.'),
    sp(0.585, 0.392, 0.07, 'Psaltery', 'He plucks the strings of the instrument with which he sang the psalms.'),
    sp(0.454, 0.658, 0.09, 'Green mantle', 'Long rhythmic folds fall from his knees to the floor.'),
], ['Metropolitan Museum of Art: David', 'https://www.metmuseum.org/art/collection/search/436912'])
A('MET436926', 'Samuel P. Avery (1822–1904)', 'A bearded man in evening dress and a blue bow tie faces the viewer.\nRaimundo de Madrazo belonged to a distinguished family of Spanish painters and made his career in Paris. He portrayed Avery, a New York art dealer and collector, in 1876, with an inscription to him. The green ground is plain.', [
    sp(0.489, 0.288, 0.08, 'Alert face', 'Clear eyes and a reddish beard give a direct, friendly look.'),
    sp(0.463, 0.608, 0.05, 'Blue bow tie', 'A bright knot of silk enlivens the white shirt front.'),
    sp(0.582, 0.854, 0.04, 'Buttonhole', 'A small red flower sits on the dark lapel. It adds colour.'),
], ['Metropolitan Museum of Art: Samuel P. Avery (1822–1904)', 'https://www.metmuseum.org/art/collection/search/436926'])
A('MET436927', 'Masquerade Ball', 'Guests in costume dance and dine in a flower-filled hall with marble columns.\nRaimundo de Madrazo painted this busy entertainment in 1909. Bright gowns, fancy dress and palm fronds crowd the canvas, while couples at small tables pause to chat beside a little fountain in the centre. Garlands hang above the doorway.', [
    sp(0.227, 0.665, 0.07, 'Dancers', 'A pair whirl together in pale pink and white silk.'),
    sp(0.420, 0.765, 0.05, 'Fountain', 'A ring of blossoms surrounds a small jet of water.'),
    sp(0.712, 0.635, 0.08, 'Supper table', 'Guests lean together over a white cloth laid for supper.'),
], ['Metropolitan Museum of Art: Masquerade Ball', 'https://www.metmuseum.org/art/collection/search/436927'])
A('MET436928', 'Girls at a Window', 'Two young women lean at an open window, one in white and one in black.\nRaimundo de Madrazo was admired for his stylish pictures of Parisian and Spanish women. The red hair ribbon, pale lace and green shutter stand out against the deep shadow of the room behind them. Flowers grow by the sill.', [
    sp(0.342, 0.340, 0.05, 'Red ribbon', 'A bright bow sits in the hair of the girl in front.'),
    sp(0.719, 0.319, 0.06, 'Companion', 'The woman behind rests her cheek thoughtfully on her hand.'),
    sp(0.669, 0.581, 0.05, 'Folded hands', 'Arms rest along the iron bar across the window. Her cuffs are lace.'),
], ['Metropolitan Museum of Art: Girls at a Window', 'https://www.metmuseum.org/art/collection/search/436928'])
A('MET436935', 'The Tame Magpie', 'A ragged company sits among ruins, watching a magpie perched on a barrel.\nAlessandro Magnasco of Genoa painted restless, flickering scenes of people on the edges of society. Quick, nervous brushwork animates the figures, the broken arch and the smoky sky in this strange gathering. Barrels and timber lie scattered about.', [
    sp(0.621, 0.345, 0.04, 'Magpie', 'The black bird perches on top of the tall barrel.'),
    sp(0.251, 0.216, 0.09, 'Ruined arch', 'A broken span overgrown with plants frames the scene. Ivy hangs down.'),
    sp(0.294, 0.682, 0.09, 'Gathering', 'Men and women sprawl on the boards, gesturing and calling.'),
], ['Metropolitan Museum of Art: The Tame Magpie', 'https://www.metmuseum.org/art/collection/search/436935'])
A('MET436942', 'Ulrich Fugger the Younger (1490–1525)', 'A man with a forked beard and black cap is shown against a graded blue sky.\nHans Maler worked in Tyrol and painted several members of the Fugger family, the great bankers of Augsburg. Dated 1525, the precise drawing and smooth surface give a cool, exact record of the sitter.', [
    sp(0.385, 0.334, 0.07, 'Keen eyes', 'A sidelong glance looks past the viewer with calm reserve.'),
    sp(0.604, 0.188, 0.08, 'Black cap', 'A netted cap fits closely over the head. It is dark mesh.'),
    sp(0.385, 0.543, 0.08, 'Forked beard', 'Fine strokes describe the full reddish beard. It splits in two.'),
], ['Metropolitan Museum of Art: Ulrich Fugger the Younger (1490–1525)', 'https://www.metmuseum.org/art/collection/search/436942'])
A('MET436955', 'Head of Jean-Baptiste Faure (1830–1914)', "A bearded man with a balding head turns to look out, sketched with swift strokes.\nÉdouard Manet painted this study near the end of his life. Faure was a celebrated opera baritone and an early collector of Manet's work. The pale jacket is only lightly brushed in over the canvas.", [
    sp(0.448, 0.319, 0.08, 'Face', 'Warm flesh tones and heavy lids are built up with confident touches.'),
    sp(0.435, 0.520, 0.07, 'Beard', 'The full beard is brushed in soft strokes of brown.'),
    sp(0.643, 0.837, 0.09, 'Unfinished jacket', 'Bare canvas and a few dark lines suggest the clothing.'),
], ['Metropolitan Museum of Art: Head of Jean-Baptiste Faure (1830–1914)', 'https://www.metmuseum.org/art/collection/search/436955'])
A('MET437046', 'María Teresa (1638–1683), Infanta of Spain', 'A young princess in a broad black gown rests her hand beside a small dog.\nJuan Bautista Martínez del Mazo was the pupil and son-in-law of Velázquez. Painted in 1646, the portrait shows the eight-year-old daughter of Philip IV, who later married Louis XIV of France. A red curtain hangs behind her.', [
    sp(0.559, 0.282, 0.06, 'Young face', 'Fair curls and a red headdress frame a serious expression.'),
    sp(0.257, 0.47, 0.05, 'Lapdog', 'A little white and brown dog sits on the chair.'),
    sp(0.514, 0.772, 0.1, 'Black gown', 'The wide skirt, edged in silver, fills the lower picture.'),
], ['Metropolitan Museum of Art: María Teresa (1638–1683), Infanta of Spain', 'https://www.metmuseum.org/art/collection/search/437046'])
A('MET437064', 'Saint Clare', 'A nun in a brown habit holds a red book within a pointed gilded frame.\nLippo Memmi of Siena was the brother-in-law and close collaborator of Simone Martini. This small panel shows Clare of Assisi, the follower of Saint Francis who founded an order of nuns. The gold ground glows behind her.', [
    sp(0.475, 0.497, 0.06, 'Face', 'A tilted head and gentle eyes are framed by the white wimple.'),
    sp(0.403, 0.736, 0.05, 'Red book', 'She holds a bright volume in her slender hand. Gilt edges it.'),
    sp(0.499, 0.137, 0.08, 'Gilded gable', 'Carved foliage and pinnacles crown the original style of the frame.'),
], ['Metropolitan Museum of Art: Saint Clare', 'https://www.metmuseum.org/art/collection/search/437064'])
A('MET437086', 'Jacob van Dalen (1570–1644), Called Vallensis', 'An elderly man in black with a great white ruff looks out beside a coat of arms.\nMichiel van Mierevelt of Delft ran a busy studio and was the foremost Dutch portraitist of his generation. Painted in 1640, the grey hair and lined face are observed with sober exactness. The dark background is very plain.', [
    sp(0.501, 0.334, 0.07, 'Aged face', 'Watery eyes and a grey beard give a candid likeness.'),
    sp(0.451, 0.511, 0.09, 'Ruff', 'Layers of crisp white linen ring the neck. It is starched stiff.'),
    sp(0.113, 0.125, 0.05, 'Coat of arms', 'A red shield with a golden lion identifies the family.'),
], ['Metropolitan Museum of Art: Jacob van Dalen (1570–1644), Called Vallensis', 'https://www.metmuseum.org/art/collection/search/437086'])
A('MET437189', 'Interior of a Gothic Church at Night', 'Small figures with torches move through a vast, shadowy church with pointed arches.\nPieter Neeffs the Younger followed his father in painting views of Gothic interiors around Antwerp. Candlelight touches columns, carved monuments and tiled floor, turning precise architecture into a hushed night scene. The nave seems almost endless to any visitor.', [
    sp(0.383, 0.891, 0.05, 'Couple', 'A man and woman stroll by the light of a small flame.'),
    sp(0.508, 0.415, 0.08, 'Long aisle', 'Rows of pointed arches recede far into the darkness. Light grows faint there.'),
    sp(0.703, 0.631, 0.06, 'Monument', 'A carved tomb with figures stands against a great pier.'),
], ['Metropolitan Museum of Art: Interior of a Gothic Church at Night', 'https://www.metmuseum.org/art/collection/search/437189'])
A('MET437235', 'Ducks Resting in Sunshine', 'Ducks settle on a sunny patch of ground while one spreads its wings.\nJean-Baptiste Oudry was the leading animal painter of France under Louis XV. Painted in 1753, the picture sets the glowing birds against a twisted tree trunk, reeds and a fresh blue sky. The woodland beyond is cool and dense.', [
    sp(0.437, 0.696, 0.07, 'Spread wings', 'A drake stretches its pale wings in the warm light.'),
    sp(0.712, 0.823, 0.08, 'Resting ducks', 'Several birds doze or preen among the grasses. Ducklings huddle nearby.'),
    sp(0.325, 0.329, 0.08, 'Old trunk', 'A leaning, broken tree cuts across the upper left. Its bark is rough.'),
], ['Metropolitan Museum of Art: Ducks Resting in Sunshine', 'https://www.metmuseum.org/art/collection/search/437235'])
A('MET437252', 'A Mosque', 'A crowd gathers in a sunny square before domes, a minaret and pale stone walls.\nAlberto Pasini, born near Parma, travelled widely in Turkey and Persia and became famous for bright views of daily life there. Clear blue sky and crisp shadows make each stall and figure sparkle. The dust of the square is pale.', [
    sp(0.107, 0.322, 0.06, 'Minaret', 'A slender white tower rises high into the blue sky.'),
    sp(0.591, 0.291, 0.07, 'Domes', 'Rounded domes top the long crenellated wall. One is gilded.'),
    sp(0.612, 0.765, 0.09, 'Market crowd', 'Riders, traders and umbrellas fill the foreground of the square.'),
], ['Metropolitan Museum of Art: A Mosque', 'https://www.metmuseum.org/art/collection/search/437252'])
A('MET437456', 'Breton Fishermen and Their Families', 'Men, women and children in dark clothes crowd together, hands clasped and faces lit.\nThéodule Ribot was known for deep shadows inspired by Spanish painting of the seventeenth century. The white caps and weathered features emerge from the gloom, giving these coastal people a grave dignity. Nobody in the group smiles.', [
    sp(0.289, 0.526, 0.06, 'Old woman', 'Her lined face under a dark hood anchors the front row.'),
    sp(0.814, 0.438, 0.08, 'White caps', 'Pale Breton headdresses gleam at the right of the group.'),
    sp(0.340, 0.819, 0.07, 'Hands', 'Broad working hands are joined in the lower shadows. The fingers are thick.'),
], ['Metropolitan Museum of Art: Breton Fishermen and Their Families', 'https://www.metmuseum.org/art/collection/search/437456'])
A('MET437461', 'On the Seine', 'A calm river mirrors a bank of thick green trees and tall poplars under a soft sky.\nMartín Rico, born in Madrid, spent many years in France before settling in Venice. Painted in 1869, the wide format and delicate detail capture a quiet summer day beside the water. A few small boats lie near the shore.', [
    sp(0.106, 0.364, 0.05, 'Poplars', 'Slender trees stand high above the rest of the bank.'),
    sp(0.444, 0.727, 0.05, 'Figures', "Tiny people rest and work along the river's edge. They seem very small."),
    sp(0.712, 0.882, 0.08, 'Reflections', 'The still surface repeats the greens and pale clouds. Ripples are few.'),
], ['Metropolitan Museum of Art: On the Seine', 'https://www.metmuseum.org/art/collection/search/437461'])
A('MET437462', 'A Spanish Garden', 'A dark cypress rises above a flowering garden, a fountain and old whitewashed houses.\nMartín Rico painted this view in 1871, probably in Granada. Sharp southern sunlight, bright blooms and a cloudy blue sky are rendered in small, lively touches that make the courtyard glitter. Red flowers spill over the walls.', [
    sp(0.270, 0.342, 0.08, 'Cypress', 'The tall dark tree divides the sky and the buildings.'),
    sp(0.553, 0.777, 0.07, 'Fountain', 'A stone basin stands amid the flowers and leaves. A small figure sits there.'),
    sp(0.721, 0.502, 0.08, 'Balconies', 'Wooden galleries and arches line the sunlit houses. Shutters hang open.'),
], ['Metropolitan Museum of Art: A Spanish Garden', 'https://www.metmuseum.org/art/collection/search/437462'])
A('MET437465', 'Portrait of a Man', 'A man in a flowing wig wears orange silk and a deep blue cloak in an oval.\nHyacinthe Rigaud was the great portraitist of the court of Louis XIV. Painted in 1693, the shimmering fabrics, soft curls and assured gaze show why wealthy sitters were eager to be painted by him.', [
    sp(0.536, 0.313, 0.07, 'Face', 'A composed expression and dark eyes meet the viewer. His chin is firm.'),
    sp(0.288, 0.397, 0.08, 'Great wig', 'Long fair curls cascade far down over the shoulders. It frames his face.'),
    sp(0.261, 0.814, 0.09, 'Blue cloak', 'A sweep of rich drapery wraps across the orange coat.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437465'])
A('MET437479', 'The Return of the Cattle', 'Herders drive cattle beneath a lofty ruined arch as the sky glows orange.\nHubert Robert spent years in Italy and filled his paintings with ancient ruins mixed with everyday life. A hanging lantern, a wooden gate and resting figures contrast with the grandeur of the old stonework. Dust and warm light fill the passage.', [
    sp(0.487, 0.23, 0.09, 'Ruined arch', 'Massive masonry overgrown with plants frames the sunset. Vines trail from it.'),
    sp(0.4, 0.532, 0.04, 'Lantern', 'A small lamp hangs on a long cord from the vault.'),
    sp(0.33, 0.856, 0.07, 'Cattle', 'A pale cow and herders gather at the foot of the arch.'),
], ['Metropolitan Museum of Art: The Return of the Cattle', 'https://www.metmuseum.org/art/collection/search/437479'])
A('MET437645', 'Portrait of a Man, Said to be Christopher Columbus', 'A man in a black cap and gown looks out, one hand laid across his chest.\nSebastiano del Piombo painted this in 1519, some years after Columbus had died, so it cannot be taken from life. The Latin inscription naming him shaped how later generations imagined the navigator. His name still draws many viewers.', [
    sp(0.516, 0.189, 0.06, 'Face', 'A firm mouth and guarded eyes give a commanding look.'),
    sp(0.581, 0.655, 0.07, 'Hand', 'Long fingers spread across the dark garment. None wears a ring.'),
    sp(0.240, 0.071, 0.08, 'Inscription', 'Latin capitals along the top identify the sitter. They run in two lines.'),
], ['Metropolitan Museum of Art: Portrait of a Man, Said to be Christopher Columbus', 'https://www.metmuseum.org/art/collection/search/437645'])
A('MET437757', 'Old Woman Praying', 'An old woman clasps her hands before a hidden candle, holding a string of beads.\nMatthias Stom, a Dutch painter active in Italy, was a master of scenes lit by a single flame. The glow reveals every wrinkle and the fur of her collar, while darkness closes in around her devotion.', [
    sp(0.484, 0.271, 0.07, 'Lit face', 'Wide eyes and furrowed skin catch the warm light. Her lips are parted.'),
    sp(0.395, 0.772, 0.07, 'Clasped hands', 'Her fingers are pressed together in earnest prayer. Beads hang below.'),
    sp(0.14, 0.699, 0.05, 'Candle', 'The flame is partly shielded and lights the whole scene.'),
], ['Metropolitan Museum of Art: Old Woman Praying', 'https://www.metmuseum.org/art/collection/search/437757'])
A('MET437819', 'Doge Alvise Mocenigo (1507–1577) Presented to the Redeemer', "The ruler of Venice kneels on marble steps as Christ sweeps down toward him.\nJacopo Tintoretto made this vivid oil study for a large picture in the Doge's Palace. Saints stand at the right, and the sea and sky appear between tall columns in quick, energetic strokes. Angels and a vision appear above the sea.", [
    sp(0.478, 0.559, 0.07, 'The Doge', 'He kneels in his state robes in the middle of the steps.'),
    sp(0.142, 0.31, 0.08, 'Christ', 'A figure in pink and blue flies in from the left.'),
    sp(0.753, 0.538, 0.09, 'Saints', "A group with haloes and a bishop's staff waits at the right."),
], ['Metropolitan Museum of Art: Doge Alvise Mocenigo (1507–1577) Presented to the Redeemer', 'https://www.metmuseum.org/art/collection/search/437819'])
A('MET437865', 'Halt of the Hunt', 'Elegant hunters picnic on the grass beneath tall trees, with dogs and servants nearby.\nCarle Vanloo became first painter to Louis XV. This study of about 1737 was made for a larger decoration on the theme of royal hunting, and shows fashionable ease in the open air. White cloths and bottles cover the ground.', [
    sp(0.409, 0.647, 0.08, 'Yellow gown', 'A lady in blue and gold spreads her skirts on the ground.'),
    sp(0.508, 0.522, 0.05, 'Standing huntsman', 'A man in a red coat bends to serve the company.'),
    sp(0.211, 0.877, 0.06, 'Dogs', 'Hounds rest and nose about at the lower left. One looks up.'),
], ['Metropolitan Museum of Art: Halt of the Hunt', 'https://www.metmuseum.org/art/collection/search/437865'])
A('MET437913', 'A Saint (Mark?) Reading', 'A bearded saint tilts his head and presses a bound book close to read it.\nBartolomeo Vivarini belonged to a family of painters from Murano, near Venice. The crisp lines, tooled gold background and strong red sleeves give this panel a sculptural clarity typical of his art. The halo is punched into the gold.', [
    sp(0.524, 0.23, 0.08, 'Curled hair', 'Tight dark curls and a beard are drawn with sharp precision.'),
    sp(0.721, 0.553, 0.08, 'Book', 'A red binding with stamped ornament fills his hands. Its edges are gilded.'),
    sp(0.524, 0.637, 0.06, 'Hand', 'Long knotted fingers grip the volume firmly. The nails are clear.'),
], ['Metropolitan Museum of Art: A Saint (Mark?) Reading', 'https://www.metmuseum.org/art/collection/search/437913'])
A('MET437970', 'Saint Benedict', 'A monk in a black habit stands in a rocky landscape, raising his hand over a jug.\nFrancisco de Zurbarán painted many solemn saints for the religious houses of Spain. Benedict blesses a vessel, recalling the story that his blessing broke a cup of poisoned wine. The clouds behind him are heavy and grey.', [
    sp(0.676, 0.111, 0.06, 'Face', 'A lean face turns toward the viewer with grave calm.'),
    sp(0.332, 0.315, 0.05, 'White jug', 'The pale vessel shines out against the dark habit. It has a lid.'),
    sp(0.125, 0.733, 0.05, 'Small figure', 'A tiny kneeling monk appears in the distance. He faces away.'),
], ['Metropolitan Museum of Art: Saint Benedict', 'https://www.metmuseum.org/art/collection/search/437970'])
A('MET438373', 'A Winter Landscape with Ice Skaters and an Imaginary Castle', 'Crowds skate and stroll on a frozen river below a tall reddish castle.\nChristoffel van den Berghe worked in Middelburg in the early seventeenth century. Twisting bare trees, snowy roofs and dozens of tiny figures make a lively picture of winter pleasures under a heavy grey sky. Birds circle above the frozen town.', [
    sp(0.559, 0.49, 0.08, 'Castle', 'An invented building with a pointed tower dominates the middle.'),
    sp(0.244, 0.406, 0.1, 'Bare tree', 'Black gnarled branches spread against the pale sky. Crows perch there.'),
    sp(0.671, 0.879, 0.08, 'Skaters', 'People glide, chat and tumble across the ice. Some carry sticks.'),
], ['Metropolitan Museum of Art: A Winter Landscape with Ice Skaters and an Imaginary Castle', 'https://www.metmuseum.org/art/collection/search/438373'])
A('MET839041', 'Study of Water and Plants', 'Dark still water reflects the sky among leaves along a shaded bank.\nThomas Fearnley was a leading Norwegian landscape painter of the Romantic age who travelled widely to sketch outdoors. This close study of 1837 looks patiently at reflections, broad leaves and tangled growth. The mood is cool and hushed.', [
    sp(0.209, 0.283, 0.08, 'Reflections', 'Pale light and trunks shimmer on the quiet surface. Ripples break them.'),
    sp(0.641, 0.803, 0.09, 'Broad leaves', 'Long green blades fan out from the near bank. Some are spotted.'),
    sp(0.121, 0.745, 0.08, 'Flowering weeds', 'Small fresh plants crowd the lower left corner. White petals show.'),
], ['Metropolitan Museum of Art: Study of Water and Plants', 'https://www.metmuseum.org/art/collection/search/839041'])
A('MET872016', 'A Man Seated and Asleep', 'A man in a hat dozes in a chair, his cheek resting on his hand.\nGiuseppe Abbati was one of the Macchiaioli, painters in Florence who built pictures from bold patches of light and shade. The striped wall and narrow wooden panel give this quiet moment striking simplicity. The colours are deep and earthy.', [
    sp(0.482, 0.145, 0.07, 'Hat', 'A dark brimmed hat shades the eyes of the sleeper.'),
    sp(0.639, 0.263, 0.06, 'Resting head', 'His face leans heavily against a closed hand. His beard is thick.'),
    sp(0.821, 0.069, 0.05, 'Striped wall', 'Vertical bands of blue and white set off the figure.'),
], ['Metropolitan Museum of Art: A Man Seated and Asleep', 'https://www.metmuseum.org/art/collection/search/872016'])
A('MET822083', 'Bindo Altoviti (1491–1557)', 'A bearded banker in a fur-lined black coat stands before a patterned green curtain.\nFrancesco Salviati painted leading Florentines living in Rome, among them Altoviti, a wealthy banker and patron of artists. The elaborate textures and calm, watchful pose express rank and refined taste. A tasselled red object lies at the left.', [
    sp(0.478, 0.233, 0.06, 'Face', 'Light falls on a reserved expression and reddish beard. His eyes turn aside.'),
    sp(0.572, 0.479, 0.07, 'Fur trim', 'A broad band of soft fur edges the dark coat.'),
    sp(0.855, 0.122, 0.08, 'Green curtain', 'Large leaf patterns decorate the cloth behind him. It falls in folds.'),
], ['Metropolitan Museum of Art: Bindo Altoviti (1491–1557)', 'https://www.metmuseum.org/art/collection/search/822083'])
A('MET436688', 'Mrs. Thomas Pechell', 'A woman in a white dress and head wrap turns to glance over her shoulder.\nJohn Hoppner was a leading London portrait painter and a rival of Thomas Lawrence. Painted in 1799, the sitter, born Charlotte Clavering, appears fresh and lively against a soft brown ground. A dark shawl slips from her arm.', [
    sp(0.505, 0.303, 0.07, 'Face', 'Rosy cheeks and a direct look give immediate charm. Her lips are red.'),
    sp(0.407, 0.167, 0.08, 'Head wrap', 'White fabric is wound loosely around her curls. A veil hangs behind.'),
    sp(0.493, 0.73, 0.08, 'White dress', 'The simple high-waisted gown follows the fashion of the time.'),
], ['Metropolitan Museum of Art: Mrs. Thomas Pechell', 'https://www.metmuseum.org/art/collection/search/436688'])
A('MET438948', 'View in the Stables of the Villa of Maecenas, Tivoli', 'A long dark vault leads the eye to a bright patch of countryside.\nFrançois-Marius Granet, from Aix-en-Provence, lived for many years in Rome and loved the light inside old buildings. This small study contrasts rough, shadowed ruins with the sunlit plain seen beyond. Brushwork is quick, loose and very sure.', [
    sp(0.460, 0.755, 0.07, 'Bright opening', 'Distant fields and sky glow at the end of the tunnel.'),
    sp(0.404, 0.247, 0.09, 'Ancient vault', 'Broken masonry curves overhead in warm brown shadow. Plants hang down.'),
    sp(0.510, 0.788, 0.03, 'Tiny figure', 'A single small person gives the space its scale. It is easily missed.'),
], ['Metropolitan Museum of Art: View in the Stables of the Villa of Maecenas, Tivoli', 'https://www.metmuseum.org/art/collection/search/438948'])

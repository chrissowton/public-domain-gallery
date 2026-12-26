# Batch 194: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET437103', 'Harbor Scene: An English Ship with Sails Loosened Firing a Gun', 'An English warship fires a salute in a calm harbour crowded with smaller vessels.\nPeter Monamy, a self-taught marine painter in London, followed the manner of the Dutch masters who had worked in England. White gun smoke billows beside the great hull, while flags and loosened sails stand out against a soft, hazy sky at the end of the day.', [
    sp(0.681, 0.473, 0.08, 'Warship', 'Flags fly from the masts of the large ship lying at anchor.'),
    sp(0.529, 0.672, 0.07, 'Gun smoke', 'A dense white cloud rolls across the water from the fired cannon.'),
    sp(0.193, 0.772, 0.07, 'Small craft', 'A smaller boat with a brown sail rides in the left foreground.'),
], ['Metropolitan Museum of Art: Harbor Scene: An English Ship with Sails Loosened Firing a Gun', 'https://www.metmuseum.org/art/collection/search/437103'])
A('MET437147', 'The Court of the Princess', 'Richly dressed ladies and courtiers gather on a flight of steps beneath a great arch.\nAdolphe Monticelli of Marseilles painted imaginary festivals in thick, jewel-like touches. Forms melt into glowing golds and reds, so the scene reads like a remembered dream. His bold paint surface later won the admiration of Vincent van Gogh.', [
    sp(0.498, 0.587, 0.07, 'The princess', 'A central figure in pale green stands at the top of the stair.'),
    sp(0.285, 0.652, 0.07, 'Ladies', 'Gowns of rose and gold are built up in thick dabs of paint.'),
    sp(0.498, 0.228, 0.08, 'Archway', 'The bright opening above frames the gathering with a golden glow.'),
], ['Metropolitan Museum of Art: The Court of the Princess', 'https://www.metmuseum.org/art/collection/search/437147'])
A('MET437161', 'The Bell Inn', 'Country folk gather outside a thatched inn beneath a hanging sign with a bell.\nGeorge Morland was one of the most popular English painters of rural life in the late eighteenth century. Travellers drink, talk and rest, while a haystack, trees and clouded sky give the village scene an easy, lived-in warmth.', [
    sp(0.386, 0.509, 0.05, 'Inn sign', 'The painted board hanging from its post gives the house its name.'),
    sp(0.336, 0.693, 0.07, 'Drinkers', 'A group of men pause to talk and drink by the door.'),
    sp(0.712, 0.443, 0.08, 'Thatched cottage', 'The whitewashed walls and heavy roof catch the warm afternoon light.'),
], ['Metropolitan Museum of Art: The Bell Inn', 'https://www.metmuseum.org/art/collection/search/437161'])
A('MET437164', 'Bartolomeo Bonghi (died 1584)', 'A bearded lawyer in a fur-lined robe sits in a carved chair holding a book.\nGiovanni Battista Moroni of northern Italy was renowned for direct, unflattering likenesses. The sitter turns to meet our gaze as though interrupted, and a window at the left opens onto towers and roofs under a clear blue sky.', [
    sp(0.543, 0.209, 0.07, 'Direct gaze', 'His sharp eyes and red beard give the sitter a commanding presence.'),
    sp(0.293, 0.725, 0.06, 'Book', 'One hand rests on a volume that alludes to his learning.'),
    sp(0.141, 0.164, 0.07, 'View of town', 'A tower and houses appear through the window behind him.'),
], ['Metropolitan Museum of Art: Bartolomeo Bonghi (died 1584)', 'https://www.metmuseum.org/art/collection/search/437164'])
A('MET437171', 'The Old Castle', 'A weathered brick tower rises over dark trees beneath a great cloudy sky.\nEmanuel Murant, a Dutch painter from Amsterdam, was fond of old buildings and rendered their crumbling brickwork with patient care. Low light warms the tower against blue patches between the clouds, while a few small figures move below.', [
    sp(0.183, 0.4, 0.07, 'Brick tower', 'The tall turreted tower glows warm red against the evening sky.'),
    sp(0.529, 0.629, 0.07, 'Grove beside the tower', 'Dense green crowns form a dark band across the middle.'),
    sp(0.569, 0.229, 0.1, 'Restless clouds', 'Heavy grey masses part to reveal bright patches of blue sky.'),
], ['Metropolitan Museum of Art: The Old Castle', 'https://www.metmuseum.org/art/collection/search/437171'])
A('MET437179', 'Near Penshurst, Kent', 'A great oak and a rough wooden fence overlook a gentle English valley.\nPatrick Nasmyth, born in Edinburgh, was admired for his careful pictures of southern English scenery, and was sometimes called the English Hobbema. Painted in 1828, this view sets leafy trees and a quiet pond beneath a broad, cloud-filled sky.', [
    sp(0.234, 0.377, 0.09, 'Great oak', 'Every branch and cluster of leaves is described with loving care.'),
    sp(0.142, 0.78, 0.07, 'Rustic fence', 'The weathered posts lead the eye along the sandy bank.'),
    sp(0.61, 0.925, 0.07, 'Still pond', 'Water in the foreground reflects the darker shapes of the bank.'),
], ['Metropolitan Museum of Art: Near Penshurst, Kent', 'https://www.metmuseum.org/art/collection/search/437179'])
A('MET437190', 'The Farrier', 'A moonlit river glimmers beside a farmhouse as a fire burns on the bank.\nAert van der Neer was the great Dutch specialist in night scenes. The pale moon behind clouds, the glow from the smithy window and the bright flames create a subtle play of light across dark water, trees and figures.', [
    sp(0.361, 0.649, 0.05, 'Moon', 'A pale disc breaks through the clouds and silvers the river.'),
    sp(0.706, 0.820, 0.06, 'Fire', 'Bright flames and smoke flare up on the right bank.'),
    sp(0.118, 0.609, 0.07, 'Farmhouse', 'Lit windows suggest work continuing inside long after nightfall. It stands by the water.'),
], ['Metropolitan Museum of Art: The Farrier', 'https://www.metmuseum.org/art/collection/search/437190'])
A('MET437193', 'The Reader', 'A woman in a white headscarf looks up from a large book at her table.\nEglon van der Neer, son of the night painter Aert, became known for refined interiors. Her rose-coloured sleeves and red chair glow against the dark wall, and an inkwell with a quill stands ready beside her.', [
    sp(0.254, 0.344, 0.07, 'Upward glance', 'She pauses in her reading as though someone had just spoken.'),
    sp(0.565, 0.668, 0.08, 'Open book', 'Its broad pages lie spread across the edge of the table.'),
    sp(0.861, 0.657, 0.05, 'Inkwell', 'A quill stands in the stand ready for writing notes.'),
], ['Metropolitan Museum of Art: The Reader', 'https://www.metmuseum.org/art/collection/search/437193'])
A('MET437236', 'Head of a Donor', "A balding man with a blue collar gazes intently past a hand that touches his head.\nAlbert van Ouwater, an early painter of Haarlem, is known from very few works. This fragment was cut from a larger altarpiece, where a saint's hand presented the kneeling patron to the holy figures.", [
    sp(0.573, 0.334, 0.07, 'Intent eyes', 'The steady sideways gaze was once directed toward a sacred scene.'),
    sp(0.105, 0.142, 0.06, "Saint's hand", 'Fingers at the upper left are all that remain of the protector.'),
    sp(0.450, 0.833, 0.08, 'Blue collar', 'The rich blue band edged with gold marks fine clothing.'),
], ['Metropolitan Museum of Art: Head of a Donor', 'https://www.metmuseum.org/art/collection/search/437236'])
A('MET437237', 'Portrait of a Woman', 'A woman in black with a broad white ruff holds a pair of gloves beside a table.\nJürgen Ovens, born in northern Germany, trained in the Netherlands and worked in Amsterdam and at the Gottorp court. Painted in 1650, the portrait sets her calm face and rich Turkish carpet against a plain dark wall.', [
    sp(0.528, 0.281, 0.05, 'Composed face', 'A gentle half smile softens the formality of the pose.'),
    sp(0.359, 0.674, 0.05, 'Gloves', 'She holds a fine pair of gloves as a sign of standing.'),
    sp(0.726, 0.893, 0.09, 'Table carpet', 'A patterned rug covers the table with warm reds and blues.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437237'])
A('MET437239', 'The Grandchildren of Sir William Heathcote', 'Four young children play at harvest time under a shady tree.\nWilliam Owen was a successful London portrait painter at the turn of the nineteenth century. One child holds a sheaf of wheat on her head while the baby sleeps, turning a family portrait into a cheerful scene of country life.', [
    sp(0.753, 0.223, 0.07, 'Wheat crown', 'A standing girl lifts a golden sheaf above her head.'),
    sp(0.285, 0.806, 0.07, 'Sleeping baby', 'The youngest child dozes peacefully in the middle of the group.'),
    sp(0.346, 0.421, 0.06, 'Seated boy', 'He turns toward the others and reaches out his hand.'),
], ['Metropolitan Museum of Art: The Grandchildren of Sir William Heathcote', 'https://www.metmuseum.org/art/collection/search/437239'])
A('MET437251', 'A Mosque', 'A crowd of riders and a yellow carriage wait by the gate of a great mosque.\nAlberto Pasini, born near Parma, travelled in Turkey and Persia and became famous for bright scenes of the East. A slender minaret, domes and leafy trees rise into a brilliant blue sky flecked with cloud.', [
    sp(0.493, 0.176, 0.06, 'Minaret', 'The tall slender tower pierces the clear blue sky above the dome.'),
    sp(0.378, 0.327, 0.08, 'Domes', 'Rounded roofs climb behind the trees and the outer wall.'),
    sp(0.707, 0.780, 0.06, 'Carriage', 'A gilded yellow coach stands among the waiting horsemen. Onlookers crowd near its wheels.'),
], ['Metropolitan Museum of Art: A Mosque', 'https://www.metmuseum.org/art/collection/search/437251'])
A('MET437265', 'Maria Luisa of Parma (1751–1819), Later Queen of Spain', 'A young bride in a wide striped court gown stands beside a red chair.\nLaurent Pécheux, a French painter working in Italy, made this portrait in 1765 around the time of her marriage to the heir to the Spanish throne. She holds a small miniature, while drapery and columns announce royal rank.', [
    sp(0.515, 0.309, 0.05, 'Young princess', 'Powdered hair and jewels frame a calm and youthful face.'),
    sp(0.229, 0.47, 0.05, 'Miniature', 'The little portrait in her hand probably shows her future husband.'),
    sp(0.412, 0.626, 0.1, 'Court gown', 'The broad hooped skirt of gold and silver stripes fills the space.'),
], ['Metropolitan Museum of Art: Maria Luisa of Parma (1751–1819), Later Queen of Spain', 'https://www.metmuseum.org/art/collection/search/437265'])
A('MET437269', 'January: Cernay, near Rambouillet', 'A red sun sinks behind a snowbound village while birds wheel overhead.\nLéon-Germain Pelouse was a largely self-taught landscape painter who worked often around Cernay, south-west of Paris. The warm sunset contrasts sharply with the cold blue snow, bare branches and quiet cottages of midwinter. The picture captures the hush of a winter evening.', [
    sp(0.727, 0.679, 0.05, 'Setting sun', 'A low red glow burns at the edge of the snowy fields.'),
    sp(0.279, 0.446, 0.08, 'Bare tree', 'Its tangled dark branches stand out clearly against the sky.'),
    sp(0.613, 0.105, 0.08, 'Flying birds', 'A few dark shapes cross the clouds as evening falls.'),
], ['Metropolitan Museum of Art: January: Cernay, near Rambouillet', 'https://www.metmuseum.org/art/collection/search/437269'])
A('MET437280', 'The Strong Family', 'A large family in Georgian dress gathers around card tables in a panelled room.\nCharles Philips was known for conversation pieces, group portraits showing families at leisure. Small elegant figures, green damask walls and a carved chimneypiece with a bust present a picture of orderly prosperity in 1732. Three generations seem to be gathered together.', [
    sp(0.437, 0.278, 0.04, 'Portrait bust', 'A sculpted head presides over the room from above the fireplace.'),
    sp(0.594, 0.502, 0.07, 'Standing man', 'The tall figure in black stands at the centre of the company.'),
    sp(0.452, 0.783, 0.05, 'Young girls', 'Little daughters in white dresses stand between the two tables.'),
], ['Metropolitan Museum of Art: The Strong Family', 'https://www.metmuseum.org/art/collection/search/437280'])
A('MET437303', 'Washerwoman, Study', 'A working woman in a striped blouse and yellow headscarf sits and looks aside.\nCamille Pissarro, a founder of Impressionism, turned in the late 1870s to large studies of country people. Short, woven brushstrokes of blue and green unite the sitter with the wall behind her. The close view gives her a quiet dignity.', [
    sp(0.513, 0.383, 0.08, 'Face', 'Warm pinks model her thoughtful face, turned away from the viewer.'),
    sp(0.485, 0.220, 0.08, 'Headscarf', 'The yellow cloth is a bright accent against the cool greens.'),
    sp(0.619, 0.895, 0.08, 'Folded hands', 'Her hands rest quietly in her lap after a day of work.'),
], ['Metropolitan Museum of Art: Washerwoman, Study', 'https://www.metmuseum.org/art/collection/search/437303'])
A('MET437322', 'Portrait of a Woman', 'A young woman is shown in strict profile against a blue sky, her hair braided with pearls.\nPiero del Pollaiuolo and his brother ran one of the most inventive workshops in Florence. The crisp outline, red brocade dress and jewelled necklace were typical of portraits made to mark betrothals and marriages.', [
    sp(0.303, 0.292, 0.07, 'Profile', 'A clear, unbroken contour sets the face against the sky.'),
    sp(0.627, 0.138, 0.07, 'Hair and pearls', 'An intricate style with ribbons and jewels shows fashionable taste.'),
    sp(0.488, 0.809, 0.09, 'Brocade', 'The rich patterned fabric of her bodice speaks of family wealth.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437322'])
A('MET437324', 'Portrait of a Young Woman', "A young woman in a white cap and ruffled collar gazes out from a dark ground.\nPieter Pourbus worked in Bruges and was the city's leading painter of the mid sixteenth century. Smooth modelling, a neat cap and several gold chains give the sitter a quiet, precise presence. Nothing distracts from the face.", [
    sp(0.485, 0.329, 0.08, 'Face', 'Large eyes and pale skin are modelled with smooth, delicate care.'),
    sp(0.431, 0.145, 0.07, 'White cap', 'The soft linen cap covers her neatly parted hair. Its edges are crisp.'),
    sp(0.539, 0.665, 0.08, 'Gold chains', 'Several strands of chain lie across her dark bodice. They glint softly.'),
], ['Metropolitan Museum of Art: Portrait of a Young Woman', 'https://www.metmuseum.org/art/collection/search/437324'])
A('MET437325', 'Margherita Gonzaga (1591–1632), Princess of Mantua', 'A princess in an embroidered gown and great lace collar holds a calm pose.\nFrans Pourbus the Younger served the courts of Mantua and Paris and excelled at painting costly costume. Her jewelled headdress and vast ruff frame the face, presenting a young woman whose marriage was a matter of politics.', [
    sp(0.412, 0.340, 0.06, 'Young face', 'Her reserved expression is typical of formal court portraiture. Her eyes are steady.'),
    sp(0.427, 0.137, 0.05, 'Jewelled headdress', 'A tall ornament of pearls and gems crowns her auburn hair.'),
    sp(0.614, 0.287, 0.08, 'Lace collar', 'The great standing ruff is painted thread by thread. It spreads like a fan.'),
], ['Metropolitan Museum of Art: Margherita Gonzaga (1591–1632), Princess of Mantua', 'https://www.metmuseum.org/art/collection/search/437325'])
A('MET437503', 'Mrs. George Horsley (Charlotte Mary Talbot)', 'A young woman in a white bonnet and dark cloak looks over her shoulder.\nJohn Westbrooke Chandler was a British portraitist who trained at the Royal Academy and later worked in Scotland. Pink cheeks and soft ribbons stand out against a shadowy background and a strip of evening sky. The portrait feels fresh and informal.', [
    sp(0.438, 0.386, 0.06, 'Face', 'Rosy cheeks and dark eyes give the likeness a gentle warmth.'),
    sp(0.526, 0.188, 0.07, 'Bonnet', 'The pale hat with its ties frames her head like a halo.'),
    sp(0.401, 0.522, 0.06, 'White bow', 'A full ribbon tied at the chin lights up the dark dress.'),
], ['Metropolitan Museum of Art: Mrs. George Horsley (Charlotte Mary Talbot)', 'https://www.metmuseum.org/art/collection/search/437503'])
A('MET437510', 'Portrait of a Man', 'A man in a bright red tunic and black cap faces the viewer against a pale sky.\nCosimo Rosselli worked in Florence and was among the painters called to decorate the Sistine Chapel. Firm outlines and flat, strong colour make the likeness direct, and his hand appears at the lower edge.', [
    sp(0.381, 0.333, 0.07, 'Serious face', 'Steady eyes and a firm mouth convey a reserved character.'),
    sp(0.502, 0.130, 0.06, 'Black cap', 'The round cap sits neatly on a thick head of curls.'),
    sp(0.334, 0.936, 0.05, 'Hand', 'His fingers come together at the bottom of the panel.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437510'])
A('MET437600', 'Portrait of a Woman', 'A lady in a pink brocade gown and jewels holds a small white dog.\nRolán de Moys, born in Brussels, built his career in Aragon painting the Spanish nobility. The tall collar, ropes of pearls and jewelled headdress are recorded with care, reflecting the stiff splendour of court fashion. The plain backdrop lets the costume shine.', [
    sp(0.458, 0.279, 0.06, 'Face', 'A composed, direct look holds the viewer at a formal distance.'),
    sp(0.472, 0.544, 0.06, 'Pearl ropes', 'Long strands of pearls hang across the richly worked bodice.'),
    sp(0.601, 0.871, 0.06, 'Little dog', 'The fluffy pet is tucked under her hand as a companion.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437600'])
A('MET437610', 'Portrait of a Man', 'A bearded man in a black cap turns to look over his shoulder, holding a small book.\nAndrea del Sarto was the leading painter of Florence in the years after Leonardo left. The soft shading, the grey silk sleeve and the sudden turn of the head make the sitter seem caught mid-thought.', [
    sp(0.391, 0.210, 0.07, 'Over the shoulder', 'His eyes meet ours as if someone had just called him.'),
    sp(0.545, 0.115, 0.08, 'Black cap', 'A broad soft cap crowns the head against green darkness.'),
    sp(0.124, 0.725, 0.06, 'Small book', 'He holds a little volume, perhaps a sign of learned interests.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437610'])
A('MET437631', 'Night Scene on the Volga', 'Boats lie on a broad river as moonlight breaks through dark clouds.\nAlexei Savrasov was a pioneer of Russian landscape painting and visited the Volga several times. Painted in 1871, the same year as his famous view of returning rooks, it turns the river into a vast, brooding expanse of gold and brown.', [
    sp(0.264, 0.240, 0.08, 'Moonlit clouds', 'Light breaks behind heavy clouds and glows across the sky.'),
    sp(0.634, 0.603, 0.07, 'Moored boats', 'Tall masts stand out as dark silhouettes against the water.'),
    sp(0.079, 0.448, 0.05, 'Far bank', 'A church spire and buildings rise faintly along the shore.'),
], ['Metropolitan Museum of Art: Night Scene on the Volga', 'https://www.metmuseum.org/art/collection/search/437631'])
A('MET437640', 'Baron Alexander von Humboldt (1769–1859)', "An elderly scientist sits outdoors with a notebook, snowy peaks behind him.\nJulius Schrader painted this likeness in Berlin in the year Humboldt died. The mountains recall the great explorer's journeys in South America, where his climbing on Chimborazo had made him famous. His coat and hat lie beside him on the rock.", [
    sp(0.455, 0.313, 0.07, 'White hair', 'His lined face and white hair show great age and alertness.'),
    sp(0.407, 0.647, 0.07, 'Notebook', 'With a pencil in hand he records observations as he did for decades.'),
    sp(0.192, 0.501, 0.07, 'Snowy mountain', 'The distant peak evokes the volcanoes of the Andes. It glows in the low light.'),
], ['Metropolitan Museum of Art: Baron Alexander von Humboldt (1769–1859)', 'https://www.metmuseum.org/art/collection/search/437640'])
A('MET437641', 'Arabs on the March', 'Mounted riders in robes pick their way across a dry, rocky landscape in evening light.\nAdolf Schreyer of Frankfurt travelled in North Africa and the Near East, and specialised in horsemen. A white horse with a flowing tail catches the glow and draws the eye through the group. Dust and dusk soften the distant hills.', [
    sp(0.582, 0.614, 0.07, 'White horse', 'The pale mount shines among the darker horses and earth.'),
    sp(0.561, 0.356, 0.05, 'Lead rider', 'A figure in white robes sits tall with a long gun.'),
    sp(0.257, 0.356, 0.07, 'Riders ahead', 'Other horsemen climb the slope toward the distant walls. Their horses move at a walk.'),
], ['Metropolitan Museum of Art: Arabs on the March', 'https://www.metmuseum.org/art/collection/search/437641'])
A('MET437660', 'Portrait of a Horseman', 'A gentleman in a black hat rides a grey horse with a brown dog running beside.\nJames Seymour was among the earliest British specialists in sporting pictures. He sets the rider in crisp profile before a country house and parkland, proudly displaying both the animal and the estate. The wide sky fills with rosy clouds.', [
    sp(0.553, 0.128, 0.04, 'Rider', 'He turns to face us from beneath his three-cornered hat.'),
    sp(0.305, 0.427, 0.07, 'Grey horse', 'The mount steps high with arched neck and docked tail.'),
    sp(0.173, 0.825, 0.07, 'Running dog', 'A lean brown hound trots along in front. It adds lively movement.'),
], ['Metropolitan Museum of Art: Portrait of a Horseman', 'https://www.metmuseum.org/art/collection/search/437660'])
A('MET437662', "William Archer Shee (1810–1899), the Artist's Son", 'A boy in a red jacket with a frilled collar rests his head on his hand.\nSir Martin Archer Shee, born in Dublin, later became President of the Royal Academy. Painting his own son, he captures a dreamy, upward look with warm colour and easy, fluent brushwork. The warm shadows around him add to the mood.', [
    sp(0.559, 0.289, 0.07, 'Upward look', 'His wide eyes drift away as if lost in daydreams.'),
    sp(0.525, 0.449, 0.07, 'Frilled collar', 'The crisp white ruffle lights up the deep red of his jacket.'),
    sp(0.222, 0.729, 0.06, 'Resting arm', 'His other hand rests low in the shadowed foreground. The pose is casual.'),
], ["Metropolitan Museum of Art: William Archer Shee (1810–1899), the Artist's Son", 'https://www.metmuseum.org/art/collection/search/437662'])
A('MET437687', 'Johan Hulshout (1623–1687)', 'A man in black with a lace cravat stands with one hand on his hip by a column.\nPieter van Slingelandt of Leiden was a follower of Gerrit Dou, noted for painstaking detail. A balustrade, garden sculpture and arches in the distance give the merchant an air of cultivated prosperity.', [
    sp(0.369, 0.223, 0.05, 'Sitter', 'A confident look and long hair suit a man of standing.'),
    sp(0.388, 0.317, 0.05, 'Lace cravat', 'Every loop of the fine white lace is carefully picked out.'),
    sp(0.716, 0.392, 0.07, 'Garden ornament', 'Stone decoration on the balustrade frames a view of the grounds.'),
], ['Metropolitan Museum of Art: Johan Hulshout (1623–1687)', 'https://www.metmuseum.org/art/collection/search/437687'])
A('MET437759', 'Portrait of a Woman', 'A young woman in an embroidered cap and brown dress sits before a red hanging.\nBernhard Strigel of Memmingen was court painter to Emperor Maximilian I. A window at the left opens onto water and houses, while the gold necklace and fine stitching are set out with loving precision. The red cloth behind her adds rich colour.', [
    sp(0.540, 0.291, 0.07, 'Face', 'Her gentle, sideways look gives the likeness a quiet charm.'),
    sp(0.677, 0.187, 0.08, 'Embroidered cap', 'The tall patterned headdress was a mark of married status.'),
    sp(0.158, 0.229, 0.06, 'Window view', 'A small landscape with buildings opens behind her. It opens onto the countryside.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437759'])
A('MET437760', 'Landscape with Cattle', 'Cows rest on a riverbank near a sleeping herdsman under a wide evening sky.\nJacob van Strij of Dordrecht admired his townsman Aelbert Cuyp and painted in a similar golden manner. The low horizon, soft clouds and contented animals evoke the calm of the Dutch countryside. Sails and roofs dot the hazy distance.', [
    sp(0.386, 0.668, 0.1, 'Resting cattle', 'The herd lies and stands in a compact, peaceful group.'),
    sp(0.651, 0.805, 0.05, 'Sleeping herder', 'A boy dozes on the grass beside his watchful dog.'),
    sp(0.814, 0.6, 0.07, 'Riverside house', 'Buildings and small figures line the far edge of the water.'),
], ['Metropolitan Museum of Art: Landscape with Cattle', 'https://www.metmuseum.org/art/collection/search/437760'])
A('MET437768', 'Portrait of a Man', 'A bearded man in dark dress stands with a gloved hand and sword at his side.\nLambert Sustris, born in Amsterdam, moved to Italy and worked in the circle of Titian in Venice. The restrained colour, confident stance and glimpse of landscape reflect the Venetian style of aristocratic portraiture. The dark setting draws attention to his face.', [
    sp(0.500, 0.179, 0.07, 'Face', 'A sideways glance and trimmed beard give him a shrewd air.'),
    sp(0.327, 0.879, 0.06, 'Pointing hand', 'The bare fingers hang elegantly at the lower edge. The ring finger curls.'),
    sp(0.701, 0.761, 0.06, 'Sword hilt', 'A gloved hand rests near the weapon, a sign of rank.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437768'])
A('MET437079', 'Landscape with a Plowed Field and a Village', 'Ploughed fields stretch toward a village and large house under a heavy grey sky.\nGeorges Michel painted the open country around Paris, especially the heights of Montmartre, and is seen as a forerunner of the Barbizon painters. Small figures are dwarfed by the sweeping clouds. The bare land catches a band of light.', [
    sp(0.737, 0.684, 0.06, 'Village and house', 'A large building stands among trees at the right. It breaks the flat horizon.'),
    sp(0.523, 0.891, 0.05, 'Figures', 'Tiny people pause in the shadowed foreground. They give a sense of scale.'),
    sp(0.351, 0.270, 0.12, 'Stormy sky', 'Thick, restless clouds fill more than half of the picture.'),
], ['Metropolitan Museum of Art: Landscape with a Plowed Field and a Village', 'https://www.metmuseum.org/art/collection/search/437079'])
A('MET846945', 'Joanna de Silva', 'A woman from Bengal in a white shawl and gold necklaces sits against a blue sky.\nWilliam Wood, better known for miniatures, painted this in 1792. The inscription records that she was the faithful nurse to the children of an English officer, a rare named likeness of a woman in her position.', [
    sp(0.456, 0.349, 0.07, 'Face', 'She looks up and away with a calm, dignified expression.'),
    sp(0.443, 0.175, 0.05, 'Hair ornaments', 'Round jewels are set along her neatly dressed hair. They glint silver.'),
    sp(0.830, 0.067, 0.06, 'Inscription', 'Lettering in the corner gives her name and role. It honours her service.'),
], ['Metropolitan Museum of Art: Joanna de Silva', 'https://www.metmuseum.org/art/collection/search/846945'])
A('MET436821', 'Girl Building a House of Cards', 'A girl in a white dress and lace cap pauses while building with playing cards.\nThomas Frye, born in Ireland, was a painter, printmaker and founder of an early London porcelain works. The card house was a familiar symbol of how fragile childhood pastimes and fortunes can be. Her pose is relaxed yet attentive.', [
    sp(0.595, 0.289, 0.07, 'Bright face', 'She looks out with a confident little smile. She seems pleased.'),
    sp(0.331, 0.657, 0.06, 'Card house', 'Cards are carefully balanced to form walls and a roof.'),
    sp(0.075, 0.72, 0.05, 'Loose card', 'A card waits on the table for its turn. Its red pip stands out.'),
], ['Metropolitan Museum of Art: Girl Building a House of Cards', 'https://www.metmuseum.org/art/collection/search/436821'])
A('MET436829', 'Hugo van der Goes Making a Portrait of Mary of Burgundy', 'A painter in a red cap sketches a duchess and child in a panelled hall.\nWilhelm Koller, a Viennese painter, imagined this meeting between the great fifteenth-century Flemish artist and his noble sitter. Carved benches, tapestry-like walls and period costume recreate a romantic vision of the Burgundian court. The child in her lap seems ready to wriggle away.', [
    sp(0.730, 0.324, 0.05, 'Painter', 'He sits with his board, looking intently at his sitters.'),
    sp(0.369, 0.433, 0.06, 'Duchess', 'Mary sits in a violet gown with a child on her lap.'),
    sp(0.136, 0.866, 0.05, 'Dog', 'A small hound waits quietly on the tiled floor. It sits and watches.'),
], ['Metropolitan Museum of Art: Hugo van der Goes Making a Portrait of Mary of Burgundy', 'https://www.metmuseum.org/art/collection/search/436829'])
A('MET436849', 'The Village of La Celle-sous-Moret', 'A riverside village with a square church tower is mirrored in still water.\nEugène Lavieille was a pupil of Corot and painted often around the forest of Fontainebleau. A broad sky of broken cloud and the quiet reflections give this ordinary French village a fresh, open-air feeling. Reeds fringe the near bank.', [
    sp(0.58, 0.528, 0.06, 'Church tower', 'The square tower rises above the clustered roofs. It anchors the view.'),
    sp(0.559, 0.886, 0.07, 'Reflections', 'The houses reappear softly in the smooth water. The surface is very calm.'),
    sp(0.631, 0.205, 0.12, 'Cloudy sky', 'Loose strokes describe clouds drifting across patches of blue. They promise changing weather.'),
], ['Metropolitan Museum of Art: The Village of La Celle-sous-Moret', 'https://www.metmuseum.org/art/collection/search/436849'])
A('MET904366', 'A Woman Seated on a Balustrade', 'A woman in a white high-waisted gown sits on a terrace, holding a flower.\nMarie Denise Villers was a gifted pupil of the circle of Jacques-Louis David in Paris. Painted around 1801, the figure glows against a clear sky, with potted blooms, a climbing vine and a marble column around her.', [
    sp(0.449, 0.306, 0.06, 'Face', 'Loose auburn curls frame a direct and pensive look. Her eyes meet ours.'),
    sp(0.259, 0.740, 0.05, 'Flower', 'She holds a single bloom loosely in her lowered hand.'),
    sp(0.879, 0.414, 0.07, 'Column', 'The smooth marble shaft balances the figure at the right.'),
], ['Metropolitan Museum of Art: A Woman Seated on a Balustrade', 'https://www.metmuseum.org/art/collection/search/904366'])

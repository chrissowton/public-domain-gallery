# Batch 187: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435873', 'Gustave Boyer (born 1840) in a Straw Hat', 'A man with heavy dark whiskers and a broad yellow straw hat looks sideways at the viewer.\nBoyer was a friend of Cézanne from Provence. The early portrait is built with thick paint and strong contrasts, the bright hat and warm face standing out vigorously against a dark coat and a cool blue-grey wall behind.', [
    sp(0.377, 0.207, 0.1, 'Straw hat', 'Its wide yellow brim is painted in broad strokes and catches the light.'),
    sp(0.527, 0.367, 0.08, 'Sidelong gaze', 'Dark eyes turn toward the viewer with a wary and searching expression.'),
], ['Metropolitan Museum of Art: Gustave Boyer (born 1840) in a Straw Hat', 'https://www.metmuseum.org/art/collection/search/435873'])
A('MET435961', 'Toussaint Lemaistre (1807/8–1888)', "A young man in a black coat sits upright in a wooden armchair against a warm brown wall.\nCorot painted friends and acquaintances with simple honesty. Lemaistre was a young architect, and the smooth paint, clear light and quiet pose give the portrait a calm dignity. The painter's name and the date are written in the upper corner.", [
    sp(0.489, 0.282, 0.08, 'Face', 'Tousled hair and side whiskers frame a pale and attentive face.'),
    sp(0.348, 0.877, 0.06, 'Resting hand', 'His long fingers lie relaxed across his knee, beside the chair arm.'),
], ['Metropolitan Museum of Art: Toussaint Lemaistre (1807/8–1888)', 'https://www.metmuseum.org/art/collection/search/435961'])
A('MET435968', 'The Environs of Paris', 'A country road leads between green banks and dark trees toward a distant view of the city.\nCorot painted the landscape around Paris many times. A woman walks alone on the track, and the wide pale sky contrasts with the dense mass of foliage at the right, giving a sense of fresh air and quiet at the edge of town.', [
    sp(0.382, 0.824, 0.06, 'Walking woman', 'A small figure in a white cap makes her way along the road.'),
    sp(0.753, 0.275, 0.12, 'Dark foliage', 'A heavy crown of leaves fills the upper right and frames the view.'),
], ['Metropolitan Museum of Art: The Environs of Paris', 'https://www.metmuseum.org/art/collection/search/435968'])
A('MET435971', 'Girl Weaving a Garland', 'A young woman in a rose-coloured waistcoat kneels on the ground, twisting flowers and leaves into a wreath.\nCorot painted many single figures in his later years. The soft, loosely brushed woodland and muted colours make the moment feel dreamlike, more an evocation of youth and quiet occupation than a portrait.', [
    sp(0.486, 0.272, 0.07, 'Lowered head', 'Her face is tilted down in concentration under a simple headband.'),
    sp(0.388, 0.647, 0.07, 'Garland', 'Her hands gather sprigs into a circle of leaves and small blooms.'),
], ['Metropolitan Museum of Art: Girl Weaving a Garland', 'https://www.metmuseum.org/art/collection/search/435971'])
A('MET435978', 'The Muse: History', 'A young woman crowned with a leafy wreath leans on a ledge, holding a rolled manuscript.\nCorot gives the ancient muse of history the features of a studio model. Her downcast gaze and simple pale dress create a thoughtful mood, while the thinly painted background of rocks and sky adds a sense of distance and memory.', [
    sp(0.475, 0.219, 0.08, 'Wreath', 'A circlet of leaves marks her out as a figure from classical myth.'),
    sp(0.289, 0.805, 0.07, 'Scroll', 'The rolled pages in her lowered hand stand for the record of the past.'),
], ['Metropolitan Museum of Art: The Muse: History', 'https://www.metmuseum.org/art/collection/search/435978'])
A('MET435979', 'A Pond in Picardy', "Pollarded willows stand around a still pond under a soft sky, while a woman bends to gather plants.\nCorot's mature landscapes are admired for their silvery tones. Feathery strokes blur the leaves into the air, and the reflections and distant red roofs add gentle accents to a scene of rural calm.", [
    sp(0.716, 0.824, 0.06, 'Gathering woman', "She stoops at the water's edge, a small dark shape among the reeds."),
    sp(0.442, 0.415, 0.1, 'Willows', 'Thick trunks sprout slender branches that shimmer in grey and green.'),
], ['Metropolitan Museum of Art: A Pond in Picardy', 'https://www.metmuseum.org/art/collection/search/435979'])
A('MET435981', 'Reverie', 'A young woman in an embroidered peasant costume rests her head on her hand, holding a closed book.\nCorot kept costumes brought from Italy and elsewhere for his models. Lost in thought beside a stone ledge, she embodies a quiet inwardness that the painter returned to often in his later figure pictures.', [
    sp(0.520, 0.206, 0.08, 'Thoughtful face', 'Her eyes drift downward under a bright orange and red headdress.'),
    sp(0.333, 0.915, 0.06, 'Closed book', 'She holds the volume loosely, as though she has stopped reading.'),
], ['Metropolitan Museum of Art: Reverie', 'https://www.metmuseum.org/art/collection/search/435981'])
A('MET435983', 'River with a Distant Tower', 'A broad river flows past wooded banks toward a square tower on the horizon, under drifting clouds.\nCorot painted this in the mid 1860s. A boatman and a small group on the shore give life to the foreground, while tall slender trees frame the view and the soft grey light binds land, water and sky.', [
    sp(0.146, 0.776, 0.07, 'Figures on the shore', 'Women and a child pause together near the foot of the tall trees.'),
    sp(0.706, 0.753, 0.06, 'Boatman', 'A small boat glides in to the bank with its single rower.'),
], ['Metropolitan Museum of Art: River with a Distant Tower', 'https://www.metmuseum.org/art/collection/search/435983'])
A('MET435990', "A Woman Gathering Faggots at Ville-d'Avray", "A woman stoops to collect firewood among slender birches, with white houses on the far side of a pond.\nCorot's family had a house at Ville-d'Avray, and he painted its woods and water for decades. The screen of thin trunks and scattered leaves gives the familiar place a delicate, airy beauty.", [
    sp(0.400, 0.860, 0.07, 'Gatherer', 'Bent over her bundle of sticks, she is almost part of the undergrowth.'),
    sp(0.570, 0.510, 0.06, 'White house', 'A pale building on the hillside catches the eye through the branches.'),
], ["Metropolitan Museum of Art: A Woman Gathering Faggots at Ville-d'Avray", 'https://www.metmuseum.org/art/collection/search/435990'])
A('MET436011', 'The Deer', 'Deer rest among the trees beneath snow-covered rocks in a winter forest.\nCourbet was a keen hunter who knew the woods of eastern France well. He used thick white paint for the snow on ferns and boulders, setting it against warm browns, so that the animals seem sheltered and almost hidden from view.', [
    sp(0.480, 0.740, 0.06, 'Deer', 'The animals stand and lie quietly in the hollow between the rocks.'),
    sp(0.718, 0.249, 0.12, 'Snowy rock', 'Heaped snow caps the great boulder that overhangs their resting place.'),
], ['Metropolitan Museum of Art: The Deer', 'https://www.metmuseum.org/art/collection/search/436011'])
A('MET436012', 'The Fishing Boat', 'A fishing boat lies stranded on a stony beach, its sail hanging loose from the tilted mast.\nCourbet painted this on the Normandy coast. The careful drawing of the vessel and rocks, the pale green sea and the rosy evening sky combine to give the quiet scene a clear and solid presence.', [
    sp(0.625, 0.574, 0.11, 'Beached boat', 'The dark hull leans on the shore with rigging and canvas draped over it.'),
    sp(0.219, 0.693, 0.07, 'Rock', 'A dark weed-covered boulder balances the boat on the other side.'),
], ['Metropolitan Museum of Art: The Fishing Boat', 'https://www.metmuseum.org/art/collection/search/436012'])
A('MET436013', 'The Hidden Brook', 'A small stream runs over stones in a secluded gorge closed in by tall rocks and dense greenery.\nCourbet returned in memory and paint to the valleys around his home town of Ornans. Deep greens and dark shadows enclose the spot, with only a small patch of bright sky showing above the cliffs.', [
    sp(0.305, 0.665, 0.09, 'Brook', 'The shallow water glints as it winds across the bed of stones.'),
    sp(0.732, 0.377, 0.1, 'Tall rock', 'A sheer mossy face rises at the right and shuts in the view.'),
], ['Metropolitan Museum of Art: The Hidden Brook', 'https://www.metmuseum.org/art/collection/search/436013'])
A('MET436017', 'Monsieur Suisse', 'An elderly man with wild grey hair and small spectacles leans forward out of the shadows.\nSuisse was a former model who ran a well known studio in Paris where artists, Courbet among them, could draw for a small fee. The strong light and frank observation make him a memorable presence.', [
    sp(0.464, 0.322, 0.09, 'Spectacles', 'Small round glasses sit low on his nose beneath heavy brows.'),
    sp(0.439, 0.144, 0.1, 'Grey hair', 'A thick unruly mane is picked out with quick, broad strokes.'),
], ['Metropolitan Museum of Art: Monsieur Suisse', 'https://www.metmuseum.org/art/collection/search/436017'])
A('MET436120', 'The Old Italian Woman', 'An old woman wrapped in a golden shawl sits with clasped hands before a bright southern sky.\nDegas painted this as a young artist studying in Italy. The sitter is shown with sober dignity, and the careful drawing, pale skirt and large jug reflect his study of the old masters.', [
    sp(0.462, 0.171, 0.07, 'Lined face', 'Her tired, steady eyes look out from beneath the folds of the shawl.'),
    sp(0.908, 0.632, 0.07, 'Water jug', 'The large pale vessel rests on the ledge beside her chair.'),
], ['Metropolitan Museum of Art: The Old Italian Woman', 'https://www.metmuseum.org/art/collection/search/436120'])
A('MET436179', 'Madame Henri François Riesener (Félicité Longrois, 1786–1847)', 'A woman in a frilled white cap and dark dress looks directly out from a deep brown ground.\nMadame Riesener was an aunt of Delacroix, who was fond of her. The sparkling lace and striped scarf are painted with lively touches, and her shrewd, friendly expression shows real affection between painter and sitter.', [
    sp(0.516, 0.390, 0.08, 'Face', 'Dark curls and bright eyes give her an alert and kindly air.'),
    sp(0.539, 0.172, 0.09, 'Lace cap', 'The elaborate white frills form a crown around her head.'),
], ['Metropolitan Museum of Art: Madame Henri François Riesener (Félicité Longrois, 1786–1847)', 'https://www.metmuseum.org/art/collection/search/436179'])
A('MET436295', 'Portrait of a Woman', "A woman in a black dress sits with folded hands before a plain grey wall.\nFantin-Latour, known today for flower pieces, was also a sober and penetrating portraitist. He limits the colour to black, grey and flesh tones, so that the sitter's tired, thoughtful face and quiet hands carry all the feeling.", [
    sp(0.511, 0.270, 0.08, 'Face', 'A pale, serious face with auburn hair meets the viewer quietly.'),
    sp(0.339, 0.748, 0.07, 'Folded hands', 'Her hands rest together, with a gold bracelet at the wrist.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436295'])
A('MET436582', 'Head of a Young Woman', 'A young woman draped in a sheer grey veil raises her eyes, her lips slightly parted.\nGreuze made many such expressive heads, studies of feeling that were popular with collectors. The soft veil, loose curls and gleaming white sleeve show his skill, while the upward gaze suggests longing or appeal.', [
    sp(0.570, 0.360, 0.08, 'Upward gaze', 'Her large moist eyes turn away toward something above and beyond.'),
    sp(0.269, 0.903, 0.08, 'Veil knot', 'The gauzy fabric is tied loosely and spills over her dress.'),
], ['Metropolitan Museum of Art: Head of a Young Woman', 'https://www.metmuseum.org/art/collection/search/436582'])
A('MET436587', 'Jean Jacques Caffiéri (1725–1792)', 'A man in a powdered wig, dark coat and golden waistcoat looks up with a faint smile.\nCaffiéri was a successful sculptor at the French court and a friend of the artist. Greuze shows him within an oval, alert and confident, the lace at his throat painted with a light, quick touch.', [
    sp(0.509, 0.390, 0.08, 'Face', 'His raised eyes and slight smile suggest a lively, imaginative mind.'),
    sp(0.504, 0.772, 0.08, 'Lace jabot', 'Delicate white lace falls over the embroidered gold waistcoat. It catches the light.'),
], ['Metropolitan Museum of Art: Jean Jacques Caffiéri (1725–1792)', 'https://www.metmuseum.org/art/collection/search/436587'])
A('MET436628', 'Barbara Claes (died 1663, called “Malle Babbe”)', 'A laughing woman in a white cap turns her head, with an owl perched on her shoulder.\nThe subject was a known figure in Haarlem. This picture comes from the workshop of Frans Hals and follows his bold manner, with slashing strokes that capture a sudden, boisterous movement and a wide grin.', [
    sp(0.437, 0.432, 0.09, 'Laughing face', 'Her open mouth and creased cheeks are caught in mid expression.'),
    sp(0.159, 0.263, 0.07, 'Owl', 'The bird sits behind her shoulder, linked with foolishness and drink.'),
], ['Metropolitan Museum of Art: Barbara Claes (died 1663, called “Malle Babbe”)', 'https://www.metmuseum.org/art/collection/search/436628'])
A('MET436669', 'Lady Rich (Elizabeth Jenks, died 1558)', 'A woman in a black gown and angular hood sits with her arms folded before a dark ground.\nPainted in the workshop of Holbein, the portrait shows the wife of a powerful Tudor official. The crisp white edges of the headdress and collar and the large gold medallion stand out with great clarity.', [
    sp(0.464, 0.261, 0.08, 'Face', 'Her steady sideways gaze is modelled with cool, even precision.'),
    sp(0.349, 0.751, 0.07, 'Medallion', 'A round golden jewel hangs at the front of her dark gown.'),
], ['Metropolitan Museum of Art: Lady Rich (Elizabeth Jenks, died 1558)', 'https://www.metmuseum.org/art/collection/search/436669'])
A('MET436704', 'Edmond Cavé (1794–1852)', "A man with dark hair and a white cravat is shown in a lively study against a greenish ground.\nIngres gave this portrait to the sitter's wife, as the inscription records. The head is highly finished, while coat and background are only brushed in, showing how the artist built up a likeness.", [
    sp(0.369, 0.418, 0.09, 'Face', 'Firm modelling defines the long nose, clear eyes and faint smile.'),
    sp(0.723, 0.920, 0.06, 'Inscription', "The painter's dedication and the date are written at the lower right."),
], ['Metropolitan Museum of Art: Edmond Cavé (1794–1852)', 'https://www.metmuseum.org/art/collection/search/436704'])
A('MET436707', 'Madame Edmond Cavé (Marie-Elisabeth Blavot, ca. 1806–1883)', 'A young woman is seen in profile with her eyes lowered and fair hair coiled high.\nIngres was celebrated for the purity of his line. Against a pale ground, the smooth neck and face are completed with great delicacy, while the dress is barely sketched, giving the small work an intimate charm.', [
    sp(0.662, 0.426, 0.08, 'Profile', 'The lowered eyelid and soft smile give her a gentle, reflective air.'),
    sp(0.345, 0.217, 0.09, 'Coiled hair', 'Golden braids are wound neatly at the back of the head.'),
], ['Metropolitan Museum of Art: Madame Edmond Cavé (Marie-Elisabeth Blavot, ca. 1806–1883)', 'https://www.metmuseum.org/art/collection/search/436707'])
A('MET436820', 'Serena Pulitzer Lederer (1867–1943)', 'A tall woman in a flowing white gown stands against a pale, hazy ground, her dark hair the strongest accent.\nKlimt painted this leading patron of Viennese modern art in 1899. The nearly all-white harmony makes the figure seem to float, while the face alone is precisely painted. The sitter and the painter remained closely connected for years.', [
    sp(0.551, 0.141, 0.06, 'Face and hair', 'Dark eyes and a cloud of black hair crown the pale figure.'),
    sp(0.404, 0.765, 0.09, 'White gown', 'Fine vertical strokes suggest layers of sheer, trailing fabric. It reaches the floor.'),
], ['Metropolitan Museum of Art: Serena Pulitzer Lederer (1867–1943)', 'https://www.metmuseum.org/art/collection/search/436820'])
A('MET436823', 'Charles Beauclerk (1670–1726), Duke of St. Albans', 'A young nobleman in a green coat and sweeping red cloak rests one hand on a stone ledge.\nThe sitter was a son of Charles II and the actress Nell Gwyn. Kneller, the leading court painter in England, gives him an easy, elegant pose, with a column and landscape to suggest rank.', [
    sp(0.517, 0.225, 0.07, 'Face', 'A full curled wig frames a youthful face with a cool expression.'),
    sp(0.55, 0.71, 0.1, 'Red cloak', 'Bright folds of drapery wrap around his waist and arm.'),
], ['Metropolitan Museum of Art: Charles Beauclerk (1670–1726), Duke of St. Albans', 'https://www.metmuseum.org/art/collection/search/436823'])
A('MET436824', 'Lady Mary Berkeley', 'A young woman in an olive gown with a rose-coloured wrap looks out from a painted oval.\nKneller painted large numbers of fashionable English sitters. The high arranged hair and long neck follow the taste of the years around 1700, and the warm brown setting keeps attention on the pale face.', [
    sp(0.51, 0.282, 0.08, 'Face', 'Her level gaze and small mouth give a poised, reserved impression.'),
    sp(0.481, 0.595, 0.08, 'Lace neckline', 'A frill of white edges the low neckline of the soft gown.'),
], ['Metropolitan Museum of Art: Lady Mary Berkeley', 'https://www.metmuseum.org/art/collection/search/436824'])
A('MET436929', 'Abraham Dismissing Hagar and Ishmael', 'An old man in a red robe gestures from the doorstep as a weeping woman and a boy prepare to leave.\nThe story comes from the Book of Genesis. Maes, a pupil of Rembrandt, painted this early work with warm light and restrained gestures, so that the sorrow of the parting is felt quietly.', [
    sp(0.449, 0.314, 0.07, 'Abraham', 'The bearded patriarch points the way with an outstretched hand.'),
    sp(0.632, 0.376, 0.06, 'Hagar', 'Her bowed head under a broad red hat shows her grief.'),
], ['Metropolitan Museum of Art: Abraham Dismissing Hagar and Ishmael', 'https://www.metmuseum.org/art/collection/search/436929'])
A('MET436933', 'Portrait of a Woman', 'An older woman in black with a broad white collar sits holding a fan in her gloved hands.\nMaes turned from scenes of daily life to portraiture and became very successful. The plain, solid figure is set against a heavy curtain and a glimpse of evening sky, combining sobriety with a touch of grandeur.', [
    sp(0.501, 0.271, 0.08, 'Face', 'She regards the viewer with a composed and somewhat shrewd expression.'),
    sp(0.514, 0.637, 0.08, 'Gloved hands', 'Pale gloves and a closed fan form a bright accent on black.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436933'])
A('MET436951', 'Fishing', 'Men fish from a boat on a winding river while an elegant couple in old-fashioned dress stands on the bank.\nManet borrowed from Carracci and Rubens to compose this scene. The couple are thought to represent the painter and Suzanne Leenhoff, and a rainbow arches over the far meadows. The mild light unites the figures with the landscape.', [
    sp(0.822, 0.694, 0.07, 'Couple', 'A man and woman in seventeenth-century costume stand at the lower right.'),
    sp(0.307, 0.162, 0.08, 'Rainbow', 'A faint bow of colour curves through the cloudy sky.'),
], ['Metropolitan Museum of Art: Fishing', 'https://www.metmuseum.org/art/collection/search/436951'])
A('MET436956', 'Jean-Baptiste Faure (1830–1914)', "A bearded man in a light jacket is sketched with bold, fluid strokes against a warm brown ground.\nFaure was a celebrated opera baritone and an important collector of Manet's work. This late study concentrates on the head, leaving the clothing and background free, with a remarkably direct effect. The sketch remained unfinished.", [
    sp(0.485, 0.344, 0.09, 'Face', 'Half-closed eyes and a high forehead give him a self-possessed air.'),
    sp(0.372, 0.755, 0.09, 'Loose brushwork', 'The jacket is laid in with a few broad, confident strokes.'),
], ['Metropolitan Museum of Art: Jean-Baptiste Faure (1830–1914)', 'https://www.metmuseum.org/art/collection/search/436956'])
A('MET437356', 'Alexander Maconochie (1777–1861) of Meadowbank', 'A balding man with side whiskers, dressed in a dark coat, emerges from a brown ground.\nMaconochie was a Scottish lawyer who later became a judge. Raeburn places the light squarely on the forehead and white neckcloth, using broad and economical strokes that give the head a strong presence. The plain setting adds gravity.', [
    sp(0.487, 0.344, 0.09, 'Face', 'A calm, direct look is modelled with soft light and shadow.'),
    sp(0.475, 0.511, 0.07, 'Neckcloth', 'A touch of white at the throat brightens the dark costume.'),
], ['Metropolitan Museum of Art: Alexander Maconochie (1777–1861) of Meadowbank', 'https://www.metmuseum.org/art/collection/search/437356'])
A('MET437357', 'James Johnston of Straiton (died 1841)', 'A white-haired man sits at a table in a red chair, turning the pages of a large book.\nRaeburn shows this Scottish gentleman as if interrupted in his reading. The ruddy face, white waistcoat and hands stand out boldly, with the vigorous handling for which the painter was admired. A red chair adds warmth.', [
    sp(0.581, 0.334, 0.08, 'Face', 'Strong colour in the cheeks and a steady gaze animate the sitter.'),
    sp(0.378, 0.783, 0.09, 'Open book', 'His fingers rest on the pages of a volume on the table.'),
], ['Metropolitan Museum of Art: James Johnston of Straiton (died 1841)', 'https://www.metmuseum.org/art/collection/search/437357'])
A('MET437361', 'Mrs. Richard Alexander Oswald (Louisa Johnston, born about 1760, died 1797)', 'A woman in a white dress with an orange sash sits under a tree, holding sheets of music or drawings.\nRaeburn sets her in an evening landscape with rich warm tones. Her lowered eyes are unusual in a formal portrait and lend the picture a mood of private thought and quiet melancholy.', [
    sp(0.42, 0.292, 0.08, 'Downcast face', 'Her eyes are lowered beneath powdered hair bound with a white band.'),
    sp(0.765, 0.626, 0.08, 'Pages', 'A bundle of large sheets rests loosely across her lap.'),
], ['Metropolitan Museum of Art: Mrs. Richard Alexander Oswald (Louisa Johnston, born about 1760, died 1797)', 'https://www.metmuseum.org/art/collection/search/437361'])
A('MET437363', 'William Forsyth (1749–1814)', 'A man with grey hair and a ruddy face wears a dark coat and pale neckcloth.\nRaeburn worked in Edinburgh, where he portrayed many professional men and their families. Lit from above against a warm brown ground, the head has a solid, sculpted quality and a frank expression. Little detail distracts from the face.', [
    sp(0.481, 0.334, 0.09, 'Face', 'Rosy, weathered features are built up with firm square strokes.'),
    sp(0.463, 0.626, 0.07, 'Cravat', 'The pale linen forms a bright wedge above the dark coat.'),
], ['Metropolitan Museum of Art: William Forsyth (1749–1814)', 'https://www.metmuseum.org/art/collection/search/437363'])
A('MET437365', 'William Robertson (1753–1835), Lord Robertson', 'A judge in a white wig and crimson robes sits in an armchair, facing the viewer.\nRobertson was a member of the Scottish bench. Raeburn makes the most of the rich red gown with its crosses of darker ribbon, while keeping the shrewd face the focus of the composition. The dark background heightens the colour.', [
    sp(0.438, 0.303, 0.08, 'Face and wig', 'Keen dark eyes look out from beneath the formal curled wig.'),
    sp(0.306, 0.689, 0.11, 'Judicial robe', 'Broad folds of crimson cloth convey the authority of his office.'),
], ['Metropolitan Museum of Art: William Robertson (1753–1835), Lord Robertson', 'https://www.metmuseum.org/art/collection/search/437365'])
A('MET437443', 'Thomas (1740–1825) and Martha Neate (1741–after 1795) with His Tutor, Thomas Needham', 'A boy and girl pose with a woolly lamb while their tutor stands beside them holding a book.\nThis is an early work by Reynolds, painted before he went to Italy. The red curtain, open sky and careful satins arrange the three figures into a formal yet friendly group. The animal adds charm.', [
    sp(0.791, 0.159, 0.07, 'Tutor', 'The young man turns to face the viewer, one foot raised on a step.'),
    sp(0.498, 0.84, 0.09, 'Lamb', 'The fleecy animal stands in front, a sign of childhood innocence.'),
], ['Metropolitan Museum of Art: Thomas (1740–1825) and Martha Neate (1741–after 1795) with His Tutor, Thomas Needham', 'https://www.metmuseum.org/art/collection/search/437443'])
A('MET437448', 'Georgiana Augusta Frederica Elliott (1782–1813), Later Lady Charles Bentinck', 'A small child in a white dress and a cap with a pink bow sits with clasped hands.\nReynolds was especially good with young sitters. The dark tree behind sets off her bright clothes and rosy face, and her wide, serious eyes give the portrait a direct and tender appeal.', [
    sp(0.438, 0.344, 0.09, 'Face', 'Large dark eyes gaze out from under the frilled white cap.'),
    sp(0.476, 0.803, 0.07, 'Clasped hands', 'Her little fingers are laced together patiently in her lap.'),
], ['Metropolitan Museum of Art: Georgiana Augusta Frederica Elliott (1782–1813), Later Lady Charles Bentinck', 'https://www.metmuseum.org/art/collection/search/437448'])
A('MET437450', 'Mrs. Lewis Thomas Watson (Mary Elizabeth Milles, 1767–1818)', "A young woman in white wearing an enormous black hat sits on a garden bench.\nPainted near the end of Reynolds's career, the picture delights in the fashion of the day. The towering hat, black shawl and frothy white gown make a striking pattern against a stormy evening sky. The garden setting feels airy.", [
    sp(0.51, 0.282, 0.07, 'Face', 'Her composed face peers out below the brim of the great hat.'),
    sp(0.523, 0.115, 0.09, 'Black hat', 'Ribbons and gauze rise high above her powdered curls. It casts a little shade.'),
], ['Metropolitan Museum of Art: Mrs. Lewis Thomas Watson (Mary Elizabeth Milles, 1767–1818)', 'https://www.metmuseum.org/art/collection/search/437450'])
A('MET437451', 'John Barker (1707–1787)', "A stout man in a red velvet suit and white wig sits at a table covered with a patterned cloth.\nBarker was a merchant connected with London's docks and hospitals. Reynolds shows him with plans before him and a classical column behind, presenting a man of business as a figure of consequence.", [
    sp(0.552, 0.292, 0.07, 'Face', 'His ruddy, confident face is framed by a full curled wig.'),
    sp(0.239, 0.563, 0.07, 'Papers', 'His hand rests on a sheet of plans spread across the table.'),
], ['Metropolitan Museum of Art: John Barker (1707–1787)', 'https://www.metmuseum.org/art/collection/search/437451'])
A('MET437453', 'Portrait of a Woman', 'A woman in a blue ermine-edged robe turns her head to look to one side.\nReynolds used some pigments that have faded with time, which may explain the very pale complexion seen today. The flowing drapery and graceful hand still show the elegance that made him the leading portrait painter in London.', [
    sp(0.53, 0.282, 0.08, 'Pale face', 'The red tones of the cheeks appear to have largely faded away.'),
    sp(0.475, 0.897, 0.06, 'Hand', 'Her long fingers rest lightly against the folds of the robe.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437453'])
A('MET437454', 'Mrs. George Baldwin (Jane Maltass, 1763–1839)', 'A woman in a tall pink turban, fur-edged coat and striped silk sits in profile on a red sofa.\nBorn in Smyrna, Jane Baldwin was admired in London for wearing Greek and Turkish dress. This version from the workshop of Reynolds revels in the colourful costume and her graceful pose.', [
    sp(0.477, 0.431, 0.08, 'Profile', 'Her lowered gaze and dark curls are seen from the side.'),
    sp(0.518, 0.209, 0.09, 'Turban', 'A high wrapped headdress is finished with a cluster of flowers.'),
], ['Metropolitan Museum of Art: Mrs. George Baldwin (Jane Maltass, 1763–1839)', 'https://www.metmuseum.org/art/collection/search/437454'])
A('MET437498', 'Portrait of a Woman, Said to Be Emily Bertie Pott (died 1782)', "A young woman with piled auburn hair looks aside, her hands loosely joined before her.\nRomney was the great rival of Reynolds in fashionable London. Clear outlines, a simple white wrap and a plain brown ground give the portrait a calm, classical elegance, though the sitter's identity is traditional. The colour is restrained.", [
    sp(0.469, 0.292, 0.08, 'Face in three-quarter view', 'Her clear features and distant gaze suggest quiet self-containment. Her expression is calm.'),
    sp(0.337, 0.937, 0.07, 'Joined hands', 'Her fingers meet gently at the lower edge of the picture.'),
], ['Metropolitan Museum of Art: Portrait of a Woman, Said to Be Emily Bertie Pott (died 1782)', 'https://www.metmuseum.org/art/collection/search/437498'])
A('MET437499', 'Portrait of a Man', 'A young man in a powdered wig and dark coat with gold buttons turns his head to the right.\nRomney worked quickly and with great assurance. The bright face and white neckcloth stand out against a dim cloudy sky, and the unnamed sitter has an air of youthful confidence. The paint is applied thinly.', [
    sp(0.506, 0.313, 0.09, 'Face', 'Fresh colour and a firm mouth give the sitter a lively presence.'),
    sp(0.476, 0.522, 0.08, 'Neckcloth', 'Crisp white linen is painted with a few decisive strokes.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437499'])
A('MET437502', 'Mrs. Charles Frederick (Martha Rigden, died 1794)', 'A woman in an orange gown sits with her arms folded on a ledge and looks calmly forward.\nRomney gives the sitter a simple, balanced pose. The warm russet silk and high coiled hair glow against the dark ground, showing his gift for broad areas of rich colour. Nothing distracts from the figure.', [
    sp(0.572, 0.261, 0.08, 'Face', 'A serene expression and faint smile meet the viewer directly.'),
    sp(0.59, 0.866, 0.09, 'Folded arms', 'Her arms rest easily on the ledge, forming a strong base.'),
], ['Metropolitan Museum of Art: Mrs. Charles Frederick (Martha Rigden, died 1794)', 'https://www.metmuseum.org/art/collection/search/437502'])
A('MET437504', 'Self-Portrait', 'The white-haired painter turns over his shoulder to fix the viewer with a sharp, uneasy look.\nRomney painted this late in life, when he suffered from low spirits and declining health. The dark coat melts into the shadow, leaving the face as a vivid and searching record of himself. The handling is free.', [
    sp(0.5, 0.323, 0.09, 'Searching eyes', 'His intense gaze is that of a painter studying his own reflection.'),
    sp(0.475, 0.553, 0.07, 'Cravat', 'A loose white knot is the one bright note below the face.'),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/437504'])
A('MET437505', 'Admiral Sir Chaloner Ogle (1726–1816)', "A naval officer in a blue coat trimmed with gold braid stands half turned to the viewer.\nRomney portrayed many officers of the British navy. The admiral's lean face and powdered hair are sharply lit against a smoky background, giving him an alert and resolute bearing. The handling is brisk and confident.", [
    sp(0.536, 0.282, 0.08, 'Face', 'A keen sidelong look and firm lips suggest a man used to command.'),
    sp(0.455, 0.772, 0.09, 'Gold braid', 'Rich embroidery along the coat marks his senior rank. It glints brightly.'),
], ['Metropolitan Museum of Art: Admiral Sir Chaloner Ogle (1726–1816)', 'https://www.metmuseum.org/art/collection/search/437505'])
A('MET437516', 'An Old Chapel in a Valley', 'Tall pines, cottages and a small chapel stand on a slope above a wide green valley.\nThéodore Rousseau was a leader of the Barbizon painters, who worked directly from nature. The dark mass of trees at the left contrasts with the broad pale sky, giving the modest view a romantic grandeur.', [
    sp(0.157, 0.375, 0.1, 'Tall pines', 'Dark crowns tower over the buildings at the left of the view.'),
    sp(0.354, 0.685, 0.06, 'Chapel', 'A pale building with a steep roof nestles among the trees.'),
], ['Metropolitan Museum of Art: An Old Chapel in a Valley', 'https://www.metmuseum.org/art/collection/search/437516'])
A('MET437518', 'A River in a Meadow', 'A winding stream and path cross a meadow dotted with cattle beneath clumps of leafy trees.\nRousseau studied the structure of trees with unusual care. Warm browns and olive greens, under a sky of broken cloud, convey the settled calm of the French countryside near the end of summer. The mood is peaceful.', [
    sp(0.315, 0.435, 0.12, 'Oak trees', 'Dense rounded crowns form the heart of the composition. Sunlight touches their leaves.'),
    sp(0.195, 0.700, 0.05, 'Cattle', 'Small animals graze in the shade at the left of the meadow.'),
], ['Metropolitan Museum of Art: A River in a Meadow', 'https://www.metmuseum.org/art/collection/search/437518'])
A('MET437519', 'A River Landscape', 'A flat plain with a quiet pool, scattered trees and a single boat lies under a heavy grey sky.\nRousseau often chose unpretentious places. The low horizon gives the weather great importance, and a tall poplar rises as the only strong upright in a wide, still and lonely expanse. The handling is quiet.', [
    sp(0.784, 0.809, 0.05, 'Figure in a boat', 'A small dark shape sits alone on the calm water.'),
    sp(0.525, 0.49, 0.07, 'Tall poplar', 'The slender tree breaks the long line of the horizon.'),
], ['Metropolitan Museum of Art: A River Landscape', 'https://www.metmuseum.org/art/collection/search/437519'])
A('MET437530', 'Portrait of a Man, Possibly an Architect or Geographer', 'A bearded young man in a stiff white ruff holds a pair of dividers and a small gold case.\nThis is one of the earliest dated works by Rubens, painted in Antwerp on copper. The sharp detail and inscribed age reflect his training, while the lively eyes already point to his later vigour.', [
    sp(0.5, 0.334, 0.08, 'Face', 'Clear blue eyes and a reddish beard are drawn with fine precision.'),
    sp(0.742, 0.822, 0.07, 'Gold case', 'He holds up a small object, perhaps a watch or a compass.'),
], ['Metropolitan Museum of Art: Portrait of a Man, Possibly an Architect or Geographer', 'https://www.metmuseum.org/art/collection/search/437530'])
A('MET437540', 'Frans Francken I (1542–1616)', 'An elderly man with a grey beard and white collar lays one hand across his dark coat.\nFrancken was a respected painter in Antwerp and head of a family of artists. This likeness from the workshop of Rubens is strongly lit, with a searching warmth in the weathered face. The collar brightens the sombre dress.', [
    sp(0.494, 0.344, 0.08, 'Face', 'Deep-set eyes and a lined brow speak of age and experience.'),
    sp(0.522, 0.877, 0.07, 'Hand', 'His broad hand rests against the dark fabric of the coat.'),
], ['Metropolitan Museum of Art: Frans Francken I (1542–1616)', 'https://www.metmuseum.org/art/collection/search/437540'])
A('MET437545', 'Landscape with a Village in the Distance', 'A great oak stands above a sandy track, with a church spire rising far off across the fields.\nRuisdael painted this while still in his teens. The closely observed leaves and roots and the moving grey clouds already show the command of nature that made him famous. Small details reward close looking.', [
    sp(0.623, 0.347, 0.12, 'Oak', 'The spreading tree dominates the scene with its twisted limbs.'),
    sp(0.400, 0.600, 0.05, 'Church spire', 'A pointed tower marks the village on the low horizon.'),
], ['Metropolitan Museum of Art: Landscape with a Village in the Distance', 'https://www.metmuseum.org/art/collection/search/437545'])
A('MET437546', 'The Forest Stream', "Water tumbles over rocks between tall trees under a sky of heaped clouds.\nRuisdael never travelled to high mountains, yet he composed stirring wild scenery. A leaning oak, broken branches and dark pools give the forest a sense of age and of nature's restless force. The colours are deep and earthy.", [
    sp(0.642, 0.313, 0.11, 'Leaning oak', 'Its heavy crown and crooked trunk rise at the right of the stream.'),
    sp(0.385, 0.830, 0.08, 'Falling water', 'A small cascade foams white among the dark boulders. Spray rises below it.'),
], ['Metropolitan Museum of Art: The Forest Stream', 'https://www.metmuseum.org/art/collection/search/437546'])
A('MET437585', 'Market by the Seashore', 'Travellers and a rider gather on a sandy dune above the sea beneath dark, heavy clouds.\nSalomon van Ruysdael painted the everyday life of the Dutch coast. The warm ochre of the sand glows against the grey sky, and a distant sail shows where the fishing boats come ashore. The scene feels breezy.', [
    sp(0.529, 0.573, 0.08, 'Traders', 'A cluster of figures meets at the top of the dune.'),
    sp(0.136, 0.719, 0.06, 'Sail', "A small boat's brown sail stands out near the water at the left."),
], ['Metropolitan Museum of Art: Market by the Seashore', 'https://www.metmuseum.org/art/collection/search/437585'])
A('MET437587', 'Marine', 'Sailing boats cross a broad, calm waterway with a low town along the far shore.\nVan Ruysdael was a pioneer of this simple kind of river and sea view. The sky takes up most of the panel, and the dark water in the foreground sets off the pale light on the horizon.', [
    sp(0.261, 0.656, 0.09, 'Sailing boat', 'The largest vessel carries a tall sail and a flag over its crew.'),
    sp(0.560, 0.279, 0.13, 'Heaped cloud', 'Soft heaped cloud fills the upper sky and suggests a light breeze.'),
], ['Metropolitan Museum of Art: Marine', 'https://www.metmuseum.org/art/collection/search/437587'])
A('MET437589', 'Ferry near Gorinchem', 'A ferry crowded with passengers leaves a wooded bank, with the towers of a town across the river.\nSalomon van Ruysdael returned to ferry scenes many times. Leaning trees and a towering white cloud build a strong diagonal, while the glassy water reflects the warm light of the sky. It is an ordinary journey made grand.', [
    sp(0.305, 0.345, 0.1, 'Leaning trees', 'Their foliage rises on the bank and frames the left side.'),
    sp(0.549, 0.832, 0.07, 'Ferry', 'Passengers and animals are crowded onto the flat boat near the shore.'),
], ['Metropolitan Museum of Art: Ferry near Gorinchem', 'https://www.metmuseum.org/art/collection/search/437589'])
A('MET437590', 'View of the Town of Alkmaar', 'A great church and a windmill rise beyond a river where boats and a ferry pass.\nVan Ruysdael worked in Haarlem but often painted other Dutch towns. Here the skyline sits low beneath a vast cloudy sky, and the long reflections give the view a serene spaciousness. The mood is peaceful and clear.', [
    sp(0.436, 0.646, 0.07, 'Church', 'The long building with its steep roof dominates the town.'),
    sp(0.089, 0.613, 0.06, 'Windmill', 'Its sails stand against the sky at the far left.'),
], ['Metropolitan Museum of Art: View of the Town of Alkmaar', 'https://www.metmuseum.org/art/collection/search/437590'])
A('MET437591', 'Rustic Interior', 'In a dim barn a man handles barrels and pots, with vegetables, cloths and vessels heaped on the floor.\nRyckaert was an Antwerp painter of peasant interiors. The jumble of copper, earthenware and greens lets him show off his skill at textures, turning humble household goods into the true subject.', [
    sp(0.383, 0.531, 0.07, 'Man at work', 'A figure in a blue shirt bends over a wooden barrel.'),
    sp(0.672, 0.736, 0.12, 'Pots and pans', 'Gleaming metal and clay vessels are piled in the foreground.'),
], ['Metropolitan Museum of Art: Rustic Interior', 'https://www.metmuseum.org/art/collection/search/437591'])
A('MET437657', 'Landscape at Saint-Ouen', 'A misty green hillside spreads behind a field with bundles of cut wood.\nSeurat painted this small panel as a young man, just outside Paris. Soft, thin strokes and a very limited range of greens and greys show him learning from Corot, long before he developed his method of dots.', [
    sp(0.321, 0.838, 0.07, 'Woodpile', 'A heap of cut branches lies in the middle of the field.'),
    sp(0.510, 0.415, 0.13, 'Hillside', 'A broad slope is brushed in gentle bands of green and grey.'),
], ['Metropolitan Museum of Art: Landscape at Saint-Ouen', 'https://www.metmuseum.org/art/collection/search/437657'])
A('MET437659', 'View of the Seine', "Two figures in a small boat float on the sparkling river, with a bridge and buildings beyond.\nThis little panel is one of Seurat's studies of the river near Paris. Short separate strokes of blue, white and green capture the flicker of light on the water, anticipating his later technique.", [
    sp(0.612, 0.577, 0.08, 'Figures in a boat', 'One stands and one sits in the small craft on the water.'),
    sp(0.511, 0.370, 0.08, 'Barge', 'A dark covered boat lies moored beyond the two figures.'),
], ['Metropolitan Museum of Art: View of the Seine', 'https://www.metmuseum.org/art/collection/search/437659'])

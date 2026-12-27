# Batch 210: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435690', 'Petronella Elias with a Basket of Fruit', 'A young girl in a rose coloured dress holds an ornate tray of peaches and grapes beneath a spreading tree.\nFerdinand Bol, once a pupil of Rembrandt, painted Petronella Elias in 1657, when she was about nine. Her direct gaze and the fruit give the portrait the air of a gentle pastoral.', [
    sp(0.543, 0.334, 0.08, 'Young face', 'She looks straight out, with flowers and ribbons woven into her hair.'),
    sp(0.215, 0.73, 0.09, 'Tray of fruit', 'Peaches and grapes rest on a richly worked stand held in both hands.'),
    sp(0.884, 0.188, 0.07, 'Bare branches', 'Dark twigs reach across the evening sky above her shoulder.'),
], ['Metropolitan Museum of Art: Petronella Elias with a Basket of Fruit', 'https://www.metmuseum.org/art/collection/search/435690'])
A('MET436345', 'Still Life with Strawberries', 'Strawberries, asparagus, peas and roses are arranged on a table against deep shadow.\nThe painter is known only as an Italian of the seventeenth century. Each vegetable and blossom is set out clearly, so that the red fruit and pale spears glow out of the darkness like small treasures. Small touches give it lasting charm.', [
    sp(0.655, 0.495, 0.08, 'Strawberries', 'A raised glass dish is heaped with red berries and small white flowers.'),
    sp(0.603, 0.743, 0.09, 'Asparagus', 'A tied bundle of pale green spears lies along the front of the table.'),
    sp(0.185, 0.341, 0.07, 'Roses', 'Full pink blooms lean above the pea pods at the left.'),
], ['Metropolitan Museum of Art: Still Life with Strawberries', 'https://www.metmuseum.org/art/collection/search/436345'])
A('MET435596', 'Old Woman in an Armchair', 'An elderly woman sits upright in a chair, her black dress lit by a broad white ruff and cap.\nThe portrait is attributed to Jacob Backer, a gifted painter active in Amsterdam. Her lined face and resting hands are observed with calm attention, giving dignity to age without flattery. Its quiet design holds the eye.', [
    sp(0.532, 0.219, 0.07, 'Face', 'Small bright eyes and a firm mouth look out from under the white cap.'),
    sp(0.537, 0.344, 0.09, 'Great ruff', 'Stiff pleated linen circles the neck like a broad white collar.'),
    sp(0.228, 0.664, 0.07, 'Resting hand', 'One hand hangs loosely from the arm of the chair.'),
], ['Metropolitan Museum of Art: Old Woman in an Armchair', 'https://www.metmuseum.org/art/collection/search/435596'])
A('MET436443', 'Saint Nicholas of Tolentino Reviving the Birds', 'A saint in white sits up in bed and blesses a dish of roast birds while friars look on.\nGarofalo, the leading painter of Ferrara, tells a legend in which Nicholas, too devout to eat meat, restores the birds to life. The calm room and red coverlet make the miracle quiet and clear.', [
    sp(0.580, 0.180, 0.08, 'Saint in bed', 'He raises a hand over the platter as the little birds revive.'),
    sp(0.205, 0.541, 0.09, 'Friars', 'Brothers in dark habits gather at the left and murmur among themselves.'),
    sp(0.541, 0.669, 0.09, 'Red coverlet', 'The bright bed covering forms the strongest colour in the plain cell.'),
], ['Metropolitan Museum of Art: Saint Nicholas of Tolentino Reviving the Birds', 'https://www.metmuseum.org/art/collection/search/436443'])
A('MET441356', 'A Cairo Bazaar', 'Two tall minarets rise above a shaded street market beneath a sky of heaped clouds.\nAdrien Dauzats travelled widely in the eastern Mediterranean and painted this view of Cairo in 1839. Awnings, a dark archway and tiny traders give scale to the carved stone and domes overhead. Small touches give it lasting charm.', [
    sp(0.647, 0.220, 0.08, 'Minarets', 'Slender towers with carved balconies reach high above the roofs.'),
    sp(0.259, 0.693, 0.08, 'Archway', 'A deep rounded opening leads off into shadow beneath the old wall.'),
    sp(0.524, 0.887, 0.09, 'Market stalls', 'Cloth awnings shelter a crowd of small figures along the street.'),
], ['Metropolitan Museum of Art: A Cairo Bazaar', 'https://www.metmuseum.org/art/collection/search/441356'])
A('MET816624', 'Basket of Fruit', 'Grapes, pomegranates, figs and a quince spill from a woven basket amid broad green leaves.\nBartolomeo Cavarozzi painted this around 1620, in the manner of realism that followed Caravaggio. Strong light picks out bloom on the grapes and split skins, so that the fruit seems near enough to touch. Its quiet design holds the eye.', [
    sp(0.220, 0.629, 0.09, 'White grapes', 'A translucent cluster catches the light at the left of the basket.'),
    sp(0.713, 0.593, 0.07, 'Split pomegranate', 'The broken skin reveals glistening red seeds at the right.'),
    sp(0.263, 0.140, 0.09, 'Fig leaves', 'Large veined leaves fan out above the piled fruit in this painted scene.'),
], ['Metropolitan Museum of Art: Basket of Fruit', 'https://www.metmuseum.org/art/collection/search/816624'])
A('MET438159', 'An Eruption of Vesuvius', 'Glowing lava pours down the volcano while clouds of smoke roll up into an evening sky.\nJohan Christian Dahl, a Norwegian painter, climbed Vesuvius during an eruption and painted this in 1824. Tiny onlookers on the dark ground stress the size and heat of what they came to see. Every detail repays patient looking.', [
    sp(0.305, 0.666, 0.08, 'Lava', 'A bright red stream of molten rock cuts across the black slope.'),
    sp(0.471, 0.252, 0.1, 'Smoke cloud', 'Great billows of ash and steam surge up and drift sideways.'),
    sp(0.822, 0.451, 0.07, 'Bay of Naples', 'Calm water and distant hills lie peacefully beyond the fire.'),
], ['Metropolitan Museum of Art: An Eruption of Vesuvius', 'https://www.metmuseum.org/art/collection/search/438159'])
A('MET436940', 'David at the Cave of Adullam', 'A wide valley opens beneath tall trees, with armed men gathered by a rocky cave at the right.\nThe episode comes from the Bible, when three warriors bring water to David in hiding. The painter turns the story into a serene classical landscape in which the figures are small and the distance vast.', [
    sp(0.296, 0.315, 0.09, 'Great tree', 'A tall slender trunk carries a rounded crown against the blue sky.'),
    sp(0.884, 0.743, 0.07, 'Soldiers', 'A group in armour and a red banner stands before the rocks.'),
    sp(0.372, 0.877, 0.05, 'Travellers', 'Two small figures pause together near the middle of the path.'),
], ['Metropolitan Museum of Art: David at the Cave of Adullam', 'https://www.metmuseum.org/art/collection/search/436940'])
A('MET438624', 'Lake Fucino and the Abruzzi Mountains', 'A broad blue lake lies under a range of bare mountains, with green fields and poplars in front.\nJoseph Bidauld painted this Italian view around 1789, during his years south of the Alps. Its clear light and level bands of land, water and sky give an unusually fresh sense of open air.', [
    sp(0.488, 0.728, 0.08, 'Lake', 'Still pale water stretches across the whole width of the valley.'),
    sp(0.254, 0.503, 0.09, 'Mountains', 'Soft grey slopes rise one behind another into a hazy distance.'),
    sp(0.478, 0.925, 0.07, 'Fields', 'Cultivated plots and rows of trees run along the near shore.'),
], ['Metropolitan Museum of Art: Lake Fucino and the Abruzzi Mountains', 'https://www.metmuseum.org/art/collection/search/438624'])
A('MET437085', 'Margaretha van Clootwijk', 'A woman in black with an enormous white ruff turns toward us beside a painted coat of arms.\nMichiel van Mierevelt, the most sought after portraitist of Delft, painted her in 1639. Smooth handling and sharp detail of lace and linen were the qualities that wealthy Dutch sitters valued. Every detail repays patient looking.', [
    sp(0.511, 0.34, 0.08, 'Face', 'Rosy cheeks and a level gaze give her a quietly composed look.'),
    sp(0.49, 0.563, 0.11, 'Ruff', 'A millstone collar of finely pleated linen dominates the dark dress.'),
    sp(0.894, 0.157, 0.07, 'Coat of arms', 'The shield at the upper right identifies the family of the sitter.'),
], ['Metropolitan Museum of Art: Margaretha van Clootwijk', 'https://www.metmuseum.org/art/collection/search/437085'])
A('MET436821', 'Girl Building a House of Cards', 'A little girl in white sits at a table, holding a playing card beside a fragile house of cards.\nThe portrait is attributed to Thomas Frye, an Irish artist who worked in London. Card houses were a familiar reminder of how quickly childhood and good fortune can tumble. Small touches give it lasting charm.', [
    sp(0.603, 0.269, 0.08, 'Face', 'Framed by a lacy cap, the child looks out with a slight smile.'),
    sp(0.334, 0.641, 0.07, 'Card house', 'Upright cards balance on the polished table in a small square tower.'),
    sp(0.642, 0.810, 0.09, 'White frock', 'Soft folds of the dress catch the light against the plain wall.'),
], ['Metropolitan Museum of Art: Girl Building a House of Cards', 'https://www.metmuseum.org/art/collection/search/436821'])
A('MET828497', 'An Old Man with a Dog', 'A bearded old man presses a small pug against his cheek and looks out from the darkness.\nGiacomo Ceruti, a painter of northern Italy, gave poor and ordinary people a serious presence. Here the two faces side by side share the light, and their tenderness is unmistakable. Its quiet design holds the eye.', [
    sp(0.551, 0.330, 0.09, 'Weathered face', 'Deep lines and tired eyes are painted with unsparing honesty.'),
    sp(0.800, 0.473, 0.07, 'Pug', 'The little dog gazes out with its black muzzle and round eyes.'),
    sp(0.800, 0.692, 0.06, 'Gentle hands', 'Fingers curl around the paw to hold the animal close.'),
], ['Metropolitan Museum of Art: An Old Man with a Dog', 'https://www.metmuseum.org/art/collection/search/828497'])
A('MET437280', 'The Strong Family', 'A large family gathers for tea and cards in a panelled green room with a classical chimneypiece.\nCharles Philips specialised in small group portraits known as conversation pieces. Painted in 1732, this one sets each relative apart so that dress, manners and rank can all be read. Small touches give it lasting charm.', [
    sp(0.535, 0.544, 0.07, 'Standing man', 'A tall figure in black and a long wig presides over the company.'),
    sp(0.683, 0.699, 0.07, 'Blue gown', 'A shimmering dress marks out the woman seated near the table.'),
    sp(0.463, 0.235, 0.05, 'Marble bust', 'A sculpted head tops the chimneypiece at the centre of the wall.'),
], ['Metropolitan Museum of Art: The Strong Family', 'https://www.metmuseum.org/art/collection/search/437280'])
A('MET436418', 'Jerusalem from the Mount of Olives', 'Travellers and camels rest on a dry hillside with the walls and domes of Jerusalem across the valley.\nThéodore Frère made his name with scenes of North Africa and the Near East. The bright, even light and fine detail let the eye travel from the camp to the distant city.', [
    sp(0.394, 0.441, 0.08, 'Jerusalem', 'A long wall and a golden brown dome stretch along the far ridge.'),
    sp(0.214, 0.705, 0.07, 'Camel', 'A kneeling and standing group of animals and men waits at the left.'),
    sp(0.902, 0.639, 0.07, 'Tent', 'A white pointed tent and dark awnings shelter the camp.'),
], ['Metropolitan Museum of Art: Jerusalem from the Mount of Olives', 'https://www.metmuseum.org/art/collection/search/436418'])
A('MET436569', 'The Choir of the Capuchin Church in Rome', 'Monks fill the wooden stalls of a vaulted choir as light falls from a high window.\nFrançois Marius Granet painted this Roman interior in 1814 and 1815, and it proved so popular that he repeated it many times. The deep perspective and contrast of light and shadow draw us inward.', [
    sp(0.543, 0.598, 0.08, 'Window', 'A bright square opening at the far end lights the whole space.'),
    sp(0.500, 0.171, 0.1, 'Vaulted ceiling', 'Plain arches curve overhead and lead the eye toward the back.'),
    sp(0.742, 0.882, 0.07, 'Kneeling monk', 'A single figure bows low on the floor before the lectern.'),
], ['Metropolitan Museum of Art: The Choir of the Capuchin Church in Rome', 'https://www.metmuseum.org/art/collection/search/436569'])
A('MET437876', 'Entrance to a Dutch Port', 'Fishing boats and a large ship lie on calm water beneath a sky full of rolling clouds.\nWillem van de Velde the Younger was the great marine painter of the Dutch Republic and later worked in England. He gives each mast and rope exactness, yet the sky takes up most of the picture.', [
    sp(0.407, 0.24, 0.1, 'Clouds', 'Towering white and grey masses fill the upper half of the canvas.'),
    sp(0.187, 0.768, 0.08, 'Brown sail', 'A furled tan sail hangs by the wooden jetty on the left.'),
    sp(0.702, 0.773, 0.07, 'Great ship', 'A high sterned vessel with many masts rides at anchor farther out.'),
], ['Metropolitan Museum of Art: Entrance to a Dutch Port', 'https://www.metmuseum.org/art/collection/search/437876'])
A('MET437208', 'Portrait of a Surgeon', "A man in white robe and black hood rests one hand on a skull and holds an instrument.\nThe painter is an unnamed Netherlandish artist of the sixteenth century. The skull and probe announce the sitter's learning, while the plain blue ground sets off his sober face and dress. Its quiet design holds the eye.", [
    sp(0.391, 0.296, 0.08, 'Face', 'Under a black cap he looks aside with a steady, serious expression.'),
    sp(0.132, 0.905, 0.07, 'Skull', 'The bone under his hand points to the study of the body.'),
    sp(0.552, 0.699, 0.07, 'White habit', 'Fine pleats and a dark belt give the figure a solid form.'),
], ['Metropolitan Museum of Art: Portrait of a Surgeon', 'https://www.metmuseum.org/art/collection/search/437208'])
A('MET438643', 'Cloud Study (Distant Storm)', 'Heaped clouds tinged with pink gather over a thin strip of dark land.\nSimon Denis, a Flemish painter who settled in Italy, made oil sketches like this outdoors around 1800. By giving nearly the whole sheet to the sky he recorded a passing moment of weather. Every detail repays patient looking.', [
    sp(0.431, 0.581, 0.09, 'Lit cloud', 'A warm glow touches the rounded top of the great bank.'),
    sp(0.244, 0.773, 0.09, 'Storm bank', 'Heavy grey vapour hangs low across the horizon on the painted surface.'),
    sp(0.183, 0.2, 0.08, 'High cloud', 'A small bright puff floats alone in the clear blue above.'),
], ['Metropolitan Museum of Art: Cloud Study (Distant Storm)', 'https://www.metmuseum.org/art/collection/search/438643'])
A('MET437764', "The Third Duke of Dorset's Hunter with a Groom and a Dog", "A sleek bay horse stands beneath a great tree while a groom sits with a dog beside him.\nGeorge Stubbs, who studied the anatomy of horses closely, painted this in 1768. The animal's glossy coat and poised stance stand out against a cloudy sky and a soft English park. Small touches give it lasting charm.", [
    sp(0.418, 0.736, 0.1, 'Bay hunter', 'The horse stands in profile with a fine head and slender legs.'),
    sp(0.142, 0.812, 0.07, 'Groom and dog', 'A man rests at the foot of the trunk with his companion.'),
    sp(0.180, 0.247, 0.09, 'Old tree', 'Thick limbs spread overhead and frame the left side of the view.'),
], ["Metropolitan Museum of Art: The Third Duke of Dorset's Hunter with a Groom and a Dog", 'https://www.metmuseum.org/art/collection/search/437764'])
A('MET437647', 'Spring in Brittany', 'Slender trunks wound with ivy stand on a green bank scattered with pale spring flowers.\nPaul Sébillot, later known for collecting the folklore of Brittany, was also a painter. This picture of 1874 observes bare branches against blue sky at the moment the woodland begins to wake. Its quiet design holds the eye.', [
    sp(0.360, 0.222, 0.09, 'Ivy trunks', 'Thin bare trees are wrapped in dark green climbing leaves.'),
    sp(0.346, 0.868, 0.09, 'Primroses', 'Small pale blooms dot the grass in the foreground within the whole picture.'),
    sp(0.692, 0.718, 0.07, 'Mossy rocks', 'Rounded stones break through the turf on the rising ground.'),
], ['Metropolitan Museum of Art: Spring in Brittany', 'https://www.metmuseum.org/art/collection/search/437647'])
A('MET438618', 'Edge of a Wood', "A sunlit lawn meets a wall of tall trees under drifting summer clouds.\nThéodore Caruelle d'Aligny was a friend of Corot who worked directly from nature. Around 1850 he simplified the foliage into firm masses of green, giving the meadow a calm and ordered beauty. Every detail repays patient looking.", [
    sp(0.773, 0.145, 0.08, 'Summer cloud', 'Soft white shapes drift across the blue above the treetops.'),
    sp(0.407, 0.81, 0.1, 'Lawn', 'A broad smooth sweep of grass opens in front of the woodland.'),
    sp(0.193, 0.318, 0.09, 'Tall trees', 'Dense dark crowns rise at the left and cast deep shade.'),
], ['Metropolitan Museum of Art: Edge of a Wood', 'https://www.metmuseum.org/art/collection/search/438618'])
A('MET436784', 'Scene in a Courtyard', 'A lady, a child and a dog stand in a paved courtyard while a maid bends to her work.\nLudolf de Jongh painted such ordered domestic scenes in Rotterdam in the early 1660s. Brick walls, tiled floor and open doorway lead the eye through clear spaces filled with daylight. Small touches give it lasting charm.', [
    sp(0.282, 0.720, 0.09, 'Mother and child', 'The lady in a white apron holds the little one by the hand.'),
    sp(0.571, 0.738, 0.07, 'Maid', 'A woman in a red bodice stoops over a bucket and pan.'),
    sp(0.697, 0.291, 0.09, 'Brick house', 'Leaded windows and a climbing vine brighten the warm wall.'),
], ['Metropolitan Museum of Art: Scene in a Courtyard', 'https://www.metmuseum.org/art/collection/search/436784'])
A('MET435779', 'Portrait of a Woman', 'A woman in a silver grey gown covered with jewels and roses stands before a red curtain.\nThe British painter of about 1600 is unknown. Huge lace ruffs, ropes of pearls and flat, exact patterns display wealth and status in the manner favoured at the Elizabethan court. Its quiet design holds the eye.', [
    sp(0.455, 0.234, 0.07, 'Face', 'Pale skin and curled red hair are framed by a standing lace collar.'),
    sp(0.489, 0.657, 0.11, 'Jewelled gown', 'Rows of embroidered flowers and gems cover the wide skirt.'),
    sp(0.119, 0.887, 0.07, 'Lowered hand', 'Her other hand hangs beside a golden ornament at the lower corner.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/435779'])
A('MET436480', 'Portrait of a Man', 'A man in a dark hood and white shirt front holds a small object between his fingers.\nThe painter, active in Nuremberg, is unnamed, and the panel carries the date 1491. A window opening on water and a sharp sidelong glance make the likeness alert and personal. Every detail repays patient looking.', [
    sp(0.351, 0.283, 0.08, 'Sharp gaze', 'Turned slightly, the sitter meets our eyes with a wary look.'),
    sp(0.644, 0.066, 0.07, 'Date', 'Painted numerals and initials appear above the head in this painted scene.'),
    sp(0.297, 0.918, 0.07, 'Hands', 'His fingers delicately hold a small item at the lower edge.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/436480'])
A('MET438373', 'A Winter Landscape with Ice Skaters and an Imaginary Castle', 'Crowds skate and stroll on a frozen river before a rose coloured castle and leafless trees.\nChristoffel van den Berghe painted this winter scene around 1615. The high viewpoint lets us pick out many small stories on the ice, while the fanciful towers add a touch of dream. Small touches give it lasting charm.', [
    sp(0.58, 0.49, 0.08, 'Castle', 'Turrets and a tall spire rise in warm red from the frozen water.'),
    sp(0.244, 0.321, 0.09, 'Bare oak', 'Twisted black branches spread against the grey winter sky on the painted surface.'),
    sp(0.62, 0.872, 0.09, 'Skaters', 'Groups of tiny figures glide and chat across the ice.'),
], ['Metropolitan Museum of Art: A Winter Landscape with Ice Skaters and an Imaginary Castle', 'https://www.metmuseum.org/art/collection/search/438373'])
A('MET438887', 'In Full Sunlight', 'A family relaxes on a rug in a walled garden on a bright summer day.\nJames Tissot painted this around 1881 at his house in London. The strong sun on the lawn, the red parasol and the sleeping ease of the figures capture an idle private afternoon. Its quiet design holds the eye.', [
    sp(0.497, 0.635, 0.08, 'Girl on the rug', 'A child in pink lies on her front and looks toward us.'),
    sp(0.682, 0.405, 0.07, 'Red parasol', 'A painted paper shade shields a reclining figure from the glare.'),
    sp(0.448, 0.892, 0.07, 'Closed parasol', 'A furled sunshade lies forgotten on the grass in front.'),
], ['Metropolitan Museum of Art: In Full Sunlight', 'https://www.metmuseum.org/art/collection/search/438887'])
A('MET438947', 'An Overgrown Mineshaft', 'A dark stone entrance is half hidden beneath thick green growth under a clear sky.\nCarl Gustav Carus, a physician and friend of Caspar David Friedrich, painted this small study around 1824. Nature reclaiming a work of human hands was a favourite theme of German Romanticism. Every detail repays patient looking.', [
    sp(0.276, 0.722, 0.08, 'Entrance', 'The square black opening invites and unsettles the viewer within the whole picture.'),
    sp(0.362, 0.166, 0.1, 'Foliage', 'Countless small leaves are painted with patient care in this painted scene.'),
    sp(0.829, 0.750, 0.09, 'Shrubs', 'A dense bush with pale blossoms crowds the right of the doorway.'),
], ['Metropolitan Museum of Art: An Overgrown Mineshaft', 'https://www.metmuseum.org/art/collection/search/438947'])
A('MET436941', 'Sebastian Andorfer', "A bearded man in a great fur hat is set against a clear blue ground above a painted inscription.\nHans Maler, who worked in the Tyrol, painted him in 1517. The lettering gives the sitter's name and his age of forty eight, while the crisp outline makes the head stand out boldly.", [
    sp(0.471, 0.206, 0.1, 'Fur hat', 'A broad soft cap of brown fur is bound by a dark cord.'),
    sp(0.407, 0.463, 0.08, 'Beard', 'Each grey and brown strand is drawn with a fine brush.'),
    sp(0.471, 0.907, 0.09, 'Inscription', 'Bold painted letters record the date, the name and the age.'),
], ['Metropolitan Museum of Art: Sebastian Andorfer', 'https://www.metmuseum.org/art/collection/search/436941'])
A('MET436882', 'The Grape Harvest', 'Workers bend among the vines while a woman pauses with a full basket and a child watches from the ground.\nLéon Lhermitte was admired for dignified scenes of rural labour in France. In this canvas of 1884 the earthy colours and pale sky convey both the toil and the warmth of the season.', [
    sp(0.586, 0.546, 0.09, 'Woman with basket', 'She rests a hand on her hip and holds the gathered grapes.'),
    sp(0.311, 0.101, 0.1, 'Overhanging tree', 'A broad dark canopy shades the upper part of the vineyard.'),
    sp(0.747, 0.822, 0.08, 'Child', 'A small figure in a pale shirt sprawls beside the vines.'),
], ['Metropolitan Museum of Art: The Grape Harvest', 'https://www.metmuseum.org/art/collection/search/436882'])
A('MET438001', 'Two Women', 'Two women sit close together before trees, fields and a thatched hut.\nPaul Gauguin painted this in French Polynesia around 1901, using broad flat areas of blue, orange and green. The older and younger faces are quiet and solemn, linked by the touch of a hand. Every detail repays patient looking.', [
    sp(0.395, 0.367, 0.09, 'Older woman', 'Her strong features and long dark hair are calm and still.'),
    sp(0.657, 0.367, 0.08, 'Younger woman', 'She leans in from behind in a loose orange dress.'),
    sp(0.451, 0.818, 0.08, 'Linked hands', 'The crossed hands and arms bind the two figures together.'),
], ['Metropolitan Museum of Art: Two Women', 'https://www.metmuseum.org/art/collection/search/438001'])
A('MET437078', 'Waterfall at Mont-Dore', 'A white cascade plunges through dark woods beside a gnarled old tree.\nAchille-Etna Michallon, the first winner of the French prize for historical landscape and a teacher of Corot, painted this in 1818. Small figures and animals give the wild Auvergne scene its scale. Small touches give it lasting charm.', [
    sp(0.525, 0.433, 0.09, 'Waterfall', 'A bright torrent drops in a broad sheet down the rock face.'),
    sp(0.256, 0.505, 0.09, 'Twisted tree', 'A massive split trunk leans out over the stream on the painted surface.'),
    sp(0.700, 0.834, 0.07, 'Herd and herder', 'Goats and a resting figure gather on the near bank.'),
], ['Metropolitan Museum of Art: Waterfall at Mont-Dore', 'https://www.metmuseum.org/art/collection/search/437078'])
A('MET436830', 'A Panoramic Landscape with a Country Estate', 'A vast flat country stretches to the horizon beneath an immense sky of clouds.\nPhilips Koninck made such sweeping views his speciality, and this one dates to about 1649. A sandy road, a gleaming river and bands of light and shadow lead the eye into the distance. Its quiet design holds the eye.', [
    sp(0.456, 0.226, 0.11, 'Cloud filled sky', 'Billowing masses of white and grey occupy most of the canvas.'),
    sp(0.450, 0.819, 0.07, 'Winding road', 'A pale track curves from the foreground down into the plain.'),
    sp(0.393, 0.658, 0.06, 'River', 'A thin silver strip of water shines across the middle distance.'),
], ['Metropolitan Museum of Art: A Panoramic Landscape with a Country Estate', 'https://www.metmuseum.org/art/collection/search/436830'])
A('MET436006', 'Marine: The Waterspout', 'A towering column of rain and cloud bears down on a rocky coast and breaking surf.\nGustave Courbet painted this stormy sea in 1870, after summers on the Normandy coast. Thick paint, worked with the palette knife, gives the foam and boulders a heavy physical force. Every detail repays patient looking.', [
    sp(0.376, 0.44, 0.09, 'Waterspout', 'Dark streaks descend from brown clouds to the horizon within the whole picture.'),
    sp(0.254, 0.798, 0.09, 'Breaking wave', 'A curling crest of white foam rushes toward the shore.'),
    sp(0.783, 0.748, 0.09, 'Rocks', 'Jagged stones pile up against the battering water on the right.'),
], ['Metropolitan Museum of Art: Marine: The Waterspout', 'https://www.metmuseum.org/art/collection/search/436006'])
A('MET436942', 'Ulrich Fugger the Younger', 'A young member of a great banking family looks aside against a pale blue ground.\nHans Maler painted several portraits for the Fuggers of Augsburg, and this one dates to 1525. The netted cap, trimmed beard and plain black coat give an air of restrained prosperity. Small touches give it lasting charm.', [
    sp(0.385, 0.355, 0.09, 'Face', 'Clear eyes and a reddish beard are modelled with smooth precision.'),
    sp(0.552, 0.163, 0.08, 'Netted cap', 'A close black cap with a woven pattern covers the head.'),
    sp(0.514, 0.887, 0.09, 'Black coat', 'A dark mantle and white collar frame the lower half.'),
], ['Metropolitan Museum of Art: Ulrich Fugger the Younger', 'https://www.metmuseum.org/art/collection/search/436942'])
A('MET437917', 'Portrait of a Woman', "A woman in black silk and pearls stands beside a red chair before a crimson curtain.\nCornelis de Vos was Antwerp's favoured portraitist in the age of Rubens and Van Dyck. The huge ruff, lace cuffs and gold trimmings show the wealth of the sitter with great relish. Its quiet design holds the eye.", [
    sp(0.52, 0.157, 0.06, 'Face', 'A composed face with a faint smile rises above the collar.'),
    sp(0.515, 0.317, 0.08, 'Ruff', 'Layers of white linen spread wide across the shoulders in this painted scene.'),
    sp(0.184, 0.609, 0.07, 'Hand on the chair', 'One hand rests lightly on the carved arm beside her.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437917'])

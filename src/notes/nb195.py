# Batch 195: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET437831', 'Jean Marc Nattier (1685–1766)', 'A painter in a curled wig leans back and looks out, palette in hand.\nLouis Tocqué was a leading portraitist in Paris and married the daughter of his sitter, Nattier, himself a celebrated painter of the court. The soft browns and lively expression give the likeness an easy, family warmth, with the tools of the craft close by.', [
    sp(0.552, 0.271, 0.07, 'Confident face', 'His raised chin and faint smile suggest a man at ease.'),
    sp(0.414, 0.772, 0.08, 'Palette', 'The wooden palette and brushes declare his profession as a painter.'),
    sp(0.538, 0.125, 0.07, 'Powdered wig', 'Tight grey curls are painted with a light and feathery touch.'),
], ['Metropolitan Museum of Art: Jean Marc Nattier (1685–1766)', 'https://www.metmuseum.org/art/collection/search/437831'])
A('MET437848', 'Rose Hedge', 'A fence covered in red roses lines a sunlit path beside dark green trees.\nWilhelm Trübner, a German painter from Heidelberg, turned late in life to bright garden and park views. Broad, square strokes of paint build leaves and blossom into a bold pattern of green, red and warm earth colour.', [
    sp(0.192, 0.741, 0.08, 'Red roses', 'Spots of crimson bloom brightly along the old wooden fence.'),
    sp(0.691, 0.835, 0.09, 'Sunlit path', 'The pale track curves away through shade and light. It invites a stroll.'),
    sp(0.358, 0.25, 0.12, 'Dense foliage', 'Thick overlapping strokes make a solid wall of dark green leaves.'),
], ['Metropolitan Museum of Art: Rose Hedge', 'https://www.metmuseum.org/art/collection/search/437848'])
A('MET437860', 'Going Home', 'A mother with a large basket on her back leads a child along a muddy track.\nFritz von Uhde was a pioneer of open-air painting in Germany and often showed working people with sympathy. The flat, wintry fields and pale sky make the two small figures seem brave against a long road home.', [
    sp(0.552, 0.287, 0.07, 'Basket', "The heavy wicker load rides high on the woman's back."),
    sp(0.700, 0.664, 0.07, 'Child', "A small girl holds her mother's hand and trudges beside her."),
    sp(0.299, 0.718, 0.1, 'Muddy ruts', 'Deep tracks lead the eye into the hazy distance. Water lies in them.'),
], ['Metropolitan Museum of Art: Going Home', 'https://www.metmuseum.org/art/collection/search/437860'])
A('MET437861', 'Portrait of a Boy with a Falcon', 'A boy with long fair hair holds a hooded falcon on his gloved hand.\nWallerant Vaillant, born in Lille, worked in Amsterdam and was also a pioneer of the mezzotint print. Falconry was a pastime of the nobility, and the rich red coat and brown mantle present the young sitter as born to rank.', [
    sp(0.572, 0.333, 0.06, 'Young face', 'A calm, steady look is framed by flowing golden curls.'),
    sp(0.195, 0.439, 0.08, 'Hooded falcon', 'The bird waits quietly with its eyes covered by a leather cap.'),
    sp(0.247, 0.696, 0.06, 'Leather glove', 'A thick glove protects his hand from the sharp talons.'),
], ['Metropolitan Museum of Art: Portrait of a Boy with a Falcon', 'https://www.metmuseum.org/art/collection/search/437861'])
A('MET437876', 'Entrance to a Dutch Port', 'Fishing boats and a great warship lie in calm water at the mouth of a harbour.\nWillem van de Velde the Younger was the finest Dutch painter of the sea and later moved to London to work for the English crown. A vast sky of soft clouds fills most of the canvas above the still water.', [
    sp(0.183, 0.696, 0.07, 'Moored boats', 'Brown sails hang slack beside the wooden quay at the left.'),
    sp(0.681, 0.78, 0.07, 'Warship', 'A large ship rides at anchor further out in the roads.'),
    sp(0.61, 0.24, 0.12, 'Summer clouds', 'Great white masses drift across a gentle blue sky. They reflect below.'),
], ['Metropolitan Museum of Art: Entrance to a Dutch Port', 'https://www.metmuseum.org/art/collection/search/437876'])
A('MET437887', 'Bertel Thorvaldsen with the Bust of Horace Vernet', 'A white-haired sculptor in a white smock rests beside a portrait bust on its stand.\nHorace Vernet painted the Danish sculptor Bertel Thorvaldsen in Rome, where the two were friends. Thorvaldsen holds a modelling tool, and the grey bust beside him is his own likeness of Vernet, a graceful exchange between artists.', [
    sp(0.496, 0.259, 0.08, 'Sculptor', 'His lined face and blue eyes look keenly to the side.'),
    sp(0.894, 0.259, 0.07, 'Portrait bust', 'The grey head represents the painter who made this picture.'),
    sp(0.359, 0.738, 0.06, 'Modelling tool', 'A slender stick in his hand marks him as a sculptor at work.'),
], ['Metropolitan Museum of Art: Bertel Thorvaldsen with the Bust of Horace Vernet', 'https://www.metmuseum.org/art/collection/search/437887'])
A('MET437893', 'Portrait of a Man', "A man in a tall black hat and broad white collar turns toward the viewer.\nJohannes Verspronck of Haarlem painted the prosperous citizens of his city with smooth, quiet precision. Set against a plain warm grey, the sitter's face and collar stand out clearly, while the black clothing forms a calm, simple shape.", [
    sp(0.465, 0.323, 0.07, 'Direct look', 'His clear eyes and small moustache give a thoughtful air.'),
    sp(0.387, 0.522, 0.07, 'White collar', 'The crisp square linen divides the face from the dark coat.'),
    sp(0.813, 0.824, 0.05, 'Lace cuff', 'A fine edge of linen at the wrist catches the light.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437893'])
A('MET437894', "Eugène Joseph Stanislas Foullon d'Ecotier (1753–1821)", 'An official in a powdered wig rests his arm beside a map and books.\nAntoine Vestier painted this portrait in 1785, when the sitter was appointed to govern the French colony of Guadeloupe, the island named on the chart he holds. Silk, lace and papers present him as a capable administrator.', [
    sp(0.371, 0.295, 0.07, 'Sitter', 'An amiable smile and powdered hair follow the fashion of the day.'),
    sp(0.433, 0.835, 0.08, 'Map of Guadeloupe', 'The unrolled sheet names the island he was sent to administer.'),
    sp(0.788, 0.501, 0.06, 'Books', 'Shelved volumes and a quill suggest his official duties. A quill stands nearby.'),
], ["Metropolitan Museum of Art: Eugène Joseph Stanislas Foullon d'Ecotier (1753–1821)", 'https://www.metmuseum.org/art/collection/search/437894'])
A('MET437895', 'The Reprimand', "Two women talk earnestly on a garden bench while a monk eats at a laid table.\nJean-Georges Vibert specialised in witty, highly finished scenes of clergymen. The bright dress, shady vine and small dog create a charming setting in which the comedy of the churchman's manners can play out. Leafy shade frames the whole group.", [
    sp(0.285, 0.382, 0.07, 'Women in talk', 'The two lean together on the stone bench in confidence.'),
    sp(0.814, 0.382, 0.06, 'Monk at table', 'He leans back in an armchair and takes his meal comfortably.'),
    sp(0.885, 0.796, 0.05, 'Dog', 'A small spaniel lies curled on the gravel beside him.'),
], ['Metropolitan Museum of Art: The Reprimand', 'https://www.metmuseum.org/art/collection/search/437895'])
A('MET437902', 'Examining Antique Arms', 'Gentlemen in eighteenth-century dress inspect old armour beneath a stone arch.\nJosé Villegas y Cordero, born in Seville, worked in Rome and was admired for brilliant costume scenes. Helmets, breastplates and swords glint in the shadowed room, offering the painter a chance to show off his skill. The arms become a subject of lively talk.', [
    sp(0.461, 0.438, 0.07, 'Connoisseurs', 'Two men in coats discuss a piece with great attention.'),
    sp(0.747, 0.772, 0.06, 'Armour', 'A dark breastplate gleams on its stand in the centre.'),
    sp(0.871, 0.25, 0.07, 'Trophy display', 'Plates of old armour hang high on the panelled wall.'),
], ['Metropolitan Museum of Art: Examining Antique Arms', 'https://www.metmuseum.org/art/collection/search/437902'])
A('MET437922', 'The Pigeon House', "A crumbling brick tower stands above cottages and a quiet river.\nRoelof van Vries, a painter of Haarlem, followed the woodland and river scenes of Jacob van Ruisdael and Salomon van Ruysdael. Birds circle the old tower, while boatmen and walkers go about their day at the water's edge. Evening light softens the scene.", [
    sp(0.658, 0.270, 0.08, 'Old tower', 'The ruined brick shaft rises above the trees against the sky.'),
    sp(0.276, 0.817, 0.07, 'River boat', 'A small craft lies by the bank at the foot of the slope.'),
    sp(0.697, 0.670, 0.06, 'Figures', 'People move about the doorway and the sandy path. One carries a bundle.'),
], ['Metropolitan Museum of Art: The Pigeon House', 'https://www.metmuseum.org/art/collection/search/437922'])
A('MET437941', 'Lake Nemi and Genzano from the Terrace of the Capuchin Monastery', 'Friars stroll on a terrace above a calm lake and hill town in golden light.\nRichard Wilson, born in Wales, worked in Italy for several years and helped to found British landscape painting. Tall pines and cypresses frame a broad view toward the distant sea beneath a warm, clear sky.', [
    sp(0.543, 0.648, 0.07, 'Hill town', 'The buildings of Genzano cluster along the ridge above the lake.'),
    sp(0.447, 0.911, 0.05, 'Friars', 'Small robed figures pause at the edge of the terrace.'),
    sp(0.783, 0.203, 0.09, 'Umbrella pine', 'A great spreading pine dominates the right side of the view.'),
], ['Metropolitan Museum of Art: Lake Nemi and Genzano from the Terrace of the Capuchin Monastery', 'https://www.metmuseum.org/art/collection/search/437941'])
A('MET437943', 'Countess Alexander Nikolaevitch Lamsdorff', 'A young countess in a white gown with lilac ribbons sits before flowering shrubs.\nFranz Xaver Winterhalter was the favourite portraitist of the royal courts of Europe. Shimmering satin, dark foliage and a calm, direct gaze produce the refined elegance that made his work so sought after. She holds a small book in her hands.', [
    sp(0.473, 0.247, 0.06, 'Countess', 'Smooth dark hair frames a pale and composed face. Her gaze is direct.'),
    sp(0.580, 0.585, 0.06, 'Lilac ribbons', 'Bands of soft violet trim the bodice and sleeves. They echo the flowers.'),
    sp(0.260, 0.839, 0.12, 'Satin skirt', 'The wide white folds catch light with silvery sheen. It fills the foreground.'),
], ['Metropolitan Museum of Art: Countess Alexander Nikolaevitch Lamsdorff', 'https://www.metmuseum.org/art/collection/search/437943'])
A('MET437945', 'Portrait of a Woman', 'A woman in blue satin and a red mantle sits in a shadowed landscape.\nWillem Wissing, a Dutch painter trained in The Hague, followed Peter Lely as a fashionable portraitist in England. Flowing drapery, flowers and an evening sky follow the graceful manner of the later Stuart court. Her pose is relaxed and graceful.', [
    sp(0.475, 0.212, 0.07, 'Face', 'Delicate features and soft curls follow the court ideal. Her lips are red.'),
    sp(0.514, 0.546, 0.08, 'Blue satin', 'The glossy folds of the gown gather light across her lap.'),
    sp(0.097, 0.474, 0.07, 'Blossoms', 'White and pink flowers bloom beside her in the shade.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437945'])
A('MET437954', 'Portrait of a Woman', 'A woman in pink silk sits beside a golden curtain, resting her arm on a table.\nJoseph Wright of Derby is best known for scenes lit by lamp and candle, yet he was also a skilled portraitist. The glossy satin, lace and white gloves display his sharp eye for the behaviour of light.', [
    sp(0.491, 0.313, 0.07, 'Face', 'A gentle smile and rosy cheeks bring the sitter to life.'),
    sp(0.453, 0.689, 0.1, 'Pink silk', 'The shining folds are painted with remarkable care and brightness.'),
    sp(0.698, 0.772, 0.06, 'White gloves', 'A pair of gloves lies loosely in her lap. Their fingers are slack.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437954'])
A('MET437968', 'Landscape with Peasants at a Fountain', 'Peasant women gather at a fountain in a gentle, sunlit countryside.\nFrancesco Zuccarelli was a Tuscan painter whose graceful pastoral views were very popular in Venice and England. Small figures, leaning trees and pale hills combine into an idealised picture of rural ease. A soft blue sky fills the upper half.', [
    sp(0.614, 0.736, 0.07, 'Women by the water', 'Figures with jars talk and gesture near the fountain. One balances a jar.'),
    sp(0.919, 0.286, 0.09, 'Leaning tree', 'A tall tree arches over the right side of the scene.'),
    sp(0.536, 0.692, 0.06, 'Stone fountain', 'Water spills from the weathered masonry into a basin. It is carved stone.'),
], ['Metropolitan Museum of Art: Landscape with Peasants at a Fountain', 'https://www.metmuseum.org/art/collection/search/437968'])
A('MET437973', 'Ponte San Rocco and Waterfalls, Tivoli', 'A high arched bridge spans a gorge where white water tumbles between ancient walls.\nFrançois Marius Granet, from Aix, spent many years in Rome and painted its surroundings with fresh light. The view through the arch leads to the town beyond, while a small figure works by the stream. The warm stone contrasts with the cool water.', [
    sp(0.470, 0.214, 0.07, 'High arch', 'The stone bridge frames a glimpse of the town behind.'),
    sp(0.499, 0.692, 0.08, 'Waterfall', 'Foaming water drops steeply through the narrow ravine. Spray rises below.'),
    sp(0.385, 0.926, 0.05, 'Lone figure', 'A man bends by the rocks at the foot of the gorge.'),
], ['Metropolitan Museum of Art: Ponte San Rocco and Waterfalls, Tivoli', 'https://www.metmuseum.org/art/collection/search/437973'])
A('MET437975', 'Sunset after a Storm on the Coast of Sicily', 'Waves crash against dark rocks as the evening sun breaks through storm clouds.\nAndreas Achenbach was a leading painter of the Düsseldorf school and famous for dramatic seas. A small boat struggles near the shore, where the glowing sky gives hope that the worst of the weather has passed. Gulls and spray add to the movement.', [
    sp(0.572, 0.387, 0.09, 'Breaking light', 'A bright glow bursts through the heavy clouds above the headland.'),
    sp(0.403, 0.828, 0.06, 'Boat', 'A small craft with people aboard fights toward the shore.'),
    sp(0.105, 0.801, 0.07, 'Surf', 'White spray rises where the swell strikes the rocks. The sea is restless.'),
], ['Metropolitan Museum of Art: Sunset after a Storm on the Coast of Sicily', 'https://www.metmuseum.org/art/collection/search/437975'])
A('MET437979', 'Ship by Moonlight', "A full moon lights a rolling sea as a steamship lies offshore.\nIvan Aivazovsky, born in Feodosia on the Black Sea, was the most celebrated marine painter of the Russian Empire and often worked from memory. The moon's broken reflection glimmers on the waves, while small figures watch from the beach.", [
    sp(0.372, 0.311, 0.06, 'Full moon', 'The pale disc glows softly through thin clouds. It silvers the water.'),
    sp(0.667, 0.566, 0.07, 'Steamer', 'A ship with masts and funnel sits dark against the horizon.'),
    sp(0.761, 0.872, 0.05, 'Watchers', 'A few figures stand on the dark sand near the water.'),
], ['Metropolitan Museum of Art: Ship by Moonlight', 'https://www.metmuseum.org/art/collection/search/437979'])
A('MET438105', 'A Lock, a Column, and a Church beside a Lagoon', 'A domed church and a tall column stand by a lock on a quiet lagoon.\nCanaletto, the great painter of Venice, also invented views that combine real and imagined buildings. Crisp light falls on stone, water and sky, while the distant city lies low along the horizon. Small figures pause here and there.', [
    sp(0.825, 0.455, 0.08, 'Domed church', 'A pale temple-like church with a cupola rises on the right.'),
    sp(0.670, 0.530, 0.05, 'Column', 'A single tall shaft carries a small figure on top.'),
    sp(0.326, 0.889, 0.08, 'The lock', 'Stone walls hold back the water in the foreground. A boat could pass.'),
], ['Metropolitan Museum of Art: A Lock, a Column, and a Church beside a Lagoon', 'https://www.metmuseum.org/art/collection/search/438105'])
A('MET438107', 'Desdemona (The Song of the Willow)', "A woman in white sits with a harp, lost in sorrowful thought.\nThéodore Chassériau illustrates the moment in Shakespeare's Othello when Desdemona sings the willow song on the night of her death, while her attendant Emilia stands behind. Warm shadow and lamplight make a hushed, anxious mood. A lamp burns low beside her.", [
    sp(0.462, 0.327, 0.06, 'Desdemona', 'Her wide eyes look out with a troubled, distant expression.'),
    sp(0.550, 0.604, 0.07, 'Harp', 'She rests her hands on the instrument that accompanies her song.'),
    sp(0.864, 0.327, 0.07, 'Emilia', 'The attendant waits in shadow behind her mistress. Her face is grave.'),
], ['Metropolitan Museum of Art: Desdemona (The Song of the Willow)', 'https://www.metmuseum.org/art/collection/search/438107'])
A('MET438118', 'A Huntsman and a Peasant Woman by the Isar River with a View of Munich', "A mounted huntsman pauses to speak with a woman and child above the river.\nWilhelm von Kobell was known for clear, calm scenes of riders around Munich. The low horizon, with the city's towers faint in the distance, lets the figures stand out sharply against a vast lilac evening sky.", [
    sp(0.632, 0.417, 0.07, 'Huntsman', 'He sits upright on a black horse with his gun over the shoulder.'),
    sp(0.202, 0.584, 0.07, 'Peasant woman', 'Her dark hat, white sleeves and pleated skirt show local dress.'),
    sp(0.511, 0.73, 0.06, 'Hunting dog', "A white hound stands alert at the horse's feet. Its tail curls up."),
], ['Metropolitan Museum of Art: A Huntsman and a Peasant Woman by the Isar River with a View of Munich', 'https://www.metmuseum.org/art/collection/search/438118'])
A('MET438159', 'An Eruption of Vesuvius', 'Smoke and glowing lava pour down the volcano above the Bay of Naples.\nJohan Christian Dahl, a Norwegian painter settled in Dresden, saw Vesuvius erupt during a visit in 1820 and returned to the subject. Tiny figures watch from the dark rocks, dwarfed by the violent power of nature. The evening sky glows calmly beyond.', [
    sp(0.305, 0.68, 0.08, 'Lava flow', 'A bright red stream burns across the black slope. It lights the smoke.'),
    sp(0.366, 0.242, 0.1, 'Smoke cloud', 'Huge billows of ash and steam roll into the sky.'),
    sp(0.671, 0.484, 0.08, 'Bay of Naples', 'The calm sea and distant coast contrast with the fire.'),
], ['Metropolitan Museum of Art: An Eruption of Vesuvius', 'https://www.metmuseum.org/art/collection/search/438159'])
A('MET438377', 'Portrait of a Man with a Shell', "A bearded man in black with a broad hat holds a large pearly shell.\nThomas de Keyser was the leading portrait painter in Amsterdam before Rembrandt arrived. This likeness pairs with a portrait of a woman holding a balance, and the shell may reflect a collector's pride or a thought on life's brevity.", [
    sp(0.456, 0.386, 0.06, 'Face', 'Ruddy cheeks and a neat beard give a lively likeness.'),
    sp(0.827, 0.929, 0.07, 'Shell', 'The spiral shell gleams as he holds it forward. Its surface shines.'),
    sp(0.513, 0.553, 0.08, 'Ruff', 'The thick pleated collar stands out crisply against the black.'),
], ['Metropolitan Museum of Art: Portrait of a Man with a Shell', 'https://www.metmuseum.org/art/collection/search/438377'])
A('MET438378', 'Portrait of a Woman with a Balance', "A woman in white cap and ruff delicately holds a small pair of scales.\nThomas de Keyser painted this as the companion to the portrait of a man with a shell. A balance for weighing coins could suggest careful management of a household or the wise weighing of one's conduct.", [
    sp(0.455, 0.397, 0.07, 'Face', 'Her pink cheeks and direct gaze are modelled with smooth care.'),
    sp(0.124, 0.856, 0.07, 'Balance', 'Slender fingers hold the small scales by their top. The pans hang still.'),
    sp(0.455, 0.24, 0.07, 'White cap', 'A starched linen cap frames the forehead with a gentle curve.'),
], ['Metropolitan Museum of Art: Portrait of a Woman with a Balance', 'https://www.metmuseum.org/art/collection/search/438378'])
A('MET438603', 'François Gérard (1770–1837), later Baron Gérard', "A young man with long auburn hair and a white neckcloth looks steadily out.\nAntoine-Jean Gros painted his fellow student in David's studio around 1790, when both were about twenty. Gérard became a celebrated painter of the court, and this intimate study records their youthful friendship. The plain grey ground keeps all attention on him.", [
    sp(0.470, 0.395, 0.07, 'Intent eyes', 'A serious, searching look belongs to a young artist. The eyes are dark.'),
    sp(0.470, 0.182, 0.09, 'Loose hair', 'Thick unpowdered locks signal the new fashion of the revolution.'),
    sp(0.483, 0.660, 0.07, 'Neckcloth', 'The white knotted cravat lights up the dark coat. It is loosely knotted.'),
], ['Metropolitan Museum of Art: François Gérard (1770–1837), later Baron Gérard', 'https://www.metmuseum.org/art/collection/search/438603'])
A('MET438618', 'Edge of a Wood', "A smooth green meadow leads to a wall of summer trees under a blue sky.\nThéodore Caruelle d'Aligny was a friend of Corot and one of the early painters to work in the forest of Fontainebleau. Firm outlines and clear masses of foliage give the quiet clearing a calm, ordered beauty.", [
    sp(0.153, 0.318, 0.09, 'Tall tree', 'A dense crown of dark leaves rises on the left.'),
    sp(0.407, 0.795, 0.1, 'Meadow', 'The open grass is split between sunlight and shade. It is very still.'),
    sp(0.732, 0.217, 0.08, 'White clouds', 'Soft cumulus drift above the line of trees. They promise fine weather.'),
], ['Metropolitan Museum of Art: Edge of a Wood', 'https://www.metmuseum.org/art/collection/search/438618'])
A('MET438624', 'Lake Fucino and the Abruzzi Mountains', 'A broad lake lies before ranges of blue mountains under a pale sky.\nJoseph Bidauld painted this view in central Italy around 1789, on paper laid onto canvas. Clear light and careful observation of distance made him an important forerunner of open-air landscape painting. The lake was later drained. Green fields line the shore.', [
    sp(0.244, 0.484, 0.1, 'Mountains', 'The bare slopes rise in layers of soft grey and brown.'),
    sp(0.498, 0.735, 0.08, 'Lake', 'Still water stretches across the valley floor. It reflects the pale sky.'),
    sp(0.325, 0.89, 0.08, 'Poplars', 'Slender trees and fields line the near shore. They mark field edges.'),
], ['Metropolitan Museum of Art: Lake Fucino and the Abruzzi Mountains', 'https://www.metmuseum.org/art/collection/search/438624'])
A('MET438634', 'View of Beirut', 'A sunlit city of stone houses and towers stretches beside the blue sea.\nJules Coignet travelled in the eastern Mediterranean in the 1840s and made bright sketches on paper. A wind-bent palm in the foreground frames the view, and the golden earth glows in the clear light. The city rises gently toward the horizon.', [
    sp(0.132, 0.412, 0.07, 'Palm tree', 'Its feathery crown leans out above the foreground. It sways in the wind.'),
    sp(0.386, 0.602, 0.09, 'City', 'Flat roofs and towers crowd the rising ground. Many stand in ruin.'),
    sp(0.895, 0.602, 0.07, 'The sea', 'A band of deep blue lies beyond the walls. It meets the hazy sky.'),
], ['Metropolitan Museum of Art: View of Beirut', 'https://www.metmuseum.org/art/collection/search/438634'])
A('MET438643', 'Cloud Study (Distant Storm)', 'Heaped clouds gather over a thin line of dark land under a blue-grey sky.\nSimon Denis, a painter from Antwerp who settled in Italy, made rapid oil studies of the sky outdoors. This sheet records a passing moment of light on cloud, the kind of observation that later painters greatly prized.', [
    sp(0.142, 0.24, 0.08, 'Wispy clouds', 'Thin white streaks and puffs drift high in the blue.'),
    sp(0.407, 0.64, 0.1, 'Storm bank', 'A heavy rose-tinted mass builds above the horizon. Rain may follow soon.'),
    sp(0.407, 0.935, 0.06, 'Low land', 'A narrow dark strip with tiny trees sets the scale.'),
], ['Metropolitan Museum of Art: Cloud Study (Distant Storm)', 'https://www.metmuseum.org/art/collection/search/438643'])
A('MET438645', 'Fortified Wall at Tivoli', 'Old towers and a long wall stand before wooded hills.\nSimon Denis painted many studies around Tivoli, a favourite place for artists near Rome. Dark cypresses, mixed greenery and a hazy slope are set down with fresh, direct strokes on paper later laid onto wood. A thin blue sky closes the view.', [
    sp(0.487, 0.802, 0.06, 'Square tower', 'The weathered stone tower breaks the line of the wall.'),
    sp(0.673, 0.528, 0.06, 'Cypresses', 'Narrow dark trees point sharply upward against the hills. They rise like spears.'),
    sp(0.611, 0.364, 0.1, 'Hillside', 'Scrub and pale earth cover the slopes behind. Paths cross them.'),
], ['Metropolitan Museum of Art: Fortified Wall at Tivoli', 'https://www.metmuseum.org/art/collection/search/438645'])
A('MET438848', 'Parochialstrasse in Berlin', "Tall houses line a narrow cobbled street that leads to a church spire.\nEduard Gaertner was the foremost painter of Berlin's streets and squares in the early nineteenth century. Painted in 1831, the scene records shop signs, children, dogs and everyday traffic with affectionate accuracy. Sunlight picks out one side of the street.", [
    sp(0.361, 0.436, 0.05, 'Church spire', 'The slender point rises above the roofs at the end of the street.'),
    sp(0.602, 0.877, 0.06, 'Dogs', 'Two dogs stand on the cobbles in the foreground. One looks toward us.'),
    sp(0.162, 0.599, 0.07, 'Shop signs', 'Hanging emblems mark the trades along the pavement. A large hat hangs out.'),
], ['Metropolitan Museum of Art: Parochialstrasse in Berlin', 'https://www.metmuseum.org/art/collection/search/438848'])
A('MET438887', 'In Full Sunlight', 'A woman and children relax on a rug in a bright garden.\nJames Tissot, a French painter who spent the 1870s in London, often showed Kathleen Newton and her family in his garden. Sharp sunlight, parasols and flower beds make a fashionable and carefree summer afternoon. Deep shadow falls across the grass.', [
    sp(0.250, 0.524, 0.07, 'Seated woman', 'She rests on the grass with her face shaded by a hat.'),
    sp(0.507, 0.596, 0.06, 'Reclining girl', 'A child in pink lies propped on the rug. Her chin rests nearby.'),
    sp(0.636, 0.436, 0.07, 'Parasol', 'The painted sunshade adds a flash of colour. Its paper is patterned.'),
], ['Metropolitan Museum of Art: In Full Sunlight', 'https://www.metmuseum.org/art/collection/search/438887'])
A('MET438947', 'An Overgrown Mineshaft', "A dark doorway into a stone shaft is almost hidden by climbing plants.\nCarl Gustav Carus was a doctor, scientist and painter, and a friend of Caspar David Friedrich. His close study of leaves and masonry reflects a naturalist's curiosity and a Romantic sense of mystery beneath the ground. A small patch of sky shows above.", [
    sp(0.439, 0.647, 0.07, 'Dark entrance', 'The black opening invites the viewer to wonder what lies within.'),
    sp(0.213, 0.272, 0.1, 'Creeping plants', 'Leaves and vines pour over the roof of the stonework.'),
    sp(0.666, 0.703, 0.06, 'Window', 'A second shadowed opening is framed in weathered stone. It is equally dark.'),
], ['Metropolitan Museum of Art: An Overgrown Mineshaft', 'https://www.metmuseum.org/art/collection/search/438947'])
A('MET438949', 'Columns of the Temple of Neptune at Paestum', 'Two ancient fluted columns frame a sunny view of the plain and mountains.\nConstantin Hansen, a painter of the Danish Golden Age born in Rome, visited Paestum in southern Italy. The warm, pitted stone and deep blue sky are observed exactly, while another temple appears small in the distance. Grass grows among the fallen stones.', [
    sp(0.336, 0.415, 0.07, 'Columns', 'The massive Doric shafts glow orange in the strong light.'),
    sp(0.511, 0.650, 0.05, 'Distant temple', 'A second ruin stands on the plain beyond. It looks pale and small.'),
    sp(0.524, 0.087, 0.09, 'Entablature', 'Great blocks of stone span the top of the view.'),
], ['Metropolitan Museum of Art: Columns of the Temple of Neptune at Paestum', 'https://www.metmuseum.org/art/collection/search/438949'])
A('MET438951', 'An Evening beside Lake Arresø', 'A hunter and his dog walk along the shore of a wide lake at dusk.\nJohan Thomas Lundbye was one of the most gifted landscape painters of the Danish Golden Age and died young. Arresø, on Zealand, spreads out in pale pinks and blues to a low line of distant hills.', [
    sp(0.671, 0.838, 0.05, 'Hunter', 'He strides along the bank with a gun over his arm.'),
    sp(0.753, 0.905, 0.04, 'Dog', 'The hound trots ahead with its nose to the ground.'),
    sp(0.183, 0.665, 0.07, 'Bare sapling', 'A thin leafless tree rises against the evening glow. It bends slightly in the wind.'),
], ['Metropolitan Museum of Art: An Evening beside Lake Arresø', 'https://www.metmuseum.org/art/collection/search/438951'])
A('MET438953', 'The Cemetery at Pronoia near Nauplia', 'A faint rainbow arches over reddish rocky hills under a stormy sky.\nCarl Rottmann, a favourite of King Ludwig I of Bavaria, was commissioned to paint the historic sites of Greece. Bold brushwork turns this view near Nauplia into a brooding vision of earth, weather and memory. The sky darkens toward the left.', [
    sp(0.735, 0.213, 0.07, 'Rainbow', 'A thin arc curves down toward the rocky slope. Its colours are muted.'),
    sp(0.653, 0.389, 0.09, 'Rocky heights', 'Warm red crags rise from the dusky plain. Buildings cluster below.'),
    sp(0.281, 0.615, 0.06, 'Lone tree', 'A dark tree stands in the foreground by the water.'),
], ['Metropolitan Museum of Art: The Cemetery at Pronoia near Nauplia', 'https://www.metmuseum.org/art/collection/search/438953'])
A('MET439065', 'The Family of Mr. Westphal in the Conservatory', 'A mother and children take tea in a glasshouse hung with vines and flowers.\nEduard Gaertner, best known for views of Berlin, painted this family scene in 1836. Glass roof, potted plants, chairs and toys are recorded in loving detail, a fine example of the Biedermeier taste for private life.', [
    sp(0.637, 0.751, 0.07, 'Mother', 'Dressed in black, she holds the youngest child on her lap.'),
    sp(0.225, 0.835, 0.06, 'Girl with tea', 'A daughter in a striped dress stands beside the table.'),
    sp(0.75, 0.167, 0.1, 'Hanging plants', 'Vines and blooming pots fill the sunny room. Light pours from above.'),
], ['Metropolitan Museum of Art: The Family of Mr. Westphal in the Conservatory', 'https://www.metmuseum.org/art/collection/search/439065'])
A('MET439118', 'The Reverend Philip Cocks (1735–1797)', 'A clergyman in black robes and white bands rests his hand on a chair.\nJohan Zoffany, born near Frankfurt, settled in London and became a favourite of George III. A rich table carpet, green curtain and evening sky give this full-length portrait of a churchman quiet authority. He stands with calm assurance.', [
    sp(0.514, 0.261, 0.05, 'Face', 'A plump, genial face is framed by a grey wig.'),
    sp(0.508, 0.344, 0.04, 'White bands', 'The two white tabs at the neck mark his clerical office.'),
    sp(0.176, 0.647, 0.09, 'Table carpet', 'A patterned cloth drapes heavily over the table. It is richly patterned.'),
], ['Metropolitan Museum of Art: The Reverend Philip Cocks (1735–1797)', 'https://www.metmuseum.org/art/collection/search/439118'])
A('MET441364', 'Study of Palm Trees', 'A clump of fan palms spreads over dry grass under a violet-blue sky.\nJean-Léon Gérôme made studies like this during a journey to Egypt in the 1850s. The close attention to leaves and trunks provided material for the polished scenes of the East that he composed later in Paris. Every frond is carefully drawn.', [
    sp(0.407, 0.409, 0.1, 'Fan palms', 'Stiff spiky leaves radiate from the twisted trunks. They catch the light.'),
    sp(0.488, 0.638, 0.06, 'Trunks', 'The dark forked stems lean together at the centre. Their bark is rough.'),
    sp(0.895, 0.536, 0.07, 'Distant palms', 'Tall slender palms stand far off on the right. They rise into violet haze.'),
], ['Metropolitan Museum of Art: Study of Palm Trees', 'https://www.metmuseum.org/art/collection/search/441364'])
A('MET782305', 'A Bedroom in Bernstorff Palace near Copenhagen', 'Daylight glows through red hangings onto a dressing table with flowers and a mirror.\nJohan Vilhelm Gertner painted this royal interior at Bernstorff around 1845. The warm crimson bathes furniture, vases and carpet, turning an ordinary room into a study of colour and stillness. No person disturbs the quiet of the room.', [
    sp(0.586, 0.480, 0.07, 'Mirror', 'The dark upright glass stands at the centre of the table.'),
    sp(0.406, 0.469, 0.06, 'Flowers', 'Potted blooms sit on either side of the mirror. Their leaves spread softly.'),
    sp(0.559, 0.160, 0.1, 'Red curtains', 'Draped fabric filters the light into a rosy glow. The room feels hushed.'),
], ['Metropolitan Museum of Art: A Bedroom in Bernstorff Palace near Copenhagen', 'https://www.metmuseum.org/art/collection/search/782305'])
A('MET924787', "Sophie Købke, the Artist's Sister, in the Hall at Kastellet", 'A young woman in a dark gown stands by a window in a plain green room.\nChristen Købke, one of the finest Danish painters of his time, often portrayed his family at their home in the Copenhagen citadel. Soft daylight, a patterned floor and a potted plant give the scene a quiet intimacy.', [
    sp(0.664, 0.286, 0.05, 'Sophie', 'She turns toward us with a calm, thoughtful look. Her hair is curled.'),
    sp(0.920, 0.417, 0.06, 'Plant', 'Slender leaves stand out beside the window. It stands on a sill.'),
    sp(0.856, 0.820, 0.07, 'Wooden furniture', 'A warm-toned chest sits in the lower corner. Its grain shines softly.'),
], ["Metropolitan Museum of Art: Sophie Købke, the Artist's Sister, in the Hall at Kastellet", 'https://www.metmuseum.org/art/collection/search/924787'])
A('MET441768', 'A Section of the Via Sacra, Rome', 'The domed church of Saints Cosmas and Damian stands beside the ancient road.\nChristoffer Wilhelm Eckersberg, father of Danish Golden Age painting, worked in Rome from 1813 to 1816. Exact drawing and even light record every arch, shutter and stone fragment with fresh clarity. A lone cleric passes on the road.', [
    sp(0.601, 0.374, 0.08, 'Church', 'The round porch and small dome sit at the centre of the view.'),
    sp(0.832, 0.842, 0.05, 'Cleric', 'A figure in a long dark robe walks along the road.'),
    sp(0.093, 0.314, 0.09, 'Framing trees', 'Tall trees frame both sides of the scene. Their leaves are dense.'),
], ['Metropolitan Museum of Art: A Section of the Via Sacra, Rome', 'https://www.metmuseum.org/art/collection/search/441768'])
A('MET669033', 'Henri Fantin-Latour (1836–1904)', 'A young man with tousled hair and a short beard gazes out of deep shadow.\nCarolus-Duran painted his friend the artist Fantin-Latour in 1861, when both were young and struggling in Paris. Light falls sharply on forehead and nose, and the signature glows red at the top. The mood is intense and private.', [
    sp(0.410, 0.426, 0.07, 'Intense gaze', 'His lowered brow and direct eyes give a brooding air.'),
    sp(0.455, 0.135, 0.09, 'Tousled hair', 'Loose brown strands merge softly into the dark. It catches faint light.'),
    sp(0.743, 0.735, 0.06, 'White collar', 'A sliver of linen brightens the dark coat below the beard.'),
], ['Metropolitan Museum of Art: Henri Fantin-Latour (1836–1904)', 'https://www.metmuseum.org/art/collection/search/669033'])

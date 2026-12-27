# Met batch 221: paintings and drawings from the Metropolitan Museum of Art (thin sourcing: two hotspots only where there is a real fact to add).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET10554', 'Watson and the Shark',
  'A boy thrashes in dark green water as a shark rises beneath him, while the men in a rowing boat strain to reach him and a standing sailor raises a boathook to strike. The scene is Havana harbour in 1749, and the swimmer is Brook Watson, then fourteen.\nWatson lost his right leg to the attack, later became a rich London merchant and Lord Mayor, and commissioned John Singleton Copley to record the story. Copley painted several versions, turning a recent true event into the kind of grand history picture usually reserved for the ancient world.',
  [sp(0.2, 0.25, 0.14, 'Imagined harbour', 'Copley never travelled to Cuba, so the ships and towers of Havana in the distance had to be assembled from other sources rather than seen.'),
   sp(0.47, 0.46, 0.07, 'The rope', 'A Black sailor at the centre of the rescuers holds the rope reaching toward the swimmer. A Black figure at the heart of a major history painting of the 1770s was highly unusual.')])

A('MET11081', 'Peaceable Kingdom',
  'A child leads a lion, a leopard, an ox and lambs through a sunlit clearing, while two small children sit at the left. The picture illustrates a prophecy from the Book of Isaiah in which natural enemies live together in harmony, and the chapter number is lettered along the lower edge.\nEdward Hicks, a Quaker preacher from Pennsylvania who earned his living as a sign and carriage painter, made more than sixty versions of the subject. Many viewers read them as a plea for peace within his own community, which split bitterly in 1827 when Hicks sided with his cousin Elias Hicks.',
  [sp(0.57, 0.94, 0.06, 'Lettered source', 'Hicks often painted the biblical source into the picture. Isaiah 11 describes a future in which wolf and lamb lie down together and a little child leads them.'),
   sp(0.55, 0.62, 0.14, 'Sign painter\u2019s animals', 'Hicks trained as a coach and sign painter, and his animals have the firm outlines and flat, readable colour of that trade rather than the shading of academic painting.')])

A('MET11112', 'Camp Fire',
  'A small fire flares in the darkness of a forest camp, lighting a lean-to of poles and branches, a fishing rod and a basket. Almost everything else dissolves into brown shadow, and a figure sits beside the flames.\nWinslow Homer painted woodland sporting scenes after trips to the Adirondack Mountains in the 1870s and 1880s. Night subjects were rare for him, and he builds this one from a few hot passages of orange and yellow set against very dark, thinly brushed ground.',
  [sp(0.54, 0.83, 0.09, 'The fire', 'The blaze is made from short dabs of orange and yellow laid over almost black paint, the one concentrated bright patch in an otherwise murky canvas.'),
   sp(0.27, 0.58, 0.12, 'Anglers\u2019 gear', 'A rod and wicker creel lean against the shelter, signs that the campers are fishermen. Homer himself fished and camped in the Adirondacks.')])

A('MET11127', 'Moonlight, Wood Island Light',
  'Moonlight spills across a restless sea and breaks into silver foam on dark rocks. The sky is a flat grey-black, the water a cold teal, and the whole picture is held together by one bright band of reflected light.\nWinslow Homer made it in 1894 at Prouts Neck, Maine, where he lived and painted the coast from 1883 until his death. George A. Hearn, a New York collector, gave it to the museum in 1911, the year after Homer died, among the earliest Homer oils the institution owned.',
  [sp(0.5, 0.5, 0.15, 'Silver path', 'Homer builds the moon\u2019s reflection with thick, nearly dry strokes of white dragged over the dark water, so the glitter seems to move.'),
   sp(0.25, 0.85, 0.12, 'Prouts Neck rocks', 'The black ledges in the foreground are the granite shore below Homer\u2019s own home and studio, which he converted from a carriage barn and used for the rest of his life.')])

A('MET11134', 'Rainy Day in Camp',
  'Soldiers in grey rubber ponchos huddle around a smoking cooking fire in a muddy camp, with rows of tents, a wagon and a long line of horses stretching into the distance beneath scudding clouds.\nWinslow Homer had travelled with the Union army in 1862 as an artist for Harper\u2019s Weekly, and this oil of 1871 draws on what he saw then. It is one of his first large paintings of the Civil War, and it shows the dull waiting and discomfort of camp rather than battle.',
  [sp(0.42, 0.6, 0.07, 'Gum blankets', 'The hooded capes are waterproof rubber blankets issued to Union soldiers, who also used them as groundsheets and as shelter in wet weather.'),
   sp(0.7, 0.43, 0.07, 'Horse line', 'Armies of the time moved on animals. Long rows of tethered horses and mules, like these stretching toward the horizon, show how large the camp is.')])

A('MET12447', 'Two Girls with Parasols',
  'Two young women in long pale dresses walk beneath trees in dappled sunlight, one holding a pale blue parasol and the other turned toward her. Blue blossoms and loose green leaves surround them in quick, bright strokes.\nJohn Singer Sargent painted it in 1888 or 1889, when he had befriended Claude Monet and was trying out the open-air manner of the Impressionists. The painting stayed in the family and was given to the museum by his sister, Violet, Mrs Francis Ormond.',
  [sp(0.6, 0.22, 0.1, 'Translucent parasol', 'Sunlight passing through the parasol tints the shadow beneath it blue. Painting light as colour, instead of modelling forms in brown shadow, was the Impressionist lesson Sargent was absorbing.'),
   sp(0.2, 0.47, 0.1, 'Blue blossoms', 'The blue blooms at the left are dashed in with a few thick touches. Sargent\u2019s garden pictures of these years pair sketch-like freedom with his trained eye for drawing.')])

A('MET12072', 'Egyptian Woman',
  'A young woman looks straight out of the canvas from beneath a dark head covering, her pale face lit against a warm brown ground. The shoulders and clothing are sketched in broad dark strokes, and bare canvas shows at the lower left.\nJohn Singer Sargent travelled to Egypt in the winter of 1890\u201391, partly to prepare mural decorations for the Boston Public Library, and made oil studies of the people he met. This one remained among his own possessions and was given to the museum by his sister, Mrs Francis Ormond.',
  [sp(0.07, 0.88, 0.06, 'Bare canvas', 'Sargent stopped before covering the whole surface, leaving raw canvas at the corner. It shows that this was a study made for himself, not a finished commission.'),
   sp(0.5, 0.8, 0.18, 'Quick dark strokes', 'The cloak is brushed in with a few long, loaded strokes of near-black. Sargent\u2019s speed here came from years of portrait practice and from wishing to catch a fleeting sitter.')])

A('MET10158', 'Sunrise on the Matterhorn',
  'The summit of the Matterhorn glows salmon pink in the first light, rising from a bank of cloud and mist above dark firs and a quiet green valley. The sun has not yet reached the lower slopes.\nAlbert Bierstadt, famous for enormous views of Yosemite and the Rocky Mountains, also painted the Swiss Alps after visiting Europe, and he used a similar formula here. A dark foreground frames the shining peak, and the cool, hazy middle distance makes the mountain seem still higher.',
  [sp(0.67, 0.3, 0.12, 'Alpenglow', 'The pink flush on the summit is the effect called alpenglow, when low-angled sunrise light strikes only the highest rock while the valleys below are still in shadow.'),
   sp(0.15, 0.7, 0.14, 'Dark firs', 'Tall evergreens at the left set off the glowing peak by contrast. Bierstadt used this device of a dark foreground screen again and again in his Western scenes.')])

A('MET11259', 'Corn Husking at Nantucket',
  'A crowd of men, women and children sit and kneel among heaps of husks and straw in a field, with haystacks and a farm building behind and a few chickens pecking in the foreground. Overcast light gives the whole harvest scene a soft, autumnal feeling.\nEastman Johnson spent summers on Nantucket from the 1870s and painted the island\u2019s harvest work there. Corn husking was often a social event, a \u201cbee\u201d in which neighbours gathered to strip the ears together, and Johnson shows it as shared labour and neighbourly company.',
  [sp(0.58, 0.45, 0.17, 'The husking bee', 'Neighbours gathered to husk a farmer\u2019s corn in an afternoon, working as a group, then often shared a meal or dance. Johnson shows the group packed closely together.'),
   sp(0.38, 0.88, 0.07, 'Chickens', 'Fowl scratch for dropped grain at the front edge, a small piece of farmyard detail that anchors the foreground of the long, shallow scene.')])

A('MET11052', 'Hummingbird and Passionflowers',
  'A small hummingbird perches on a vine of red passionflowers in a hazy, tropical forest, beneath a dead branch hung with moss. Leaves, buds and open blooms spiral up the narrow canvas in a slender, upright composition.\nMartin Johnson Heade travelled to Brazil in 1863 to paint a book of hummingbirds, \u201cThe Gems of Brazil\u201d, which was never published. He kept making pictures of the birds and flowers for the rest of his career, setting them in imagined jungles rather than documented places.',
  [sp(0.52, 0.55, 0.06, 'Brazilian hummingbirds', 'Heade\u2019s hummingbird pictures grew from a Brazilian trip meant to produce an illustrated book. He sold paintings instead, and he often combined birds and flowers that would never grow side by side.'),
   sp(0.3, 0.1, 0.12, 'Mossy branch', 'The grey moss hanging from the bare branch is Spanish moss, a plant more typical of the American South. Heade later settled in Florida, so this setting mixes real places.')])

A('MET11763', 'Old Souvenirs',
  'A cluster of letters, cards, a child\u2019s photograph, a newspaper and a torn blue book are tucked behind pink ribbons on a wooden board, each painted so carefully that it seems to be a real object hung up for use.\nJohn F. Peto of Philadelphia specialised in this kind of trompe-l\u2019\u0153il picture. For decades his pictures were confused with those of his better-known rival William Harnett, and some had Harnett\u2019s name added to them, until scholars separated the two painters\u2019 work in the twentieth century.',
  [sp(0.58, 0.22, 0.08, 'Ribbon rack', 'A lattice of ribbons nailed to a board and stuffed with papers was a common trompe-l\u2019\u0153il setup, used by both Peto and Harnett. The two men were often mistaken for each other.'),
   sp(0.42, 0.45, 0.09, 'Newspaper masthead', 'The folded paper bears a Philadelphia newspaper\u2019s title. Peto lived in and around that city, and his still lifes often use everyday printed matter from his own surroundings.')])

A('MET11160', 'The Last Moments of John Brown',
  'John Brown, the white-bearded abolitionist, steps down from the doorway of the Charles Town jail on his way to the gallows, while soldiers with fixed bayonets guard the way and onlookers crowd in at the right. A woman lifts a small child toward him.\nBrown was hanged in Virginia on 2 December 1859 for his raid on Harpers Ferry. The moment of the kiss to a Black child was a popular legend, probably invented by newspapers, but Thomas Hovenden, an Irish-born painter working in Pennsylvania, took it up and made it the picture\u2019s centre.',
  [sp(0.75, 0.4, 0.07, 'The legend of the child', 'The story that Brown paused to kiss a Black baby on his way to execution was published soon after, but eyewitness accounts do not support it. It became a widely repeated emblem of his cause.'),
   sp(0.12, 0.65, 0.08, 'Armed guard', 'Authorities feared an attempt to free Brown, so about fifteen hundred militia turned out for the hanging. Hovenden gives the guards a stiff, formal row to show how tightly the scene was controlled.')])

A('MET436528', 'Irises',
  'A mass of blue-violet irises bursts from a white pitcher, their sword-shaped green leaves fanning out across a pale ground and a strip of green table. Heavy outlines of deep blue draw each petal and leaf.\nVincent van Gogh painted it in May 1890 in the garden of the asylum at Saint-Rémy, shortly before he left for Auvers-sur-Oise. He admired Japanese colour prints, and their flat colour and strong contours helped shape this picture\u2019s decorative look.',
  [sp(0.42, 0.75, 0.1, 'Japanese outline', 'Van Gogh collected Japanese woodblock prints, and the thick dark outlines around the pitcher and petals come from that influence, setting flat colour against flat colour.'),
   sp(0.35, 0.1, 0.1, 'Single bloom', 'The single iris rising alone above the bouquet echoes the way Japanese flower prints isolate one stem against empty space, giving the dense arrangement a vertical accent.')])

A('MET436524', 'Sunflowers',
  'Two faded sunflower heads lie on a thick, swirling blue ground, one with its back toward us, its petals curling and its seed disc dull orange and green. The picture is signed and dated with the year 1887.\nVincent van Gogh painted it in Paris, before the better-known Sunflowers of Arles. He had learned there about complementary colours, such as blue and yellow, which strengthen each other when set side by side, and this canvas applies the idea with unusual boldness.',
  [sp(0.45, 0.35, 0.14, 'Wilted blooms', 'Van Gogh chose flowers past their best instead of fresh bouquets. The curling, drying petals gave him a range of ochres, yellows and greens to explore in thick paint.'),
   sp(0.3, 0.1, 0.09, 'Blue ground', 'The blue comes in swirling strokes that carry on the movement of the petals. Placing it opposite the yellow flower is the complementary contrast Van Gogh studied in Paris.')])

A('MET436121', 'A Woman Seated beside a Vase of Flowers (Madame Paul Valpin\u00e7on?)',
  'A woman rests her chin on her hand and gazes out of the picture beside a large bouquet of asters, marigolds and other flowers whose colours fill most of the canvas. The sitter has been pushed to the edge, so the flowers rather than the woman dominate.\nEdgar Degas painted it in 1865 while staying with the Valpin\u00e7on family in Normandy. Technical study has shown that he revised the picture, moving the figure toward the side, and he is said to have disliked it enough that it remained in his own studio until after his death.',
  [sp(0.3, 0.3, 0.18, 'The bouquet', 'The flowers are daubed in heavy, separate touches. Degas reworked the canvas and moved the woman aside, turning a portrait into a picture in which the bouquet is the main subject.'),
   sp(0.78, 0.75, 0.1, 'Edge of the table', 'The sitter leans toward the corner of the crowded table. A figure squeezed against the picture\u2019s edge was a typical Degas device, borrowed from Japanese prints and photography.')])

A('MET438417', 'Two Men Contemplating the Moon',
  'Two men in dark coats stand on a hillside path under gnarled trees and watch a crescent moon rise in a violet-brown twilight. One leans toward the other as if pointing something out.\nCaspar David Friedrich painted several versions of this subject, and this later one was bought by the museum in 2000. Friedrich often placed figures with their backs to us, so that the viewer shares their silent looking, and he filled his landscapes with symbols of faith and mortality.',
  [sp(0.46, 0.57, 0.06, 'Crescent moon', 'The thin moon glows through a cleft between roots and rocks. Friedrich often used moonlight and twilight as signs of the hope of an afterlife, in a Romantic spirit rather than a doctrinal one.'),
   sp(0.78, 0.22, 0.14, 'Old oak', 'The twisted bare oak is a tree Friedrich used often. Its roots and broken branches suggest age and loss, while the oak itself was already a German national symbol.')])

A('MET459110', 'Young Girl Bathing',
  'A young woman with long reddish hair sits on a bank at the water\u2019s edge, her head bowed and her hands clasped around her knee, surrounded by feathery greens and blues of reeds and foliage.\nAuguste Renoir returned to the subject of bathers throughout his career. In the 1890s he used thin, soft layers of pink, white and cool green so that the skin seems to merge with its leafy setting, and this canvas comes from the Robert Lehman Collection, given to the museum in 1975.',
  [sp(0.2, 0.45, 0.14, 'Green reflections', 'Renoir lets greens and blues creep into the shadowed parts of the skin. Reflected colour like this was a lasting Impressionist habit that he kept long after other members of the group had moved on.'),
   sp(0.8, 0.87, 0.1, 'White cloth', 'The crumpled white towel, painted in broad creamy strokes, gives the figure a seat and breaks the long flow of pinks into a crisp bright accent.')])

A('MET435922', 'Salisbury Cathedral from the Bishop\u2019s Grounds',
  'The spire of Salisbury Cathedral rises over a lawn and a stream, framed by tall elms, with cows drinking at the water and two small figures walking in the grounds at the left. Clouds drift in a changeable sky.\nJohn Constable painted the first version for his friend John Fisher, Bishop of Salisbury, in 1823 and made several replicas afterward. Fisher is said to have found the original sky too stormy, but Constable, who thought skies were the key to a landscape, kept dramatic weather in later versions.',
  [sp(0.6, 0.35, 0.07, 'The spire', 'At about 123 metres, Salisbury\u2019s is the tallest medieval church spire in England. Constable renders it in a thin vertical line framed by the dark trees on either side.'),
   sp(0.13, 0.8, 0.07, 'Bishop and wife', 'In the original version the two small figures under the trees are the bishop and his wife, so the picture is partly a portrait of Constable\u2019s patron in his own grounds.')])

A('MET435923', 'Stoke-by-Nayland',
  'A church tower peeps out from a Suffolk village at the left, while dark, heavily brushed trees mass at the right under tumbling clouds. Cattle graze in the sunlit field below the church, and a rutted road curves into the foreground.\nJohn Constable made this oil sketch outdoors around 1810 to 1811, in the countryside he grew up in. He returned to the same church tower in a large painting of 1836, but the early sketch has the freedom of work done quickly from direct observation.',
  [sp(0.13, 0.6, 0.08, 'Church tower', 'The tower belongs to St Mary\u2019s at Stoke-by-Nayland, a Suffolk landmark. Constable returned to the same view in a much larger finished painting in 1836.'),
   sp(0.55, 0.25, 0.16, 'Open-air sky', 'The clouds are laid on with broad strokes and scraped paint. Constable sketched skies from nature in this way, and the habit shaped his later six-foot landscapes.')])

A('MET437833', 'Madame Thad\u00e9e Natanson (Misia Godebska, 1872\u20131950) at the Theater',
  'A woman in a bell-sleeved gown sits in a theatre box with a fan in her lap, drawn in quick lines of blue, white and yellow. To the right the sketch dissolves into pale blue contour lines of standing figures, on bare tan cardboard.\nThe sitter, Misia, was married to Thad\u00e9e Natanson, publisher of the avant-garde magazine La Revue blanche. Henri de Toulouse-Lautrec left it unfinished, using thinned oil and chalk on cardboard, a favourite support for his rapid studies.',
  [sp(0.18, 0.47, 0.13, 'Misia in her box', 'Misia Natanson was a celebrated pianist and hostess whose circle included the painters Renoir, Vuillard and Bonnard, as well as Lautrec himself.'),
   sp(0.72, 0.22, 0.16, 'Unfinished lines', 'Faint blue lines at the right sketch in figures on a stage or in the audience. Lautrec often left parts of a cardboard sheet bare, and the tan surface shows through as a ground.')])

A('MET441933', 'Moonlight, Strandgade 30',
  'A tall window with small panes and a panelled door stand in an empty room, and the pale moonlight falls in a pattern of squares across the dark floor. The colours are muted greys, mauves and browns, and no person is in sight.\nVilhelm Hammersh\u00f8i lived at Strandgade 30 in Copenhagen from 1898 to 1909 and painted the apartment\u2019s rooms again and again, often with furniture removed. The museum bought this picture in 2012, as part of its growing collection of Scandinavian painting.',
  [sp(0.55, 0.88, 0.1, 'Window of light', 'The skewed bright panes on the floor are the true subject, and Hammersh\u00f8i has put them in the foreground where the shadow would normally be darkest.'),
   sp(0.8, 0.48, 0.12, 'The closed door', 'Doors and windows appear in many of his pictures of this apartment. He emptied the rooms of furniture before painting them, which adds to the stillness.')])

A('MET437377', 'Madame Arthur Fontaine (Marie Escudier, 1865\u20131946)',
  'A woman in a yellow dress and white lace shawl bends over an embroidery hoop, absorbed in her stitching, with a mass of blue and lilac flowers glowing in a hazy ground behind her. The pastel is soft and smoky, with powdery edges.\nOdilon Redon painted the portrait in 1901. His sitter\u2019s husband, Arthur Fontaine, was a senior French civil servant and a collector and supporter of artists, and he was one of Redon\u2019s friends and patrons.',
  [sp(0.22, 0.57, 0.12, 'Embroidery hoop', 'The white fabric stretched on the hoop is rendered with the bare paper and thick, chalky pastel, so it seems to glow. It is the lightest and most solid thing in the picture.'),
   sp(0.82, 0.2, 0.14, 'Floating flowers', 'Redon surrounded sitters with flowers that look half real and half dreamed, a habit of his late pastels. Here they replace the interior of a room.')])

A('MET436091', 'The Laundress',
  'A heavy-set woman climbs a stairway from the river carrying a huge bundle of washing, while a small child clings to her hand and holds a little pail. Across the water, buildings glow gold in the evening light.\nHonor\u00e9 Daumier was known in his lifetime for newspaper lithographs mocking politicians, and he painted such scenes of working Parisians mostly for himself. Few of his paintings were seen until a big exhibition in 1878, a year before his death, when he was nearly blind and poor.',
  [sp(0.58, 0.5, 0.1, 'The bundle', 'Washerwomen of Paris carried wet linen on their backs up the quay steps. Daumier made them a dignified symbol of the labouring poor, in several versions of this theme.'),
   sp(0.25, 0.22, 0.15, 'Golden quay', 'The far bank is brushed in thin warm yellow over dark ground, so the buildings look lit from behind. The effect gives a rough, unfinished look typical of Daumier\u2019s oils.')])

A('MET437995', 'Roses in a Bowl',
  'Pink, cream and red roses spill from a dark bowl and rest on a plain table in front of a brown ground, each head modelled with soft, thin layers of paint. The bouquet seems to hold its own small pool of light.\nHenri Fantin-Latour painted this in 1883. He had little success with his larger group portraits and was a popular painter of cut flowers, especially in Britain, where dealers and collectors bought them readily and kept him financially secure.',
  [sp(0.28, 0.65, 0.13, 'Petal modelling', 'Fantin-Latour built each rose from translucent glazes of pale pink and cream over a quiet ground, so the petals seem to unfold in layers instead of being drawn with outlines.'),
   sp(0.5, 0.78, 0.1, 'Dark bowl', 'The dark glazed bowl with a gold band makes a deep ground for the pale petals. Fantin-Latour often set light flowers against sombre vessels and brown backgrounds.')])

A('MET438000', 'Three Tahitian Women',
  'Three Tahitian women stand beneath a tree beside a stream. One at the left wears a pale wrap, while the other two, one with flowers in her hair, are shown in orange cloth. The water is patched with pink, yellow and green.\nPaul Gauguin painted it in 1896, during his second stay in Tahiti, where he lived from 1895 to 1901. Like many of his Polynesian pictures, it uses flat zones of unnatural colour instead of describing the scene as an observer would see it.',
  [sp(0.52, 0.7, 0.1, 'Orange cloth', 'The printed cloths worn at the waist are the pareu, a wrapped cotton garment. Gauguin often used its bright pattern to anchor his compositions.'),
   sp(0.3, 0.82, 0.1, 'Coloured water', 'The stream is painted in streaks of pink, yellow and blue-green that do not match real water. Gauguin used colour for mood rather than description.')])

A('MET435963', 'Bacchante by the Sea',
  'A nude woman reclines on a leopard skin spread on a grassy bank, one arm raised behind her head, with a grey sea and a hazy sky stretching away beside her. A ruined tower rises among soft, feathery trees at the left.\nCamille Corot, famous for silvery landscapes, painted figures of nymphs and bacchantes late in life, in 1865. A bacchante is a follower of the wine god Bacchus, and the leopard skin is a traditional attribute of that god and his companions.',
  [sp(0.55, 0.88, 0.08, 'Leopard skin', 'Leopards and leopard skins accompany Bacchus in classical art. Corot uses the pelt to identify the sleeper as a bacchante, not merely a bather.'),
   sp(0.12, 0.2, 0.14, 'Feathery foliage', 'The trees are brushed in soft, feathery strokes of grey-green. This late manner of Corot\u2019s was much copied and forged in his later years.')])

A('MET336043', 'A Moroccan Couple on Their Terrace',
  'A man in a blue waistcoat reclines on cushions beside a seated woman in a brightly coloured costume and elaborate jewellery, on a rooftop terrace with a striped awning, potted plants and walls behind.\nEug\u00e8ne Delacroix made this watercolour during his 1832 trip to Morocco with a French diplomatic mission. The visit gave him a large store of costume and colour studies that he used for the rest of his career in paintings of North African life.',
  [sp(0.53, 0.62, 0.09, 'Costume and jewels', 'Delacroix paid close attention to dress and jewellery on the trip. Studies of this kind fed later oils such as Women of Algiers, though that painting records an Algerian interior.'),
   sp(0.3, 0.6, 0.07, 'Embroidered vest', 'The reclining man wears an embroidered vest over a white shirt. Delacroix filled his Moroccan sheets with such costume details and went on reusing them for decades.')])

A('MET342879', 'Seven Studies of Moroccan Men\u2019s Costume',
  'On a single sheet, Delacroix has drawn turbaned heads, standing figures in long robes and hooded cloaks, and a figure lying curled in red. Pencil is used for most of the outlines, and a few touches of red watercolour mark caps and cloth.\nThe sheet dates from the artist\u2019s 1832 journey to Morocco. He wrote that the white-wrapped men he saw looked like figures from ancient Rome, which helps explain why he treated these dress studies so seriously.',
  [sp(0.68, 0.12, 0.05, 'Red caps', 'The red caps are the only strongly coloured parts of the standing figures. Delacroix often placed a few notes of colour like this to remind himself of the effect.'),
   sp(0.55, 0.83, 0.13, 'Reclining figure', 'A figure in a red robe lies curled at the bottom. Delacroix compared the Moroccans in their wraps to figures out of Greece and Rome, and drew them with that classical drapery in mind.')])

A('MET382625', 'On the Wharfe, Bolton Abbey',
  'A broad, shallow river in Yorkshire runs under massed trees, with a bright rain shower falling on the right and clouds opening above. Pale washes and rich greens suggest a day of changing weather.\nWilliam Callow was an English watercolourist who also worked in France, and he dated and inscribed this sheet in the corner, 30 September 1858. The Wharfe runs through the Bolton Abbey estate, a popular spot for painters and tourists, and the sheet gives the feel of a study made on the spot.',
  [sp(0.15, 0.93, 0.07, 'Inscription', 'Callow noted the place and the exact day on the paper. Dating a sketch to the day was a way of recording the weather and light, which changed every hour.'),
   sp(0.85, 0.28, 0.14, 'Lifted light', 'The pale streaks at the right were made by leaving paper bare or lifting colour away, a common watercolour method to suggest a shaft of rain-lit sunshine.')])

A('MET337309', 'Saint Peter\u2019s Seen From the Pincio, Rome',
  'Under a heavy, rain-streaked sky, the dome of Saint Peter\u2019s rises out of a dark city skyline. The view is painted in soft greys and blue-greys and the foreground is a solid silhouette of roofs and trees.\nHenri-Joseph Harpignies was a French landscape painter who studied in Italy in the 1850s. The Pincio is a hill and public garden in Rome with famous views over the city, and this sheet of 1856 shows how well he could handle atmosphere with only wash and pen.',
  [sp(0.44, 0.52, 0.06, 'Michelangelo\u2019s dome', 'The only building the eye can pick out in the murk is the dome of Saint Peter\u2019s, which Michelangelo designed in the sixteenth century and others completed after his death.'),
   sp(0.7, 0.2, 0.14, 'Slanting rain', 'Fine diagonal lines in the cloud show rain falling toward the city. Harpignies uses a few pen strokes and washes of grey to give the storm its movement.')])

A('MET359577', 'Salisbury Plain with Old Sarum in the distance, Wiltshire',
  'A broad, nearly empty plain of ploughed brown and green ground stretches beneath huge billowing clouds in grey, blue and pink. A lone figure walks across the field, and a low rise marks the horizon far away.\nWilliam Turner of Oxford, who was not related to J. M. W. Turner, made this watercolour between 1835 and 1845. He used scraping and blotting to lift paint, together with gum arabic, to create the soft cloud forms. Old Sarum is the abandoned hilltop site where Salisbury was first settled.',
  [sp(0.5, 0.25, 0.2, 'Lifted clouds', 'The Met describes the technique as reductive: the artist scratched, scraped or blotted pigment off the paper in places to create the light edges of the clouds.'),
   sp(0.28, 0.86, 0.05, 'Lone walker', 'The tiny dark figure gives the plain a sense of scale. Turner of Oxford often used one figure in a wide landscape to emphasise emptiness.')])

A('MET924884', 'Interior View of the Prayer Hall, Djamaa el Kebir',
  'Rows of scalloped arches recede through a pale prayer hall toward a far wall, over a patterned blue, yellow and white band at the floor. A single figure wrapped in a brown cloak sits at the lower right, giving the vast space its scale.\nThe Great Mosque of Algiers was begun in the late eleventh century under the Almoravids, and its multi-lobed arches have long been admired. Olivier Bro de Com\u00e8res, a French artist, drew it with pen and watercolour in the years after France seized Algiers in 1830, and the museum bought the sheet in 2025.',
  [sp(0.45, 0.35, 0.16, 'Scalloped arches', 'The arches\u2019 lobed edges are typical of western Islamic architecture, in which curves are cut again and again into the outline for an intricate, lace-like effect.'),
   sp(0.88, 0.8, 0.09, 'Seated figure', 'A single seated person, wrapped in a hooded cloak, stands for the worshippers or visitors. His small size makes the great mosque\u2019s columns look much taller.')])

A('MET355545', 'Approach to Montevideo, Uruguay',
  'A dark green headland carries domed churches and the walls of a fort above a flat, pale shore, with ships and low buildings strung along the waterfront and a hill across the water. Billowing storm clouds fill the upper half.\nConrad Martens, an English-born landscape painter, later served as artist aboard HMS Beagle, the ship of Charles Darwin\u2019s voyage, and settled in Sydney. This watercolour dates from the early 1830s, when he was recording coasts seen from the sea.',
  [sp(0.11, 0.55, 0.07, 'Domed church', 'The domed building on the headland is probably the cathedral of Montevideo. Martens drew coasts the way sailors saw them, so that towers became landmarks.'),
   sp(0.75, 0.62, 0.07, 'The Cerro', 'The hill on the far side of the bay gave Montevideo its name. It was a landmark long used by ships entering the harbour.')])

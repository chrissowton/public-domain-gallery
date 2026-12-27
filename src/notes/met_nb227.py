# Met batch 227: paintings from the Metropolitan Museum of Art (two hotspots each; thin sourcing).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET10077', 'The Children of Nathan Starr',
  'Four children in a bright, red-carpeted room play with paddles and shuttlecocks, while an older girl in white sits with a book near a tall open window. Beyond the window a small town, a harbour and white sails spread out under a pale sky.\nAmbrose Andrews painted the family in 1835. He was a travelling portraitist, and the stiff, flat shapes and bold colours are typical of the self-taught style of American painters in the early 1800s.',
  [sp(0.53, 0.38, 0.1, 'Town and harbour', 'The open window frames a view of rooftops, a harbour and several sailing boats, so the family is shown with the neighbourhood it lived in.'),
   sp(0.79, 0.27, 0.05, 'Battledore', 'The girl lifts a paddle ready to strike a shuttlecock, one of the popular indoor games for children in the early 1800s.')])

A('MET10175', 'Mrs. David Chesebrough',
  'A woman in a blue-grey silk gown sits with one arm resting on a ledge, wearing pink bows on the bodice and waist and soft lace ruffles at the elbows. Dark leaves and a glowing evening sky fill the space behind her.\nJoseph Blackburn was an English-trained portraitist who worked in the American colonies in the 1750s and 1760s. He was admired for painting silks and lace with a bright, glossy finish, as this portrait of 1754 shows.',
  [sp(0.55, 0.43, 0.07, 'Pink ribbon bows', 'A row of silk bows runs down the front of the bodice, and each one is painted with a pale highlight along its fold.'),
   sp(0.25, 0.62, 0.08, 'Lace sleeve ruffles', 'The layers of lace at the elbow are built up with tiny white strokes, a showpiece of fine fabric painting.')])

A('MET10176', 'Mrs. Samuel Cutts',
  'A woman in a pearl-grey satin gown rests her folded arms on a mossy ledge, a rose-coloured scarf draped across one shoulder. A cluster of grapes and leaves lies beside her hand, and trees and a sunset sky fill the background.\nJoseph Blackburn painted this portrait and the matching one of her husband around 1762 to 1763. The shimmering skirt shows his skill with satin, a talent that won him many commissions in New England.',
  [sp(0.42, 0.4, 0.07, 'Draped scarf', 'The soft pink scarf is pinned with a dark bow on the shoulder, a small fashion accent against the pale gown.'),
   sp(0.78, 0.5, 0.07, 'Grapes and leaves', 'A bunch of dark grapes and autumn leaves lies on the ledge, a still life placed beside her hand.')])

A('MET10177', 'Samuel Cutts',
  'A man in a powdered wig and a dove-grey suit with a long row of buttons sits beside a table covered in green velvet, holding a quill over a sheet of paper. Behind him a window opens on a glowing pink sunset over water, and a red curtain hangs at the right.\nJoseph Blackburn painted this about 1762 to 1763, as a companion to the portrait of his wife. The paper and the quill suggest that the sitter was a man of business.',
  [sp(0.1, 0.58, 0.08, 'Quill and letter', 'His pen rests over a half-written letter on the table, a sign of correspondence and trade.'),
   sp(0.14, 0.15, 0.1, 'Sunset over water', 'The window shows a pink evening sky above a bay, which hints at a harbour town and its trade.')])

A('MET10210', 'Emma Homan',
  'A small child in a ruffled white cap and a brown dress stands in front of a pink rose bush, holding out a rose, while a tabby kitten climbs the branches at her side. Red shoes peep out beneath a lace-trimmed petticoat.\nJohn Bradley painted this around 1844. Flat shapes, sharp outlines and a bright pattern on the dress and carpet are typical of folk portraiture in the United States.',
  [sp(0.17, 0.58, 0.08, 'Climbing kitten', 'The kitten clings to the bush and reaches for the flowers, a playful touch that appears in no other part of the picture.'),
   sp(0.56, 0.76, 0.1, 'Flowered hem', 'A band of small pink flowers and leaves is painted around the hem of the dress with great care.')])

A('MET10976', 'The Crossing Sweeper',
  'A barefoot girl in a red patterned skirt drinks from a tin cup at a cast-iron street fountain, with a worn straw broom leaning beside her. A park behind an iron fence shows a few tiny figures on the grass.\nSeymour Joseph Guy, an English-born painter who worked in New York, painted this in the 1860s. A crossing sweeper cleared the street for pedestrians and hoped for a few coins, so the broom identifies the child at once.',
  [sp(0.67, 0.5, 0.07, 'Spoon on a chain', 'A spoon hangs from a chain beside the fountain, so people who passed could drink from the same spoon.'),
   sp(0.7, 0.86, 0.08, 'The broom', 'The broom is the sweeper\'s tool, and the bristles are painted loosely against the wet paving.')])

A('MET11007', 'Mountain Range',
  'The peaks of a mountain range glow salmon-pink in the last light of the day above a dark mass of forest. A band of orange and pink cloud stretches across a deep teal sky, and still water lies in the foreground.\nJames M. Hart painted this small study in the early 1850s. It is a quick record of a short-lived effect of light, painted directly with bold colour.',
  [sp(0.47, 0.37, 0.09, 'Glowing summit', 'The sun lights only the highest part of the range, and the rest of the mountain falls into cool shadow.'),
   sp(0.5, 0.12, 0.1, 'Pink clouds', 'The clouds pick up the same warm tones as the peak, which ties the sky and mountain together.')])

A('MET11088', 'A Study of Trap Rock (Buttermilk Falls)',
  'Large boulders and fallen logs tumble down a wooded ravine, with a thin ribbon of water slipping out of a dark opening. Sunlight comes through yellow-green foliage at the top, and a tiny figure sits among the rocks.\nJohn Henry Hill made this small, finely detailed oil in 1863. He was influenced by John Ruskin\'s idea that painters should look closely at rocks and plants, and he drew every crack and mossy ledge.',
  [sp(0.41, 0.42, 0.07, 'Trickling waterfall', 'A narrow fall of water slips from a dark hollow in the rock, and it gives the picture its name.'),
   sp(0.74, 0.8, 0.05, 'Tiny sitter', 'A small seated figure near the fallen log gives a scale to the boulders.')])

A('MET11287', 'On to Liberty',
  'A group of women, men and children hurry along a path through a forest, the women carrying bundles wrapped in bright cloth on their heads and holding small children. Warm light falls across the clearing ahead, and some figures wait on the road in the distance.\nTheodor Kaufmann, a German-born painter in New York, painted this in 1867. It appears to show a family fleeing slavery during the Civil War, and he made it soon after the war ended.',
  [sp(0.45, 0.28, 0.09, 'Bundles on their heads', 'The women carry their belongings in bright striped bundles, which are the strongest colour in the picture.'),
   sp(0.87, 0.47, 0.07, 'Figures on the road', 'A few small figures stand where the path meets the road in the distance, which gives the sense that the group is heading toward something unknown.')])

A('MET11710', 'Margaret Strachan (Mrs. Thomas Harwood)',
  'A young woman in a golden-yellow silk dress with a sheer lace collar sits with her hand resting on a table, against a very dark background. Tiny gold flowers are pinned in her hair and a light-blue ribbon falls at the back.\nCharles Willson Peale painted this around 1771, when he was working in Annapolis, Maryland, and the sitter was the wife of a local man. The smooth gold dress against the dark ground is typical of his portraits of the time.',
  [sp(0.39, 0.08, 0.07, 'Gold hair ornament', 'A small cluster of gold flowers sits on top of her hair and is the only jewellery.'),
   sp(0.48, 0.55, 0.09, 'Gauze collar', 'The thin, almost see-through fabric over the bodice is painted with soft grey-blue touches over the yellow silk.')])

A('MET11712', 'Mrs. Samuel Mifflin and Her Granddaughter',
  'A grandmother in a lace cap and cream silk shawl sits with an arm around her young granddaughter, who stands at her knee in a pink dress. Together they hold a folded sheet of paper, and a blue quilted petticoat fills the lower part of the picture.\nCharles Willson Peale painted this double portrait between 1777 and 1780, while he was based in Philadelphia. The soft light and the shimmering fabrics were his specialities.',
  [sp(0.38, 0.7, 0.07, 'Shared sheet of paper', 'Both sitters hold a single sheet, a way of showing the lesson passed from one generation to the next.'),
   sp(0.55, 0.88, 0.1, 'Quilted petticoat', 'The blue petticoat is stitched in a diamond pattern, and the artist painted each stitch and highlight.')])

A('MET12799', 'Spring',
  'A girl in a white off-the-shoulder dress and a huge straw hat sits in a garden, threading a garland of small flowers. A white stone urn stands at the upper left, and a fringed shawl embroidered with flowers lies across her lap.\nCephas Giovanni Thompson painted this allegory in 1838. The figure represents the season of the title, and the pale, glowing light fits the theme of fresh growth.',
  [sp(0.3, 0.58, 0.09, 'Flower garland', 'The garland of pink and blue blossoms she is making stands for the season, and the flowers are painted with delicate care.'),
   sp(0.1, 0.14, 0.06, 'Stone urn', 'A large classical urn at the upper left is a garden ornament that sets the scene in a landscaped park.')])

A('MET13060', 'The Cup of Love',
  'A nude woman with long red hair stands with her back to the viewer, a red cup raised in her hand, while a dark-skinned young man leans against a stone bench behind her. At the right a winged boy with a bow holds out a glass sphere against a mountain landscape.\nElihu Vedder painted this symbolic scene in 1887 while living in Rome. He often combined classical imagery with a dreamy, mysterious mood.',
  [sp(0.57, 0.12, 0.06, 'Red cup', 'The raised red cup gives the picture its title and is the brightest note against the blue sky.'),
   sp(0.72, 0.29, 0.06, 'Glass sphere', 'The winged boy holds a transparent ball that reflects the sky, a symbol that Vedder left unexplained.')])

A('MET13181', 'Fruit',
  'A leafy branch hangs against a dull brown wall with pale green fruit, while a red fruit and two green apples rest on a white cloth below. The paint is applied thinly and quickly, so the leaves look half-dissolved into the background.\nJulian Alden Weir painted this around 1888. He was one of the early American painters to take up French Impressionism, and the picture treats a simple subject as an exercise in tone and brushwork.',
  [sp(0.4, 0.82, 0.08, 'Red fruit on the cloth', 'The strong red fruit is the one saturated colour in the picture, and it stands out against the white cloth and the brown wall.'),
   sp(0.1, 0.9, 0.08, 'Folded white cloth', 'The cloth is built from thick strokes of white and blue-grey that look like snow, a study in the shadows of white.')])

A('MET13345', 'A Bit of War History: The Contraband',
  'A man in a worn tan coat and trousers lifts his hat and smiles, a small bundle tied in a bright cloth in his other hand. Behind him an army office has a drum inside the doorway, a rifle leans on a chair at the right, and a sign for the Provost Marshal\'s office hangs on the wall.\nThomas Waterman Wood painted this in 1865 as the first of three scenes about a Black soldier. In the Civil War the word contraband was used for people who escaped slavery to Union lines.',
  [sp(0.55, 0.61, 0.07, 'Bundle of belongings', 'The small cloth bundle holds everything he owns, which shows he has just arrived with nothing else.'),
   sp(0.22, 0.6, 0.06, 'Drum in the doorway', 'A snare drum can be glimpsed in the dark doorway, a clue that the building is a recruiting office.')])

A('MET13346', 'A Bit of War History: The Recruit',
  'A soldier in a blue Union overcoat stands in an army office with a rifle on his shoulder and a pistol at his belt, a medal pinned on his chest. A small flag is pinned to the plaster wall and newspapers lie on a rush-seated chair.\nThomas Waterman Wood painted this in 1866 as the second of his three scenes. The series shows one Black soldier in three stages, and this is the moment he has joined the army.',
  [sp(0.81, 0.19, 0.06, 'Small flag', 'A little American flag pinned to the wall points to the cause he has joined.'),
   sp(0.9, 0.82, 0.07, 'Newspapers on a chair', 'Folded newspapers lie on the chair, a quiet reminder of the war news the soldier read before he enlisted.')])

A('MET13349', 'Still Life: Peaches and Grapes',
  'A blue-and-white bowl heaped with ripe peaches stands on a wooden table beside a bunch of green and purple grapes and a leafy branch. A knife and a peeled peach with its stone showing lie in the front.\nJohn A. Woodside, a Philadelphia painter who also decorated signs, made this around 1825. The crisp outlines and the careful rendering of the fruit follow the American tradition of the still life.',
  [sp(0.55, 0.66, 0.08, 'Patterned bowl', 'The bowl\'s rim is decorated with a blue pattern of repeating shapes, which is painted in careful detail.'),
   sp(0.45, 0.85, 0.08, 'Peeled peach and knife', 'The skinned peach, its stone and the knife show that someone was just about to eat, which adds a touch of everyday life.')])

A('MET13452', 'An Incident of Whaling',
  'A whaling ship sits trapped among big jagged icebergs in a golden Arctic light, with small boats and crewmen on the ice at the left. Pale blocks of ice crowd the water in front, and a low brown coast shows at the far right.\nWilliam Bradford painted this in the 1880s. He made several voyages to the Arctic and became known for his meticulous pictures of ice, which were often sold to British and American collectors.',
  [sp(0.35, 0.55, 0.1, 'Ship in the ice', 'The three-masted ship looks very small beside the ice, a vivid sign of the dangers whalers faced in northern waters.'),
   sp(0.13, 0.78, 0.08, 'Crew and boats', 'Small figures and a pair of boats on the ice at the left suggest that the men are hauling or repairing equipment.')])

A('MET20768', 'The Thomas Hunt and the America',
  'Two vessels cross a dark, choppy sea under a stormy sky: a white paddle steamer with a tall black funnel, and a racing schooner with its sails full and an American flag flying. Their names appear on the paddle housing and the long streamer.\nJames Bard painted this in 1852, and he specialised in ship portraits for owners and builders. The famous yacht America had won a cup in England the year before, and the picture takes advantage of her fame.',
  [sp(0.43, 0.66, 0.07, 'The steamer\'s name', 'The words THOMAS HUNT are painted on the paddle wheel box so the ship could be identified at a glance.'),
   sp(0.89, 0.24, 0.07, 'Pennant', 'A long streamer at the top of the schooner\'s mast carries the word AMERICA.')])

A('MET20888', 'Preparing for Christmas (Plucking Turkeys)',
  'Three men gather around a trestle table in a farmyard in the snow, plucking turkeys while two more birds hang from the barn wall. A black iron cauldron stands over a fire at the right, with a farmhouse and a bare tree in the cold distance.\nFrancis William Edmonds painted it in 1851. He was a New York banker who painted scenes of ordinary life in his spare time, and the details of the barn boards and the hanging birds are carefully done.',
  [sp(0.65, 0.3, 0.08, 'Hanging turkeys', 'Two birds hang by their feet from a nail in the barn wall, and they show the work at the table is just the next step.'),
   sp(0.82, 0.7, 0.07, 'Iron cauldron', 'The black pot at the right stands ready for the hot water used to loosen the feathers.')])

A('MET694642', 'The Trees, Early Afternoon, France',
  'A great rounded cluster of trees dominates a broad green meadow under a soft sky of blue and pale cloud, with a low, hazy horizon and a very small figure resting on the grass. A fallen log lies at the right, and the colours are warm and slightly muted.\nWilliam A. Harper, a Canadian-born American painter, made this about 1905 in France. Its thick, soft strokes follow the manner of the Barbizon painters.',
  [sp(0.5, 0.3, 0.15, 'Billowing tree mass', 'The trees are painted as a single deep-green shape with the light touching only the edges, much like the French landscape painters Harper admired.'),
   sp(0.4, 0.86, 0.04, 'Lone figure', 'A tiny figure in the meadow below the trees gives scale to the tree and the open field.')])

A('MET816789', 'Sky – Northern Cuba',
  'A huge white cumulus cloud billows up beside a tall, slender palm in a vast blue sky streaked with wisps of high cloud. Only a thin strip of low brown and green land runs along the bottom.\nCharles DeWolf Brownell painted this oil sketch in Cuba around the 1850s and 1860s. The picture is almost entirely sky, which suggests he was studying clouds and light, not making a finished scene.',
  [sp(0.47, 0.76, 0.08, 'Windblown palm', 'The tall palm leans slightly, its crown is blown to one side, which gives a sense of the breeze.'),
   sp(0.72, 0.4, 0.15, 'Towering cloud', 'The cloud mass is built up with thick, creamy paint, and the shadows are tinted with pale blue and pink.')])

A('MET816791', 'Ingenio, San Martín, Cuba',
  'A wide, flat field of bright green stretches under a pale sky of long, low clouds, with royal palms standing alone in the distance. A small figure walks along a dirt path at the lower right.\nCharles DeWolf Brownell made this small oil sketch in Cuba in the middle of the 1800s. An ingenio was a sugar estate, so the green field is probably planted with cane.',
  [sp(0.44, 0.7, 0.07, 'Royal palms', 'The slim palms rise from the flat horizon like markers, and they show how large the estate is.'),
   sp(0.87, 0.9, 0.05, 'Figure on the path', 'A tiny walker at the right edge is the only sign of people in the landscape.')])

A('MET436545', 'Manuel Osorio Manrique de Zuñiga (1784–1792)',
  'A small boy in a bright red suit with a wide silver sash and lace collar holds a string tied to a magpie, while three cats stare at the bird from the shadows. A cage of finches stands at the right, and a line of lettering at the bottom gives the boy\'s name.\nGoya painted this in 1787 to 1788 for a noble family in Madrid. The cats and the bird are often read as hints of danger, though the picture does not explain them.',
  [sp(0.2, 0.82, 0.07, 'Magpie with a card', 'The magpie holds a small card in its beak, which carries the painter\'s name.'),
   sp(0.72, 0.72, 0.09, 'Cage of finches', 'The cage is filled with small birds, and it makes a second, cheerful pet beside the magpie that the cats are watching.')])

A('MET436838', 'The Fortune-Teller',
  'An old woman in a striped robe and a white headdress studies the palm of a young man in a rich olive jerkin and a feathered hat, while three women crowd close around him. Their eyes flick sideways, and a hand moves at his waist.\nGeorges de La Tour painted it probably in the 1630s. The scene is usually read as a trick, in which the women distract a naive young man while they steal from him, and the cool, smooth faces are typical of the artist.',
  [sp(0.24, 0.77, 0.07, 'Hands at his waist', 'At the left, a woman\'s hand reaches toward the young man\'s belt, and it supports the reading that the group is robbing him.'),
   sp(0.88, 0.78, 0.09, 'Patterned robe', 'The old woman\'s robe is made of layered stripes and woven flowers in orange, green and grey, painted in detail that is rare in a scene so focused on the faces.')])

A('MET436131', 'Bather Stepping into a Tub',
  'A nude woman seen from behind bends to step over the rim of a shallow tub, one arm resting on its blue edge. The warm orange and peach walls and a white towel at the right are drawn with layers of crossing chalk strokes.\nEdgar Degas made this pastel about 1890. In his late years he returned again and again to women washing and drying themselves, and he drew them from unusual, unposed angles.',
  [sp(0.15, 0.6, 0.1, 'Blue tub edge', 'The cool blue and violet strokes of the tub contrast with the warm skin and give the pastel its main colour accent.'),
   sp(0.8, 0.87, 0.09, 'White towel', 'The towel is laid in with broad, pale strokes of white, grey and lilac.')])

A('MET436164', 'Three Jockeys',
  'Three jockeys in coloured silks ride across a green field, one in orange and white leaning forward on a chestnut horse in the foreground, and two more in blue and yellow behind. Heavy strokes of green and violet fill the grass, and a sunset sky glows behind a wooded hill.\nEdgar Degas drew this in pastel around 1900, late in his career, when his eyesight had weakened. He returned to racehorses all his life, and the bold, coarse strokes here suit the speed.',
  [sp(0.32, 0.36, 0.08, 'Orange silks', 'The jockey\'s orange jacket and red-checked saddlecloth form the brightest patch in the pastel.'),
   sp(0.5, 0.82, 0.1, 'Hatched grass', 'The grass is made from separate green and violet strokes laid in different directions, which keeps the surface lively.')])

A('MET442488', 'The Agony in the Garden',
  'In a dark garden at night, a kneeling figure of Christ prays on a rocky mound while an angel swoops in from the left, and a crowd of small cherubs gathers in a burst of warm light above. Three apostles lie asleep in the shadow below.\nNicolas Poussin painted it in 1626 to 1627, in the early years of his time in Rome. It is a small, intimate picture whose drama comes entirely from the contrast between light and dark.',
  [sp(0.55, 0.82, 0.13, 'Sleeping apostles', 'The three disciples sleep on the ground in the lower right, contrasting with Christ praying above, as the Gospel story tells.'),
   sp(0.6, 0.16, 0.12, 'Host of cherubs', 'A swarm of small angels glows in the cloud at the top, and the light from them is the main light in the picture.')])

A('MET435743', 'The Dispatch of the Messenger',
  'A young shepherd in a straw hat lies back in a grove beside a stream, his arm stretched out to send a small white thing into the air. His dog watches from the lower left, and bagpipes, a basket and a couple of sheep lie scattered around him.\nFrançois Boucher painted it in 1765 in an oval format. The pastoral mood and the pretty details are typical of his late work, and the title suggests a love letter sent with a bird.',
  [sp(0.26, 0.84, 0.07, 'Watchful dog', 'The dog fixes its eyes on the boy\'s gesture, so the viewer follows its look toward the action.'),
   sp(0.14, 0.24, 0.05, 'Perched bird', 'A small white bird sits on the roof at the upper left, probably the messenger that the title refers to.')])

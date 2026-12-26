# Batch 180: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA147838', 'Return to Nazareth', "The young Jesus walks between Mary and Joseph on the road home from Egypt, while small angels watch from beneath a palm.\nConti trained in Rome and made his career in Florence. Strong light falls on the child's pink robe, so that he leads the eye even as his parents bend over him in shadow.", [
    sp(0.414, 0.647, 0.09, 'The child', 'He looks upward and spreads his hands as he steps forward.'),
    sp(0.665, 0.438, 0.11, 'Joseph', 'Leaning on his staff, the old man stoops protectively beside the boy.'),
], ['Cleveland Museum of Art: Return to Nazareth', 'https://clevelandart.org/art/1974.2'])
A('CMA108809', 'Wood Interior', 'Slender trunks rise through a pale green haze, and a narrow brook trickles over a carpet of fallen leaves.\nCarlsen, born in Denmark and long active in America, was admired for his delicate, luminous surfaces. There is no figure and no dramatic event, only filtered light and a mood of quiet retreat.', [
    sp(0.43, 0.835, 0.08, 'The brook', 'A thin winding channel leads the eye gently into the wood.'),
    sp(0.813, 0.313, 0.11, 'Tall trunk', 'Its silvery bark is one of the few firm shapes in the soft light.'),
], ['Cleveland Museum of Art: Wood Interior', 'https://clevelandart.org/art/1926.488'])
A('CMA443541', 'Lucy', 'A young woman in a broad black hat and dark coat stands before a snowy landscape under a low moon.\nBohm painted this portrait on a visit to Cleveland. The sitter had once turned down his proposal of marriage. Her dark silhouette stands out boldly against the cool blues and whites behind.', [
    sp(0.426, 0.23, 0.08, 'Calm face', 'She turns slightly towards us with a composed, direct look.'),
    sp(0.416, 0.105, 0.1, 'The great hat', 'A wide black brim with plumes crowns the fashionable figure.'),
], ['Cleveland Museum of Art: Lucy', 'https://clevelandart.org/art/2021.148'])
A('CMA166780', 'Study for "Antiochus and Stratonice"', "A young prince lies weak in bed as a doctor takes his pulse and the king enters with his bride.\nThe doctor has guessed the cause of the illness: secret love for Stratonice. Batoni arranges the story like a stage scene, with gestures that make each person's part clear. Deep red curtains frame the scene.", [
    sp(0.397, 0.348, 0.09, 'The sick prince', 'Pale and reclining, Antiochus is the quiet centre of the drama.'),
    sp(0.765, 0.278, 0.09, 'Stratonice', 'Her bright gown and crown draw the eye as she advances.'),
], ['Cleveland Museum of Art: Study for "Antiochus and Stratonice"', 'https://clevelandart.org/art/2008.69'])
A('CMA166508', 'Woman Sleeping in a Landscape with a Letter', "A woman in white lies on the grass beneath a willow, a letter beside her, with a tomb among poplars behind.\nThe subject probably comes from an English novel then popular in France. Gaillot's smooth finish and cool light leave it unclear whether she sleeps, grieves or worse. The stillness is complete and strange.", [
    sp(0.232, 0.681, 0.08, 'Closed eyes', 'Her face is turned up, utterly still against the dark ground.'),
    sp(0.794, 0.560, 0.1, 'The tomb', 'A pyramid monument among tall trees explains the mood of mourning.'),
], ['Cleveland Museum of Art: Woman Sleeping in a Landscape with a Letter', 'https://clevelandart.org/art/2008.289'])
A('CMA162090', 'Beach Study', 'Bathers in dark costumes and red caps bob and splash in shallow, foaming surf.\nPotthast spent many summers painting holiday crowds on the American coast. This small study, on the back of another painting, sets down movement with thick, rapid dabs and hardly any drawing. The paint itself seems to surge like water.', [
    sp(0.427, 0.473, 0.08, 'Wading figure', 'A bather in a red cap bends against the incoming water.'),
    sp(0.498, 0.844, 0.12, 'Foam', 'Broad strokes of cream and green describe the churning shallows.'),
], ['Cleveland Museum of Art: Beach Study', 'https://clevelandart.org/art/2001.41.b'])
A('CMA162089', 'In the Surf', 'A girl in a yellow blouse and red hat sits on the sand, watching a crowd of bathers in the waves.\nPotthast loved the colour and bustle of summer by the sea. Thick paint and clear, bright hues make the spray and sunshine feel immediate. Lines of white surf run across the view.', [
    sp(0.437, 0.526, 0.07, 'Red hat', 'The brightest accent in the picture marks the watching girl.'),
    sp(0.712, 0.5, 0.08, 'Bather', 'A tall figure in dark costume stands where the waves break.'),
], ['Cleveland Museum of Art: In the Surf', 'https://clevelandart.org/art/2001.41.a'])
A('CMA173657', 'Morning in New England', 'Cattle rest and drink by a winding stream, with a village spire and low hills in the soft distance.\nHart, born in Scotland, belonged to the Hudson River school and became popular for scenes with cows. Calm light and careful detail present the countryside as settled and prosperous. The sky fills much of the canvas.', [
    sp(0.305, 0.73, 0.09, 'Drinking cattle', 'Animals stand at the edge of the water below the tall trees.'),
    sp(0.471, 0.419, 0.07, 'Church spire', 'A thin steeple marks the village beyond the meadows. It is very small.'),
], ['Cleveland Museum of Art: Morning in New England', 'https://clevelandart.org/art/1915.694'])
A('CMA139815', 'View of a Lake', 'A still lake lies between wooded hills under a heavy, bright sky, with tiny sails on the water.\nDoughty taught himself to paint and was one of the first Americans to make a living from landscape. Muted greens and greys give the scene a tranquil, reflective air. No wind stirs the surface.', [
    sp(0.433, 0.763, 0.06, 'Hunters', "Two small figures with a dog pause at the water's edge."),
    sp(0.488, 0.668, 0.08, 'Sails', 'Little white triangles show boats far across the lake. The water is calm.'),
], ['Cleveland Museum of Art: View of a Lake', 'https://clevelandart.org/art/1963.574'])
A('CMA138360', 'Landscape with Venus and Adonis', 'A vast blue-green valley with castle and town opens beyond dark woods, where small figures sit in the foreground.\nVenus tries to keep her mortal lover from the hunt that will kill him. Coninxloo, a pioneer of forest landscape, gives the setting far more space than the story. Distant hills fade into cool blue.', [
    sp(0.173, 0.88, 0.07, 'The lovers', 'The goddess and Adonis are tucked into the shadows below the trees.'),
    sp(0.753, 0.616, 0.11, 'Castle', 'A fanciful Northern fortress rises above the valley. Its towers rise high.'),
], ['Cleveland Museum of Art: Landscape with Venus and Adonis', 'https://clevelandart.org/art/1962.293'])
A('CMA134862', 'Marine', 'A broad expanse of grey water and sky, with a distant sail and a low pier.\nChase painted several spare harbour views like this one. The composition is almost empty, and long horizontal strokes of closely related tones carry the whole effect of a dull, quiet day. It is quietly bold.', [
    sp(0.604, 0.476, 0.07, 'Lone sail', 'The small brown shape is the chief point of interest.'),
    sp(0.183, 0.512, 0.1, 'Pier', 'A dark line of posts reaches in from the left.'),
], ['Cleveland Museum of Art: Marine', 'https://clevelandart.org/art/1957.422'])
A('CMA95266', 'Portrait of Charles I (1600–1649)', 'The king, in slashed rose silk, lace collar and blue ribbon, extends a hand towards someone beyond the edge.\nThis is a fragment of an old copy after Van Dyck. The full composition showed Charles with Queen Henrietta Maria, which explains his gesture. The brilliant costume shows the skill that made the original so admired.', [
    sp(0.549, 0.282, 0.08, 'The king', 'The pointed beard and long hair made his image instantly recognisable.'),
    sp(0.868, 0.783, 0.07, 'Open hand', 'It reaches towards the queen, who is missing from this portion.'),
], ['Cleveland Museum of Art: Portrait of Charles I (1600–1649)', 'https://clevelandart.org/art/1916.1039'])
A('CMA97189', 'Landscape with Travelers', 'Travellers cross a small bridge in a shaded valley, with a tower at the right and blue hills beyond.\nSwanevelt, a Dutch painter long settled in Rome, shared a house for a time with Claude Lorrain. Golden light and filigree foliage give the Italian countryside an idyllic calm. Trees frame the view on both sides.', [
    sp(0.282, 0.755, 0.07, 'On the bridge', 'A small figure with animals crosses the stream. He moves slowly.'),
    sp(0.915, 0.544, 0.1, 'Old tower', 'The tall building frames the composition at the right. It overlooks the valley.'),
], ['Cleveland Museum of Art: Landscape with Travelers', 'https://clevelandart.org/art/1916.823'])
A('CMA95196', 'The Umbrian Valley, Italy', 'Tall cypresses stand on a hillside above a village church and a broad violet plain.\nGottwald, born in Austria, was a leading teacher in Cleveland and spent summers in Italy. Small touches of clear colour record the shimmering distance of Umbria in summer. A river winds through the fields far below the hill.', [
    sp(0.508, 0.22, 0.11, 'Cypresses', 'Their dark upright crowns break the long horizon. They rise like flames.'),
    sp(0.327, 0.353, 0.07, 'Bell tower', 'The pale stone of a church catches the sun below.'),
], ['Cleveland Museum of Art: The Umbrian Valley, Italy', 'https://clevelandart.org/art/1915.88'])
A('CMA103997', 'The Venetian Girl', 'A girl with loose black hair and a red cap holds a shallow brass bowl of fruit.\nDuveneck loved Venice and painted there during several stays. Trained in Munich, he uses rich darks and bold, fluid brushwork, letting the face and white sleeves emerge from the gloom. The background is a warm, streaked brown.', [
    sp(0.531, 0.23, 0.08, 'Direct gaze', 'Her frank look holds the viewer from under the small red cap.'),
    sp(0.413, 0.835, 0.07, 'Brass bowl', 'Lemons and grapes glow faintly on the polished tray. She holds it low.'),
], ['Cleveland Museum of Art: The Venetian Girl', 'https://clevelandart.org/art/1922.173'])
A('CMA153368', 'A Rooster and Turkey Fighting', 'A rooster leaps with spread wings at a turkey, while hens and chicks scatter in a grand garden.\nHondecoeter was celebrated for lively paintings of birds. The swirl of feathers is set against calm statues and buildings, and a canvas like this would have hung in a wealthy Amsterdam house.', [
    sp(0.59, 0.346, 0.11, 'The rooster', 'Flung into the air, it attacks with wings and claws.'),
    sp(0.921, 0.868, 0.08, 'Chicks', 'The little birds huddle away from the quarrel. One hen looks on.'),
], ['Cleveland Museum of Art: A Rooster and Turkey Fighting', 'https://clevelandart.org/art/1986.59'])
A('CMA149423', 'Portrait of a Man', 'A man with powdered grey hair and side whiskers wears a dark uniform with a high collar and gold braid.\nBeechey was a successful London portraitist and painter to Queen Charlotte. The coat is probably naval, and the smooth, elegant handling lends the sitter a slightly distant air. A plain dark ground sets him off.', [
    sp(0.508, 0.313, 0.08, 'The face', 'Softly modelled features turn away with a calm, detached expression.'),
    sp(0.417, 0.790, 0.1, 'Gold braid', 'Bright bars across the chest mark the rank of the wearer.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1978.75'])
A('CMA173181', 'Autumn Scene in the Adirondacks', 'Trees ablaze with autumn colour arch over a tumbling stream and frame a pale opening of sky.\nWilliam Hart, a member of the Hudson River school, painted several views arranged in this way. Deer lurk in the shadows at the left, a rare addition in his work. The water reflects the warm colours.', [
    sp(0.501, 0.25, 0.11, 'Opening', 'The bright gap in the leaves draws the eye into the distance.'),
    sp(0.225, 0.751, 0.08, 'Hidden deer', 'An animal stands almost unseen near the water. It is easy to miss.'),
], ['Cleveland Museum of Art: Autumn Scene in the Adirondacks', 'https://clevelandart.org/art/1915.685'])
A('CMA173665', 'Orchid Blossoms', 'A large pale orchid hangs before misty tropical mountains, while a tiny hummingbird perches below.\nHeade travelled to Central and South America and painted many pictures of flowers and birds in their surroundings. Seen very close, the bloom seems enormous against the hazy distance. Leaves and seed pods hang beside the flower.', [
    sp(0.582, 0.376, 0.11, 'The orchid', 'Ruffled petals and a purple-veined lip are described with care.'),
    sp(0.336, 0.856, 0.05, 'Hummingbird', 'The small bird rests on a twig at the lower left.'),
], ['Cleveland Museum of Art: Orchid Blossoms', 'https://clevelandart.org/art/1915.461'])
A('CMA169673', 'Landscape with Hunters', 'Hunters and their dogs rest on a sandy track beneath a high bank crowned with trees.\nWijnants specialised in Dutch dune landscapes. Warm evening light picks out the bare sand, broken fences and foliage, leading the eye from the figures to the far plain. The sky is broad, with soft rolling clouds.', [
    sp(0.447, 0.752, 0.08, 'Hunting party', 'Men and dogs gather in the middle of the path.'),
    sp(0.712, 0.476, 0.1, 'Sandy bank', 'The pale slope catches the light and rises steeply. Trees crown its top.'),
], ['Cleveland Museum of Art: Landscape with Hunters', 'https://clevelandart.org/art/2011.48'])
A('CMA136610', 'Portrait of William Leete Stone', 'A man seated at a table pauses with his quill over a sheet of paper and looks up in thought.\nStone was a New York writer and newspaper editor who spoke out against slavery. Page shows him at work, with a strong light on the face and white neckcloth. The dark coat blends into the shadow.', [
    sp(0.519, 0.25, 0.09, 'Upward look', 'His lifted eyes suggest a writer searching for the next phrase.'),
    sp(0.182, 0.751, 0.08, 'Quill', 'The feather pen is poised over the page. A letter is begun.'),
], ['Cleveland Museum of Art: Portrait of William Leete Stone', 'https://clevelandart.org/art/1961.171'])
A('CMA93239', 'Still Life', 'A bottle, a broad bowl, eggplants, lemons and a knife crowd a tilted tabletop with a dark cloth.\nDickinson combines the lessons of Cézanne with the crisp edges of American modernism. Curves and straight lines are balanced carefully, while a chair is barely sketched behind. The colours are mostly muted browns, greys and white.', [
    sp(0.203, 0.409, 0.07, 'Bottle', 'Its tall brown form gives the arrangement a firm upright.'),
    sp(0.529, 0.613, 0.09, 'Eggplant', 'The glossy dark fruit sits at the centre of the white bowl.'),
], ['Cleveland Museum of Art: Still Life', 'https://clevelandart.org/art/1926.1664'])
A('CMA134863', 'Gray Day on the Bay', 'Small boats rest on flat water, with a long breakwater and a busy, hazy shoreline beyond.\nChase painted the working harbour around New York in closely matched greys. Smoke and cloud merge, giving an unglamorous industrial view a quiet beauty. The wide expanse of water fills most of the panel and mirrors the dull sky above it.', [
    sp(0.651, 0.567, 0.07, 'Moored boat', 'The nearest craft is the darkest and clearest shape. It sits very low.'),
    sp(0.671, 0.388, 0.1, 'Far shore', 'Masts and chimneys crowd the low horizon. Smoke drifts above them.'),
], ['Cleveland Museum of Art: Gray Day on the Bay', 'https://clevelandart.org/art/1957.423'])
A('CMA109240', 'Arkville Landscape', 'A sandy track winds past scrub and rocks towards a house under a broken grey-blue sky.\nWyant spent his last years in Arkville in the Catskills, and the view includes his home and studio. Subdued colour and soft brushwork convey the mood of a late autumn day. Rocks rise at the right.', [
    sp(0.336, 0.495, 0.07, 'The house', 'His newly built home nestles among the trees. Trees shelter it on one side.'),
    sp(0.61, 0.773, 0.1, 'Winding path', 'It carries the viewer from the foreground into the distance.'),
], ['Cleveland Museum of Art: Arkville Landscape', 'https://clevelandart.org/art/1927.389'])
A('CMA150053', 'Head of an Italian Woman', 'A woman with sleek black hair and a leafy wreath looks straight ahead against a clear blue ground.\nGérôme painted this in Rome as a young man. The severe features and plain drapery deliberately recall ancient sculpture, joining a living model to the classical past. The bare blue ground makes the head stand out.', [
    sp(0.497, 0.334, 0.09, 'Steady eyes', 'Her unsmiling gaze has the stillness of a marble bust.'),
    sp(0.362, 0.235, 0.1, 'Leafy wreath', 'Small sprigs circle the parted hair. They suggest a classical festival.'),
], ['Cleveland Museum of Art: Head of an Italian Woman', 'https://clevelandart.org/art/1980.264'])
A('CMA126771', 'Pope Pius VI Descending the Throne to Take Leave of the Doge in the Hall of Saints Giovanni e Paolo, 1782', "Rows of robed officials line an immense painted hall as a ceremony takes place at the far end.\nGuardi recorded the pope's visit to Venice in a series of scenes. Flickering dots of paint describe the figures and chandeliers beneath the great ceiling. The huge room dwarfs everyone gathered in it for the occasion.", [
    sp(0.503, 0.665, 0.07, 'The throne', 'The pope and doge meet beneath a canopy at the end of the room.'),
    sp(0.349, 0.885, 0.11, 'Senators', 'A curving line of red robes crosses the foreground. Each is a flicker of paint.'),
], ['Cleveland Museum of Art: Pope Pius VI Descending the Throne to Take Leave of the Doge in the Hall of Saints Giovanni e Paolo, 1782', 'https://clevelandart.org/art/1949.187.1'])
A('CMA106093', 'The Stubble Field', 'A farm worker leads two horses across a cut field as a pale sun sinks behind haystacks.\nDearth painted in France as well as America. Broad, muted tones and soft edges turn the end of a harvest day into something hushed and weary. The wide sky takes up most of the picture.', [
    sp(0.549, 0.739, 0.09, 'Team of horses', 'The white horse catches the last of the light. They walk slowly homeward.'),
    sp(0.905, 0.522, 0.08, 'Haystack', 'A warm conical stack stands at the right. It glows in the dusk.'),
], ['Cleveland Museum of Art: The Stubble Field', 'https://clevelandart.org/art/1924.198'])
A('CMA146071', 'Three Trees: Italy', 'Slender poplars and a cypress rise above rocks and dense greenery against blue hills and white clouds.\nVedder settled in Rome and painted this small landscape there. An inscription in the painted corners shows that it was given to a patron as a souvenir. The painting is small, rich and carefully finished.', [
    sp(0.486, 0.209, 0.09, 'Tall tree', 'Its thin crown reaches almost to the top of the panel.'),
    sp(0.793, 0.063, 0.07, 'Inscription', 'Red lettering records the place and the friendly gift. The letters are painted in the corner.'),
], ['Cleveland Museum of Art: Three Trees: Italy', 'https://clevelandart.org/art/1971.263'])
A('CMA109247', 'Dr. James Stuart', 'A young man with curling auburn hair sits at the end of a sofa, holding a closed book.\nStuart was a doctor in South Carolina and no relation of the painter. Gilbert Stuart builds the fresh complexion with separate, lively touches against a plain brown ground. The pose is easy and relaxed.', [
    sp(0.49, 0.397, 0.08, 'Fresh complexion', 'Pinks and pale tints make the face glow with life.'),
    sp(0.795, 0.918, 0.07, 'Book', 'It suggests a moment of leisure and learning. He holds it loosely.'),
], ['Cleveland Museum of Art: Dr. James Stuart', 'https://clevelandart.org/art/1927.394.1'])
A('CMA124676', 'Portrait of a Man', 'A gentleman in a dark doublet and broad white collar stands with one hand on his hip and the other on a sword.\nThe costume suggests England in the early 1610s, though the painter may have come from the Netherlands. The plumed hat rests on the table beside him. The dark ground adds dignity.', [
    sp(0.465, 0.177, 0.07, 'Collar and face', 'Crisp white linen frames a long, serious face. His expression is reserved.'),
    sp(0.8, 0.751, 0.07, 'Sword hilt', 'The gilded guard helps to date the picture. His hand rests close to it.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1946.161'])
A('CMA145309', 'View of Rome', "The dome of Saint Peter's rises beyond trees and rooftops under a wide, clear sky.\nValenciennes made small oil sketches outdoors during his years in Italy. Painted quickly from a high point, this one records light and distance with a freshness that later landscape painters admired. The sky takes up most of the sheet.", [
    sp(0.472, 0.474, 0.07, 'The dome', 'The great basilica is the landmark on the skyline. It is unmistakable.'),
    sp(0.458, 0.68, 0.09, 'Sunlit trees', 'A mass of green separates the city from the viewer.'),
], ['Cleveland Museum of Art: View of Rome', 'https://clevelandart.org/art/1970.55'])
A('CMA166510', 'Still-Life with Crayfish, Oysters, and Fruit', 'A crayfish, open oysters, peeled lemons, grapes and a porcelain bowl of fruit are heaped on a table with a tall glass.\nA follower of Cornelis de Heem, from a family of still life painters, delights in contrasts of shell, skin, china and glass, all gleaming against the dark wall.', [
    sp(0.386, 0.824, 0.09, 'Crayfish', 'Its vivid red shell stands out sharply among the food.'),
    sp(0.814, 0.183, 0.08, 'Glass', 'The tall green goblet catches small points of light. Its stem is richly worked.'),
], ['Cleveland Museum of Art: Still-Life with Crayfish, Oysters, and Fruit', 'https://clevelandart.org/art/2008.290'])
A('CMA140344', 'Hunters Near Ruins', 'Riders and dogs pause beneath broken classical columns, with cattle and a bright, hazy coast beyond.\nWeenix lived in Rome for some years. Back in the Netherlands he kept painting an imagined Italy of warm light, ancient stones and colourfully dressed travellers. Travellers, animals and goods crowd the foreground below the old monument.', [
    sp(0.793, 0.439, 0.11, 'Ruined columns', 'A fragment of a temple towers over the company. Weeds sprout from the stone.'),
    sp(0.305, 0.705, 0.09, 'Rider', 'A horseman on a white mount leads the group. Dogs wait below.'),
], ['Cleveland Museum of Art: Hunters Near Ruins', 'https://clevelandart.org/art/1964.294'])
A('CMA166506', 'Winter Landscape', 'Skaters cross a frozen river below a walled town, with bare trees under a cold blue sky.\nThe small picture on copper has been linked to Griffier, though scholars question this and it may follow a print. Its smooth support lends the colours a clear, jewel-like quality. Bare branches spread across the sky.', [
    sp(0.362, 0.853, 0.09, 'Skaters', 'Tiny figures glide and chat on the ice. Some stand and talk.'),
    sp(0.636, 0.510, 0.09, 'Round tower', 'Snow-covered fortifications stand along the bank. Its walls look solid and cold.'),
], ['Cleveland Museum of Art: Winter Landscape', 'https://clevelandart.org/art/2008.287'])
A('CMA148368', 'English Warship Firing a Salute', 'A large warship fires a gun across calm water, sending a cloud of white smoke among smaller craft.\nThe Van de Veldes, father and son, moved from Amsterdam to England to paint for the court. Their studios produced exact and stately views of ships like this. Rowing boats cross the still water nearby.', [
    sp(0.519, 0.727, 0.08, 'Smoke', 'The billowing cloud from the salute rolls over the water.'),
    sp(0.681, 0.468, 0.11, 'Warship', 'Masts, sails and gilded stern are drawn with great care.'),
], ['Cleveland Museum of Art: English Warship Firing a Salute', 'https://clevelandart.org/art/1975.80'])
A('CMA109248', 'Mary Campbell Stuart', "A young woman in a white high-waisted dress with a lace ruff sits on a sofa, a shawl around her arms.\nThis is the companion to Stuart's portrait of her husband. Against the plain ground, her dark curls and rosy cheeks stand out with particular brightness. Her direct gaze is quietly engaging.", [
    sp(0.499, 0.397, 0.07, 'Face and curls', 'Piled ringlets frame a calm and gentle expression. Her cheeks are rosy.'),
    sp(0.525, 0.605, 0.09, 'Lace ruff', 'Thin white paint makes the collar seem almost transparent. It rises high around the neck.'),
], ['Cleveland Museum of Art: Mary Campbell Stuart', 'https://clevelandart.org/art/1927.394.2'])
A('CMA147521', 'The Little Milkmaid', 'A small girl in a white apron and cap holds a milk can, with a large dog at her side.\nRibot often painted humble subjects, probably using members of his family as models. The pale figure against deep black shows his admiration for Spanish masters. The dog is nearly as tall as she is.', [
    sp(0.413, 0.188, 0.06, 'The child', 'Her solemn little face looks straight out. Fair hair escapes her cap.'),
    sp(0.684, 0.459, 0.08, 'Dog', 'It stands close beside her as if on guard. Its eyes are turned up to her.'),
], ['Cleveland Museum of Art: The Little Milkmaid', 'https://clevelandart.org/art/1973.31'])
A('CMA149290', 'Study of a Shepherd', 'A bearded man with tousled dark hair clasps a staff and turns an intent look to one side.\nThe painter of this unsigned study is unknown, and French and Italian names have been proposed. Strong light and vigorous modelling suggest practice in painting expressive heads. The plain dark ground keeps attention on him.', [
    sp(0.519, 0.397, 0.09, 'Intent face', 'Furrowed brows and bright eyes give him a searching expression.'),
    sp(0.851, 0.877, 0.09, 'Clasped hands', 'Rough, strong fingers close around the stick. The knuckles catch the light.'),
], ['Cleveland Museum of Art: Study of a Shepherd', 'https://clevelandart.org/art/1978.125'])

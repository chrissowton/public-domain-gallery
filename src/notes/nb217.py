# Batch 217: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET816196', 'Snowy Mountains on a Fan', 'Steep snow covered peaks and dark pines crowd a small fan-shaped painting.\nToki Tobun painted it in Japan around 1550. Bare paper stands for snow while quick dense ink marks the trees and crags, and the curving format squeezes a whole winter valley into a shape made to be held in the hand.', [
    sp(0.539, 0.429, 0.09, 'Pines', 'Dark trees cluster along the middle of the fan in this painted scene.'),
    sp(0.848, 0.475, 0.08, 'Peaks', 'Pale cliffs rise steeply at the right side on the painted surface.'),
    sp(0.265, 0.832, 0.06, 'Red seal', 'A small stamp in the shape of a vessel marks the lower left.'),
], ['Metropolitan Museum of Art: Snowy Mountains on a Fan', 'https://www.metmuseum.org/art/collection/search/816196'])
A('MET51783', 'Portrait of a Man at Forty-Five', 'A man in a fur jacket and round cap faces us, holding a long curved sceptre.\nJiang Yun was a Chinese painter of the later Qing period. The face is modelled with soft shading, while the flat brown fur and bright blue robe make bold shapes. Lines of writing crowd the paper all around him.', [
    sp(0.491, 0.400, 0.07, 'Face', 'His steady eyes and trimmed beard are closely observed within the whole picture.'),
    sp(0.584, 0.617, 0.08, 'Sceptre', 'He holds a curving emblem that signifies good wishes in this painted scene.'),
    sp(0.739, 0.173, 0.08, 'Inscriptions', 'Columns of small characters comment on the sitter on the painted surface.'),
], ['Metropolitan Museum of Art: Portrait of a Man at Forty-Five', 'https://www.metmuseum.org/art/collection/search/51783'])
A('MET51498', 'River Landscape with Rounded Mountains', 'Heaped rocky hills rise beside a calm river, with bare trees and small roofs at their feet.\nThe Chinese painter of this album leaf is unidentified. Fine parallel strokes build the slopes into soft folds, and the open water at the right offers the eye a place to rest and wander into the distance.', [
    sp(0.386, 0.284, 0.1, 'Summit', 'Layered rock forms pile up toward the top within the whole picture.'),
    sp(0.183, 0.737, 0.08, 'Village', 'Roofs shelter among leafless trees near the shore in this painted scene.'),
    sp(0.763, 0.595, 0.09, 'River', 'Still water stretches away toward low far banks on the painted surface.'),
], ['Metropolitan Museum of Art: River Landscape with Rounded Mountains', 'https://www.metmuseum.org/art/collection/search/51498'])
A('MET37884', "Radha's Friend Pleads with Her to Receive Krishna", 'The blue god Krishna waits outside while a friend speaks on his behalf to Radha in her chamber.\nThis page was painted in Malwa, central India, in 1634 to illustrate a Hindi poem about love. Flat red, green and yellow panels divide the scene, and lines of verse run above and below.', [
    sp(0.177, 0.611, 0.06, 'Krishna', 'The blue skinned god stands crowned at the left within the whole picture.'),
    sp(0.705, 0.526, 0.07, 'Radha', 'She sits under a white parasol, still unpersuaded in this painted scene.'),
    sp(0.551, 0.160, 0.1, 'Verses', 'Black script on a yellow ground tells the story on the painted surface.'),
], ["Metropolitan Museum of Art: Radha's Friend Pleads with Her to Receive Krishna", 'https://www.metmuseum.org/art/collection/search/37884'])
A('MET667348', 'Courtesan and Attendant Playing with a Dog', 'A woman on a veranda looks down as a small dog leaps toward a ball held by her young attendant.\nNishikawa Sukenobu painted this scroll in Kyoto between about 1716 and 1736. The slanting floorboards open a deep space seen from above, and patterned robes stand out against them with cheerful clarity.', [
    sp(0.191, 0.487, 0.08, 'Woman', 'She turns at the doorway in a long blue robe.'),
    sp(0.465, 0.602, 0.05, 'Dog', 'The little brown animal springs up in play within the whole picture.'),
    sp(0.688, 0.668, 0.07, 'Attendant', 'A small figure in red and white offers the ball.'),
], ['Metropolitan Museum of Art: Courtesan and Attendant Playing with a Dog', 'https://www.metmuseum.org/art/collection/search/667348'])
A('MET45715', 'An Immortal Poet', 'A court lady reclines in many layers of coloured silk, her long black hair falling over them.\nKano Shoun painted this portrait of one of the celebrated poets of early Japan in the seventeenth century. Her face is small and calm, while the fanned robes in red, green and white carry all the splendour.', [
    sp(0.377, 0.539, 0.07, 'Face', 'A tiny, delicately drawn face appears among the robes in this painted scene.'),
    sp(0.201, 0.632, 0.08, 'Layered robes', 'Bands of bright colour show at sleeve and hem on the painted surface.'),
    sp(0.796, 0.679, 0.09, 'Train', 'A pale decorated skirt spreads out behind her within the whole picture.'),
], ['Metropolitan Museum of Art: An Immortal Poet', 'https://www.metmuseum.org/art/collection/search/45715'])
A('MET51401', 'Autumnal Hills', 'A great wooded ridge climbs through a rounded fan, with a lake to one side and a red pavilion tucked below.\nThis Chinese painting is unsigned. Countless dots and short strokes clothe the slopes in foliage, and touches of rusty colour suggest the season on silk that has mellowed to warm brown.', [
    sp(0.62, 0.25, 0.1, 'Ridge', 'The high wooded crest twists toward the upper right in this painted scene.'),
    sp(0.775, 0.49, 0.06, 'Pavilion', 'A small red roofed shelter waits on the hillside on the painted surface.'),
    sp(0.186, 0.25, 0.08, 'Far peaks', 'Faint blue mountains rise across the water within the whole picture.'),
], ['Metropolitan Museum of Art: Autumnal Hills', 'https://www.metmuseum.org/art/collection/search/51401'])
A('MET51746', 'Sparrows and Millet', 'Two small birds perch among drooping ears of millet and long curving leaves on a dark fan of silk.\nThis Chinese painting is unsigned. One bird bends to feed and the other sits below, and the sweep of the stems links them in a quiet rhythm that follows the rounded edge of the fan.', [
    sp(0.742, 0.377, 0.08, 'Upper bird', 'It clings to a stem and pecks at the grain.'),
    sp(0.285, 0.67, 0.08, 'Lower bird', 'Its companion rests with wings folded in this painted scene.'),
    sp(0.753, 0.555, 0.07, 'Millet head', 'A heavy seed spike bows the stalk downward on the painted surface.'),
], ['Metropolitan Museum of Art: Sparrows and Millet', 'https://www.metmuseum.org/art/collection/search/51746'])
A('MET72721', 'Krishna and Balarama within a Walled Palace', 'A white palace stands in a garden while processions of horses, carts and elephants pass above and below.\nPainted at Bikaner in Rajasthan around 1700, this page from a sacred text shows the divine brothers at home within their city. Tiny figures and rows of trees reward close looking. It is a picture to linger over.', [
    sp(0.498, 0.501, 0.07, 'The brothers', 'The gods sit together in the central chamber within the whole picture.'),
    sp(0.498, 0.632, 0.06, 'Gateway', 'A dark arched door pierces the white wall in this painted scene.'),
    sp(0.477, 0.760, 0.09, 'Procession', 'Riders and carriages crowd the foreground road on the painted surface.'),
], ['Metropolitan Museum of Art: Krishna and Balarama within a Walled Palace', 'https://www.metmuseum.org/art/collection/search/72721'])
A('MET36137', 'Gibbons and Deer', "A gibbon hangs from a leafy branch and looks down at two deer beside a rock.\nThe painter of this Chinese album leaf is unidentified. Soft fur, spread leaves and the gentle lift of the deer's head are drawn with care, and the meeting of the animals has a sense of curious, watchful calm.", [
    sp(0.26, 0.229, 0.08, 'Gibbon', 'The dark ape clings with one long arm raised within the whole picture.'),
    sp(0.681, 0.747, 0.08, 'Deer', 'A doe turns her head toward the tree in this painted scene.'),
    sp(0.709, 0.221, 0.09, 'Green foliage', 'Broad clusters of foliage fill the upper left on the painted surface.'),
], ['Metropolitan Museum of Art: Gibbons and Deer', 'https://www.metmuseum.org/art/collection/search/36137'])
A('MET54700', 'Flying Goose', 'A grey goose banks low over pale water with its wings spread wide.\nWatanabe Seitei painted this album leaf around 1887. The feathers are built from soft washes with a few crisp white edges, while the water below is scarcely more than a breath of tone, so the bird fills the silence.', [
    sp(0.814, 0.415, 0.05, 'Head', 'The orange tipped bill points toward the right within the whole picture.'),
    sp(0.261, 0.265, 0.09, 'Wing', 'Long flight feathers sweep up toward the corner in this painted scene.'),
    sp(0.400, 0.800, 0.09, 'Water', 'Faint washes suggest waves beneath the bird on the painted surface.'),
], ['Metropolitan Museum of Art: Flying Goose', 'https://www.metmuseum.org/art/collection/search/54700'])
A('MET53601', 'Landscape with Pavilion and Willows', 'Friends sit in a thatched pavilion under willows, looking across a lake to a craggy peak.\nThis leaf is attributed to Shen Zhou, a leading painter of fifteenth century China. Light washes of blue and rose and clusters of floating leaves give the scene an easy, open air of leisure.', [
    sp(0.631, 0.756, 0.08, 'Pavilion', 'Small figures gather beneath the roof by the water within the whole picture.'),
    sp(0.783, 0.463, 0.09, 'Willows', 'Fine hanging strands move over the shore in this painted scene.'),
    sp(0.386, 0.17, 0.08, 'Peak', 'A rugged mountain rises beyond the lake on the painted surface.'),
], ['Metropolitan Museum of Art: Landscape with Pavilion and Willows', 'https://www.metmuseum.org/art/collection/search/53601'])
A('MET51500', 'Winter Landscape', 'Rounded snow covered mountains tower over a stream, a footbridge and a few bare trees.\nThe Chinese painter of this album leaf is unidentified. The snow is left as pale silk and outlined against a toned sky, so that the great forms seem to glow in the cold, still air of the season.', [
    sp(0.325, 0.381, 0.1, 'Snowy mass', 'A bulging pale mountain dominates the left half within the whole picture.'),
    sp(0.346, 0.786, 0.07, 'Bridge', 'A narrow crossing spans the stream below in this painted scene.'),
    sp(0.763, 0.786, 0.08, 'Bare trees', 'Thin branches stand along the right bank on the painted surface.'),
], ['Metropolitan Museum of Art: Winter Landscape', 'https://www.metmuseum.org/art/collection/search/51500'])
A('MET36052', 'Conversation in a Cave', 'Two figures talk in a rocky hollow beneath a gnarled pine that hangs over them like a roof.\nThis Chinese fan painting dates to the thirteenth century and its painter is unidentified. The dense dark branches and angular rocks enclose a small bright place of retreat, far from the busy world.', [
    sp(0.336, 0.691, 0.08, 'Talkers', 'Small robed figures sit facing one another within the whole picture.'),
    sp(0.468, 0.357, 0.1, 'Pine', 'Twisting limbs and needle clusters spread overhead in this painted scene.'),
    sp(0.783, 0.758, 0.06, 'Traveller', 'A lone figure with a staff approaches from the right.'),
], ['Metropolitan Museum of Art: Conversation in a Cave', 'https://www.metmuseum.org/art/collection/search/36052'])
A('MET671056', 'Zhou Maoshu Admiring Lotuses', 'A scholar leans over the side of a small boat to gaze at lotus leaves while a boatman poles behind.\nKaiho Yusetsu painted this in Japan in the middle of the seventeenth century. Zhou Maoshu, a Chinese thinker, loved the lotus for rising clean from mud. Wide silk and faint tone give the moment great calm.', [
    sp(0.554, 0.666, 0.07, 'Scholar', 'He rests on folded arms and watches the water on the painted surface.'),
    sp(0.781, 0.412, 0.07, 'Boatman', 'A standing figure guides the craft with a pole within the whole picture.'),
    sp(0.316, 0.847, 0.08, 'Lotus leaves', 'Rounded leaves float scattered on the pond in this painted scene.'),
], ['Metropolitan Museum of Art: Zhou Maoshu Admiring Lotuses', 'https://www.metmuseum.org/art/collection/search/671056'])
A('MET78085', 'A Recluse beneath a Cliff', 'A tiny fisherman drifts below a huge overhanging rock, with a pine trailing down and reeds along the water.\nCheng Jiasui painted this album leaf in the late Ming period. Spare dry strokes leave most of the paper untouched, and the writing and seals become part of the design. The longer one looks, the more appears.', [
    sp(0.536, 0.559, 0.06, 'Boat', 'A figure in a broad hat sits alone on the water.'),
    sp(0.281, 0.23, 0.09, 'Pine', 'Long needled branches droop from the left on the painted surface.'),
    sp(0.735, 0.438, 0.08, 'Inscription', 'A short line of characters is written on the rock.'),
], ['Metropolitan Museum of Art: A Recluse beneath a Cliff', 'https://www.metmuseum.org/art/collection/search/78085'])
A('MET41481', 'Green Hills after an Old Master', 'Rounded hills thick with trees roll down to a river crossed by a small bridge.\nWang Hui, one of the most admired Chinese painters of the seventeenth century, made this leaf in the manner of earlier masters. Thousands of soft dots build foliage that seems to swell and breathe. Nothing in it feels hurried.', [
    sp(0.224, 0.342, 0.1, 'Wooded hills', 'Masses of dotted foliage crowd the upper left within the whole picture.'),
    sp(0.305, 0.762, 0.07, 'Bridge', 'A low span joins the banks of the stream in this painted scene.'),
    sp(0.854, 0.715, 0.09, 'Grove', 'Slender trunks stand together by the shore on the painted surface.'),
], ['Metropolitan Museum of Art: Green Hills after an Old Master', 'https://www.metmuseum.org/art/collection/search/41481'])
A('MET51797', 'Official and Attendants', 'A tall bearded man in flowing robes walks forward with four attendants gathered around him.\nShen Zhenlin, a Chinese court painter active in the nineteenth century, drew these figures with firm, clear lines. One carries a parasol and another a banner, and each face has its own lively expression. It is a picture to linger over.', [
    sp(0.458, 0.426, 0.07, 'Official', 'The central figure stands a head above the rest within the whole picture.'),
    sp(0.305, 0.426, 0.08, 'Parasol', 'A folded canopy is carried at his side in this painted scene.'),
    sp(0.757, 0.681, 0.07, 'Kneeling man', 'A squat attendant crouches at the right on the painted surface.'),
], ['Metropolitan Museum of Art: Official and Attendants', 'https://www.metmuseum.org/art/collection/search/51797'])
A('MET667347', 'Five Beauties', 'Five women in richly patterned robes are gathered together, some kneeling over cups and dishes and one standing tall.\nTeisai Hokuba painted this scroll in 1840. A pupil in the circle of Hokusai, he arranges the figures into a rising group whose colours and hair ornaments lead the eye upward.', [
    sp(0.796, 0.119, 0.07, 'Standing woman', 'Her elaborate hairpins crown the whole group within the whole picture.'),
    sp(0.456, 0.668, 0.08, 'Seated woman', 'A dark robe anchors the centre of the party in this painted scene.'),
    sp(0.930, 0.768, 0.08, 'Red robe', 'A vivid kimono spreads at the right on the painted surface.'),
], ['Metropolitan Museum of Art: Five Beauties', 'https://www.metmuseum.org/art/collection/search/667347'])
A('MET40455', 'Near the Spring', 'A man in white sits on a rock beside a stream, sheltered by heavy pine boughs and cliffs.\nThis Chinese fan painting is unsigned. The single pale figure is small but easy to find against the deep browns and greens, and the whole landscape seems to close gently around a moment of rest.', [
    sp(0.653, 0.715, 0.07, 'Seated man', 'He pauses on the bank with a fan in hand.'),
    sp(0.729, 0.292, 0.1, 'Pine boughs', 'Dense needles spread across the upper right within the whole picture.'),
    sp(0.461, 0.595, 0.08, 'Spring', 'Quiet water gathers between the rocks in this painted scene.'),
], ['Metropolitan Museum of Art: Near the Spring', 'https://www.metmuseum.org/art/collection/search/40455'])
A('MET57183', 'Blackbird on a Wave-Swept Rock', 'A black bird crouches with ruffled feathers and peers down over a rock.\nThis painting belongs to the Kano school, the great line of Japanese painters. The bird is formed from a few saturated strokes of ink, and pale washes around it suggest reeds, stone and spray without spelling them out.', [
    sp(0.768, 0.417, 0.06, 'Head', 'A sharp eye and open glance point downward on the painted surface.'),
    sp(0.407, 0.637, 0.09, 'Feathers', 'Broad dark strokes make the tail and wing within the whole picture.'),
    sp(0.862, 0.887, 0.08, 'Rock', 'A soft grey form rises from the bottom in this painted scene.'),
], ['Metropolitan Museum of Art: Blackbird on a Wave-Swept Rock', 'https://www.metmuseum.org/art/collection/search/57183'])
A('MET51519', 'A Luohan beneath a Willow', 'A smiling holy man lounges on a mat of grass by a stream beneath trailing willow branches.\nThis Chinese album leaf shows a luohan, an enlightened follower of the Buddha, and its painter is unidentified. His easy pose and laughing face make holiness look relaxed and warmly human. The longer one looks, the more appears.', [
    sp(0.336, 0.397, 0.07, 'Face', 'He grins and turns his head to one side on the painted surface.'),
    sp(0.305, 0.69, 0.09, 'Robes', 'Purple and blue cloth wraps his reclining body within the whole picture.'),
    sp(0.488, 0.146, 0.09, 'Willow', 'Long leaves hang down from above in this painted scene.'),
], ['Metropolitan Museum of Art: A Luohan beneath a Willow', 'https://www.metmuseum.org/art/collection/search/51519'])
A('MET61825', 'Landscape after the Ancient Masters', 'Tall trees and a willow stand before a broad lake where a small boat floats toward distant hills.\nMei Qing painted this album leaf in 1693. His brush moves freely, layering wet and dry ink with a little colour, and a few lines of writing in the corner name the older manner he had in mind.', [
    sp(0.147, 0.665, 0.07, 'Boat', 'A lone figure drifts on the open water on the painted surface.'),
    sp(0.58, 0.416, 0.1, 'Trees', 'A thick stand of varied foliage fills the right within the whole picture.'),
    sp(0.153, 0.184, 0.08, 'Inscription', 'Brushed characters and red seals sit above the lake in this painted scene.'),
], ['Metropolitan Museum of Art: Landscape after the Ancient Masters', 'https://www.metmuseum.org/art/collection/search/61825'])
A('MET37826', 'The Buddha with Scenes of His Lives', 'A golden Buddha sits on a lotus throne surrounded by pavilions, gardens and crowds of small figures.\nThis nineteenth century Tibetan thangka arranges many stories around the central teacher. Green hills, pink blossoms and curling clouds tie the little episodes together into one bright and orderly world. It is a picture to linger over.', [
    sp(0.5, 0.417, 0.07, 'Buddha', 'The serene central figure sits in an orange robe on the painted surface.'),
    sp(0.242, 0.094, 0.08, 'Pavilion', 'A golden roofed building holds one of the stories within the whole picture.'),
    sp(0.5, 0.689, 0.08, 'Disciples', 'Attendants stand on either side below the throne in this painted scene.'),
], ['Metropolitan Museum of Art: The Buddha with Scenes of His Lives', 'https://www.metmuseum.org/art/collection/search/37826'])
A('MET49454', 'Autumn Mountains on a Fan', 'Grey rocky heights and trees with rusty leaves sweep across a folding fan.\nHu Yuan painted it in 1885. He lays pale washes over strong outlines and dots the branches with warm colour, fitting the slopes to the curve of the fan so that the hills seem to turn with it.', [
    sp(0.432, 0.292, 0.09, 'Cliff', 'A large grey rock face leans across the middle on the painted surface.'),
    sp(0.619, 0.576, 0.08, 'Red leaves', 'Branching trees glow in autumn colour within the whole picture.'),
    sp(0.778, 0.287, 0.07, 'Inscription', 'Columns of writing and a seal fill the upper right.'),
], ['Metropolitan Museum of Art: Autumn Mountains on a Fan', 'https://www.metmuseum.org/art/collection/search/49454'])
A('MET853192', 'Grapes', 'A trailing vine with broad leaves and a bunch of dark fruit lies across the lower part of a bare sheet.\nThis Japanese ink painting of about 1480 to 1492 is by the monk painter Bokusai. Loose pools of ink make the leaves, round dabs the grapes, and a poem above completes the spare design.', [
    sp(0.332, 0.787, 0.07, 'Grapes', 'Small dark circles cluster beneath the leaves in this painted scene.'),
    sp(0.496, 0.700, 0.09, 'Green foliage', 'Soft washes spread in shades of grey on the painted surface.'),
    sp(0.540, 0.165, 0.09, 'Poem', 'Four short columns of characters hang above within the whole picture.'),
], ['Metropolitan Museum of Art: Grapes', 'https://www.metmuseum.org/art/collection/search/853192'])
A('MET54688', 'Shakyamuni Subduing Demons', 'The seated Buddha remains calm while flames and a fierce beast surge up around him.\nKawanabe Kyosai painted this around 1888. Restless, crowded line describes fire, rock and monster, and against them the quiet figure and the pale round halo stand for a mind that cannot be shaken. It is a picture to linger over.', [
    sp(0.662, 0.366, 0.07, 'Buddha', 'He sits with folded hands and a steady gaze in this painted scene.'),
    sp(0.388, 0.173, 0.08, 'Flames', 'Orange tongues of fire stream across the upper left on the painted surface.'),
    sp(0.315, 0.752, 0.09, 'Beast', 'A snarling creature twists upward from below within the whole picture.'),
], ['Metropolitan Museum of Art: Shakyamuni Subduing Demons', 'https://www.metmuseum.org/art/collection/search/54688'])
A('MET45743', 'Evening Faces from The Tale of Genji', 'Courtiers and a lady meet beside a fence where pale gourd flowers climb, with an ox carriage waiting nearby.\nThis Tosa school leaf of the seventeenth century illustrates the fourth chapter of The Tale of Genji. Gold clouds and bright, precise colour give the small encounter the air of a treasured memory.', [
    sp(0.218, 0.668, 0.07, 'Lady', 'Her layered robes and long hair mark her rank in this painted scene.'),
    sp(0.394, 0.657, 0.06, 'Courtier', 'A man in green turns to speak with her on the painted surface.'),
    sp(0.799, 0.73, 0.08, 'Carriage', 'A green covered vehicle rests with its great wheel within the whole picture.'),
], ['Metropolitan Museum of Art: Evening Faces from The Tale of Genji', 'https://www.metmuseum.org/art/collection/search/45743'])
A('MET53552', 'Roses and Wisteria', 'Hanging clusters of purple wisteria mingle with pink and red blooms across a warm ground.\nThis Chinese painting, probably of the eighteenth or nineteenth century, is unsigned. The flowers are drawn in soft, clean colour, and a column of writing at the left balances the falling blossom. It is a picture to linger over.', [
    sp(0.280, 0.545, 0.08, 'Wisteria', 'Long trails of small violet flowers hang down in this painted scene.'),
    sp(0.828, 0.218, 0.08, 'Pink blooms', 'Large open flowers crowd the upper right on the painted surface.'),
    sp(0.069, 0.855, 0.05, 'Seal', 'A red stamp follows the line of writing within the whole picture.'),
], ['Metropolitan Museum of Art: Roses and Wisteria', 'https://www.metmuseum.org/art/collection/search/53552'])
A('MET51387', 'Ink Bamboo', 'A single thick bamboo stem and a few sharp leaves are brushed in black on a round fan of dark silk.\nThe painter is unidentified. Each leaf is made in one decisive movement, and the empty ground around them lets the plant feel upright and alive, a favourite emblem of steadfast character.', [
    sp(0.214, 0.448, 0.08, 'Stem', 'The jointed trunk rises along the left side in this painted scene.'),
    sp(0.434, 0.390, 0.09, 'Green foliage', 'Pointed strokes reach out toward the right on the painted surface.'),
    sp(0.58, 0.168, 0.07, 'Red seal', 'A large square stamp sits near the top within the whole picture.'),
], ['Metropolitan Museum of Art: Ink Bamboo', 'https://www.metmuseum.org/art/collection/search/51387'])

# Batch 165: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA135144', 'Peasant Children Dancing', "A piper plays beside a table while barefoot adults watch and children join hands to dance.\nThe scene is probably the work of the Master of the Béguins, a follower of the Le Nain brothers active around the middle of the seventeenth century. Wide eyes, round cheeks and white peasant caps mark the painter's manner, set in quiet earth colours.", [
    sp(0.254, 0.762, 0.08, 'Piper', 'Seated in a red jacket, a barefoot musician plays for the dancers.'),
    sp(0.732, 0.615, 0.09, 'Dancing children', 'Holding hands, a boy and girl step forward to the tune.'),
    sp(0.712, 0.935, 0.06, 'Fruit on the ground', "Red apples and a white cloth lie at the children's feet."),
], ['Cleveland Museum of Art: Peasant Children Dancing', 'https://clevelandart.org/art/1958.175.2'])
A('CMA150045', 'Cobbler’s Quarters', 'A cramped room serves as both workshop and home, with a glowing stove standing in the middle.\nJean-Alphonse Duplessy leaves out the cobbler himself and describes him through his things: boots waiting on the floor, tools on the wall, a small table for meals, and a curtain that probably hides a bed in an alcove.', [
    sp(0.368, 0.647, 0.08, 'Stove', 'The squat stove with its red glow heats the room and cooks supper.'),
    sp(0.65, 0.856, 0.09, 'Waiting boots', 'Old boots and tools are heaped on the boards, ready for repair.'),
    sp(0.761, 0.501, 0.09, 'Tool rack', 'Rows of lasts and implements hang neatly against the dark wall.'),
], ['Cleveland Museum of Art: Cobbler’s Quarters', 'https://clevelandart.org/art/1980.257'])
A('CMA95274', 'Peasants Smoking in an Inn', 'Men sit around a barrel and table in a dim tavern, puffing on long clay pipes.\nDavid Teniers the Younger specialised in small scenes of Flemish village life. Tobacco from the Americas was still a novelty, and the young smoker slumped against the wall, head thrown back, shows that he has taken more than enough.', [
    sp(0.474, 0.584, 0.08, 'Old smoker', 'A grinning man in a red coat holds his long pipe contentedly.'),
    sp(0.861, 0.501, 0.08, 'Dazed youth', 'Head tipped back, the young man seems overcome by the smoke.'),
    sp(0.287, 0.887, 0.06, 'Earthenware jug', 'A brown pot stands on the floor beside the wooden barrel.'),
], ['Cleveland Museum of Art: Peasants Smoking in an Inn', 'https://clevelandart.org/art/1916.1046'])
A('CMA149108', 'Scenes of Witchcraft: Night', 'In a black forest, travellers halt to watch a magician raise strange apparitions beneath a broken column.\nSalvator Rosa painted a series of round pictures on witchcraft. The old sorcerer stands firm with his wand, a figure learned and solemn, while skeletal shapes gather beside him and firelight picks out only fragments of the scene.', [
    sp(0.571, 0.745, 0.08, 'Magician', 'An elderly man raises a long wand as kneeling helpers look on.'),
    sp(0.835, 0.569, 0.08, 'Apparition', 'A gaunt bird-like skeleton looms out of the darkness at the right.'),
    sp(0.196, 0.702, 0.08, 'Travellers', 'Armed men pause among the trees, wary of what they see.'),
], ['Cleveland Museum of Art: Scenes of Witchcraft: Night', 'https://clevelandart.org/art/1977.37.4'])
A('CMA149105', 'Scenes of Witchcraft: Morning', "At daybreak a young witch drives a blade into a writhing creature while monstrous birds crowd round her.\nThis round picture belongs to Salvator Rosa's set on witchcraft. His enchantress is elegant and beautiful, rare in his work, and her power to change people into beasts recalls Circe. Dark cloud and grotesque crags deepen the menace.", [
    sp(0.606, 0.677, 0.08, 'The witch', 'Seated on a rock, she leans forward and stabs with calm purpose.'),
    sp(0.387, 0.447, 0.08, 'Great bird', 'A pale long-beaked monster spreads its wings above the pool.'),
    sp(0.772, 0.523, 0.08, 'Beasts', 'Snarling horned heads crane in from the shadow beside her.'),
], ['Cleveland Museum of Art: Scenes of Witchcraft: Morning', 'https://clevelandart.org/art/1977.37.1'])
A('CMA125251', 'Portrait of a Prelate', "A bearded churchman in black and white stands before a green curtain holding a book.\nGirolamo da Carpi worked as a court artist in Ferrara and absorbed the grace of Mannerism, seen in the sweeping curve of the dress and the long, delicate fingers. The three-cornered hat and costume show the sitter's high rank in the church.", [
    sp(0.432, 0.177, 0.07, 'Biretta', 'The dark cornered cap sits above a serious, direct young face.'),
    sp(0.378, 0.49, 0.07, 'Closed book', 'He steadies an ornamented volume that bears an image on its cover.'),
    sp(0.878, 0.595, 0.06, 'Elegant hand', 'Slender fingers hang loosely against the white linen of his garment.'),
], ['Cleveland Museum of Art: Portrait of a Prelate', 'https://clevelandart.org/art/1947.210'])
A('CMA150057', 'Leo Lehmann', 'An elderly artist in a plum velvet coat looks up from his drawing inside an oval.\nRudolf Lehmann painted his father, who was also a painter and printmaker and gave him his first lessons. A crayon holder is poised over the sheet, so that he may be drawing the very son who is painting him.', [
    sp(0.499, 0.318, 0.09, 'Intent gaze', 'Clear eyes under white hair study the viewer with warm attention.'),
    sp(0.217, 0.735, 0.08, 'Crayon holder', 'His hand grips the slim tool above a sheet of paper.'),
    sp(0.494, 0.904, 0.07, 'Books and tools', 'A thick volume and drawing things support his work at the front.'),
], ['Cleveland Museum of Art: Leo Lehmann', 'https://clevelandart.org/art/1980.268'])
A('CMA117030', 'Self-Portrait', 'A young man in a high white cravat turns from his chair to look calmly at the viewer.\nJoseph Paelinck came from a Belgian village, studied in Paris with Jacques-Louis David and later worked in Rome. He presents himself as a dandy, in quietly coloured fashionable clothes with a loose overcoat thrown about him.', [
    sp(0.436, 0.23, 0.09, 'Self-assured face', 'Cropped curls and long side whiskers frame a composed, steady look.'),
    sp(0.753, 0.49, 0.07, 'Resting hand', 'His hand drapes elegantly over the edge of the chair back.'),
    sp(0.215, 0.668, 0.1, 'Loose overcoat', 'A grey greatcoat slips from his shoulder in heavy, smooth folds.'),
], ['Cleveland Museum of Art: Self-Portrait', 'https://clevelandart.org/art/1937.575'])
A('CMA148967', 'Young Woman with a Mandolin, Portrait of Louison Köhler', 'A woman in white blouse and dark skirt plays a mandolin beside a table with a red cloth.\nFrançois Bonvin admired seventeenth-century Dutch and Spanish painting and joined its quiet realism to the French Realism of his own day. His model was Louison Köhler, his companion, who stayed with him until his death.', [
    sp(0.361, 0.417, 0.07, 'The player', 'She glances up from her instrument with a plain, open face.'),
    sp(0.722, 0.73, 0.08, 'Glass and salver', 'A clear glass on a metal tray catches the light beautifully.'),
    sp(0.822, 0.522, 0.08, 'Music stand', 'Open pages of music rest on a wooden stand before her.'),
], ['Cleveland Museum of Art: Young Woman with a Mandolin, Portrait of Louison Köhler', 'https://clevelandart.org/art/1977.124'])
A('CMA150021', 'Pollard Willow', 'A huge cut-back willow spreads its new shoots over a meadow where cattle rest and a man sits.\nLittle is known of Pierre Jean Boquet, though he seems to have spent time in Rome. The gentle, pastoral calm and golden light recall Claude Lorrain, while the gnarled trunk is observed with close, patient care.', [
    sp(0.362, 0.271, 0.12, 'Willow crown', 'Thin leafy rods sprout thickly from the knotted head of the tree.'),
    sp(0.84, 0.783, 0.06, 'Seated man', 'A figure in a dark hat rests on a plank in the shade.'),
    sp(0.689, 0.678, 0.07, 'Resting cow', 'A brown animal lies at ease in the sunny open pasture.'),
], ['Cleveland Museum of Art: Pollard Willow', 'https://clevelandart.org/art/1980.237'])
A('CMA715339', 'Still Life', 'Cups, a perforated strainer and patterned surfaces are broken into bright, overlapping planes.\nMaría Blanchard, a Spanish artist working in Paris, was part of the Cubist circle and shared studios with Juan Gris and Diego Rivera. She shows objects from several viewpoints at once and adds raised elements that play between flat image and solid thing.', [
    sp(0.26, 0.417, 0.08, 'Perforated shape', 'Rows of dots on a pale surface suggest a strainer or lid.'),
    sp(0.533, 0.835, 0.09, 'White cup', 'A round cup and saucer are split between light and dark halves.'),
    sp(0.465, 0.23, 0.07, 'Green cylinder', 'A tall green and white form rises through the middle of the design.'),
], ['Cleveland Museum of Art: Still Life', 'https://clevelandart.org/art/2026.37'])
A('CMA170082', 'Self-Portrait with Five Muses', 'A man with a very long beard is ringed by tiny winged women above a row of fruit and roses.\nHenry Church of Chagrin Falls, Ohio, was a self-taught painter, sculptor, musician and blacksmith. His miniature muses stand for the arts he loved, and one crowned figure with hammer and anvil honours his work at the forge.', [
    sp(0.473, 0.386, 0.08, 'The artist', 'Dark cap, sharp eyes and a flowing beard dominate the oval.'),
    sp(0.433, 0.104, 0.06, 'Muse overhead', 'A small winged figure hovers at the top among the clouds.'),
    sp(0.473, 0.897, 0.08, 'Peaches', 'Plump ripe fruit, a pear and a knife lie along the bottom.'),
], ['Cleveland Museum of Art: Self-Portrait with Five Muses', 'https://clevelandart.org/art/2012.30'])
A('CMA150055', 'Self-Portrait', 'A bearded man with a mass of dark hair turns his head to stare out from a grey ground.\nArmand Guillaumin painted himself while working full time for the railway and painting at night and weekends, often rejected by the Salon. He was a friend of Cézanne, Pissarro and Van Gogh and showed with the Impressionists.', [
    sp(0.632, 0.459, 0.1, 'Sombre eyes', 'A heavy brow shades a guarded and anxious sideways look.'),
    sp(0.341, 0.167, 0.1, 'Dark hair', 'Thick waves are brushed back high from the broad forehead.'),
    sp(0.644, 0.605, 0.09, 'Full beard', 'Rough dark strokes build the beard around the mouth and chin.'),
], ['Cleveland Museum of Art: Self-Portrait', 'https://clevelandart.org/art/1980.266'])
A('CMA150035', 'A Woman from the Arctic', 'A woman in fur clothing stands on a rocky shore with dogs, before icebergs and a grey sky.\nLéon Cogniet never visited the Arctic. He may have seen an Inuit woman from Labrador who was taken on a commercial tour of America and Europe, an exhibition of people that reflects the unequal curiosity of the age.', [
    sp(0.474, 0.323, 0.06, 'Her face', 'She looks steadily out, framed by dark hair and ornaments.'),
    sp(0.656, 0.689, 0.09, 'Sled dog', 'A large black and white dog stands close under her hand.'),
    sp(0.780, 0.418, 0.1, 'Icebergs', 'Jagged white masses of ice rise beyond the cold water.'),
], ['Cleveland Museum of Art: A Woman from the Arctic', 'https://clevelandart.org/art/1980.249'])
A('CMA152263', 'Portrait of a Man', 'A moustached man with a lace collar and red sash holds a staff and rests a hand on his hip.\nTanzio da Varallo worked mostly in northern Italy and was shaped by Caravaggio, seen in the strong light against darkness. The elaborate rapier hilt, of a type decorated in the late sixteenth century, is described with care.', [
    sp(0.494, 0.206, 0.08, 'Wary face', 'Lit from one side, the lined face looks out with sharp attention.'),
    sp(0.466, 0.866, 0.08, 'Rapier hilt', 'Curving bars of a finely worked sword guard glint near the bottom.'),
    sp(0.395, 0.511, 0.09, 'Red sash', 'A broad band of crimson crosses the dark buttoned doublet.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1985.143'])
A('CMA144270', 'Saint Paul the Hermit', 'A gaunt old man with a white beard raises his eyes from the darkness, clutching a staff.\nPaul fled to the desert to escape Roman persecution and is honoured as the first hermit, fed daily by a raven. Mattia Preti, trained in the wake of Caravaggio, joins fierce light and unsparing naturalism to suggest a heavenly meeting.', [
    sp(0.453, 0.271, 0.09, 'Upturned face', 'Eyes lifted and lips parted, he seems to answer a call from above.'),
    sp(0.651, 0.501, 0.1, 'Aged body', 'Harsh light traces the thin ribs and loose skin of long fasting.'),
    sp(0.665, 0.835, 0.12, 'Woven matting', "Coarse plaited leaves serve as the hermit's only rough garment."),
], ['Cleveland Museum of Art: Saint Paul the Hermit', 'https://clevelandart.org/art/1969.109'])
A('CMA94966', 'Catherine Greene', 'A woman in gleaming white satin and a blue wrap leans on a rock with her head on her hand.\nJohn Singleton Copley painted her for her husband, a Boston merchant. The antique-style costume is pure fancy and the pose comes from an English print, but the dazzling fabrics show exactly why patrons sought him out.', [
    sp(0.494, 0.219, 0.07, 'Thoughtful face', 'She looks out calmly, cheek propped lightly against her fingers.'),
    sp(0.442, 0.605, 0.11, 'White satin', 'Sharp highlights slide across the soft folds of the long gown.'),
    sp(0.675, 0.772, 0.08, 'Blue drapery', 'A sweep of rich blue silk loops across the figure.'),
], ['Cleveland Museum of Art: Catherine Greene', 'https://clevelandart.org/art/1915.527'])
A('CMA153406', 'Portrait of a Youth as Saint Sebastian', "A youth with long golden curls holds an arrow and raises one finger.\nSaint Sebastian was a Roman guard shot with arrows for his faith, but the clothes here belong to the late fifteenth century, so this is a contemporary sitter in saintly guise. Soft, smoky shadows show Marco d'Oggiono learning from Leonardo.", [
    sp(0.5, 0.282, 0.09, 'Soft gaze', 'Gentle shading rounds the features as the eyes drift to one side.'),
    sp(0.115, 0.164, 0.07, 'Arrow', 'The long shaft is the sign that identifies the martyred saint.'),
    sp(0.737, 0.71, 0.07, 'Raised finger', 'A delicate hand lifts in a gesture that seems to invite attention.'),
], ['Cleveland Museum of Art: Portrait of a Youth as Saint Sebastian', 'https://clevelandart.org/art/1986.9'])
A('CMA150046', 'Expulsion of Adam and Eve', "A tall angel in white points the way as Adam and Eve walk from the light into a stormy world.\nJohn Faed drew on Milton's Paradise Lost, in which the archangel Michael leads the pair out of Eden. Satan appears as a serpent in the foreground, and Michael carries a compass instead of the usual flaming sword.", [
    sp(0.537, 0.282, 0.09, 'Archangel', 'Great wings and a pale robe make Michael the source of authority.'),
    sp(0.564, 0.71, 0.09, 'Adam and Eve', 'Bowed and shielding their faces, the couple move off together.'),
    sp(0.698, 0.814, 0.06, 'Serpent', 'The coiled snake watches from the ground at their side.'),
], ['Cleveland Museum of Art: Expulsion of Adam and Eve', 'https://clevelandart.org/art/1980.258'])
A('CMA97155', 'Portrait of a Couple', 'A man and woman in rich black dress stand side by side, with their ages inscribed above.\nThe painter is still debated, but the work shows how Italian portraits could record an alliance through marriage. Jewels, weapons and costly cloth announce status, and the marten fur with a jewelled head at her waist stood for propriety.', [
    sp(0.275, 0.215, 0.07, 'Husband', 'Bearded and alert, he wears a heavy gold chain over black.'),
    sp(0.702, 0.229, 0.07, 'Wife', 'Pearls and a fine veil frame her pale and composed face.'),
    sp(0.6, 0.63, 0.07, 'Marten fur', 'The jewelled animal skin hangs from her girdle near her hand.'),
], ['Cleveland Museum of Art: Portrait of a Couple', 'https://clevelandart.org/art/1916.793'])
A('CMA95257', 'Street Singer and Child', 'A woman in a bonnet and red shawl clutches a sleeping child and holds out printed sheets.\nJohn Opie, of working-class origin, painted street life with unusual sympathy. Ballad singers often sold goods as well and had very low standing. By filling the frame with mother and child, he asks the viewer to meet them as people.', [
    sp(0.454, 0.25, 0.08, 'Singing mother', 'Her mouth is open in song while her eyes look aside.'),
    sp(0.731, 0.397, 0.08, 'Sleeping child', 'A flushed little face rests heavily against her shoulder in sleep.'),
    sp(0.693, 0.678, 0.06, 'Ballad sheet', 'She holds up a small printed paper in hope of a sale.'),
], ['Cleveland Museum of Art: Street Singer and Child', 'https://clevelandart.org/art/1916.1030'])
A('CMA95212', 'Hare, Spoonbill, and Fish', 'A white bird, a hare and several fish hang or lie against a warm reddish wall.\nNobody has yet firmly named the painter: Dutch, Spanish and Italian hands have all been proposed, and the fluid handling of the fish suggests an Italian. A small live bird flutters at the top, a sharp contrast to the game.', [
    sp(0.62, 0.368, 0.11, 'Spoonbill', 'The great white wings spread wide as the bird hangs head down.'),
    sp(0.183, 0.579, 0.09, 'Hare', 'The long brown body is strung up beside the silvery fish.'),
    sp(0.885, 0.092, 0.06, 'Live bird', 'A small bird beats its wings in the upper right corner.'),
], ['Cleveland Museum of Art: Hare, Spoonbill, and Fish', 'https://clevelandart.org/art/1916.1001'])
A('CMA97191', 'Portrait of a Woman as Saint Catherine', 'A young woman in bright pink holds a palm branch and rests beside a toothed wheel.\nSaint Catherine of Alexandria was to die on spiked wheels, which broke when she prayed, and she was then beheaded. Pier Francesco Foschi shows a Florentine sitter in her guise, with the wheel and the palm of victory as her signs.', [
    sp(0.419, 0.271, 0.08, 'Steady look', 'A cool, direct gaze meets the viewer from beneath a sheer veil.'),
    sp(0.159, 0.433, 0.08, 'Martyr’s palm', 'The long green frond symbolises the triumph of spirit over flesh.'),
    sp(0.112, 0.71, 0.07, 'Broken wheel', 'Part of the spiked wheel shows at the left by her hands.'),
], ['Cleveland Museum of Art: Portrait of a Woman as Saint Catherine', 'https://clevelandart.org/art/1916.825'])
A('CMA147447', 'Portrait of a Woman, Possibly Elizabeth Boothby', 'A young woman in lilac silk and fine lace looks out from a painted oval of stone.\nThe sitter may be Elizabeth Boothby, daughter of a London merchant. Hair jewels, silver thread and costly lace advertise wealth. Cornelis Jonson was born in London, and the picture shows how close English and Dutch portrait traditions were.', [
    sp(0.502, 0.376, 0.09, 'Fresh face', 'Dark eyes and rosy cheeks are modelled with a gentle smoothness.'),
    sp(0.285, 0.167, 0.06, 'Red feather', 'A bright plume and jewels crown her carefully dressed hair.'),
    sp(0.502, 0.668, 0.09, 'Lace ruff', 'Layers of intricate openwork are painted thread by patient thread.'),
], ['Cleveland Museum of Art: Portrait of a Woman, Possibly Elizabeth Boothby', 'https://clevelandart.org/art/1973.185'])
A('CMA96263', 'Portrait of Jean Terford David', 'A young officer in a dark coat and crimson sash stands against a clouded sky.\nThomas Sully painted thousands of pictures, mostly portraits. This sitter, born in France, had recently married and served as an American paymaster in the War of 1812. The single fringed epaulette shows his rank, and the angled pose gives him dash.', [
    sp(0.535, 0.209, 0.09, 'Young officer', 'Dark curls and a turned head give a romantic, confident air.'),
    sp(0.722, 0.449, 0.07, 'Epaulette', 'Silver fringe on one shoulder marks his rank in the army.'),
    sp(0.441, 0.814, 0.1, 'Crimson sash', 'A broad red band knotted at the waist brightens the uniform.'),
], ['Cleveland Museum of Art: Portrait of Jean Terford David', 'https://clevelandart.org/art/1916.1979.1'])
A('CMA155822', 'Nathaniel Olds', "A man with tousled dark hair looks through a curious pair of green tinted spectacles.\nThe glasses have four lenses, two of them hinged side shields, a type worn to guard tender eyes from glare, dust and wind. The painter, Jeptha Homer Wade, later founded Western Union and became one of Cleveland's richest men.", [
    sp(0.486, 0.309, 0.09, 'Tinted spectacles', 'Green lenses with side pieces are the most striking thing in the picture.'),
    sp(0.46, 0.689, 0.09, 'White shirt front', 'Bright linen and a high collar stand out against the black coat.'),
    sp(0.925, 0.772, 0.07, 'Red chair', 'A small touch of scarlet upholstery shows behind his dark shoulder.'),
], ['Cleveland Museum of Art: Nathaniel Olds', 'https://clevelandart.org/art/1991.134.2'])
A('CMA122346', 'Portrait of Charlotte and Sarah Carteret-Hardy', "Two young women sit close together, one resting her hands on the other's shoulder.\nCharlotte and Sarah were nineteen and twenty-one, and the portrait marked Sarah's marriage. Thomas Lawrence was in great demand for stylish likenesses but worked slowly: begun in 1801, this one was still unfinished five years later.", [
    sp(0.289, 0.313, 0.07, 'Charlotte', 'Leaning in from the left, she looks out with a soft smile.'),
    sp(0.67, 0.334, 0.07, 'Sarah', 'The bride turns her eyes aside, calm in her white gown.'),
    sp(0.696, 0.442, 0.05, 'Coral necklace', 'A string of orange-red beads glows against pale skin and muslin.'),
], ['Cleveland Museum of Art: Portrait of Charlotte and Sarah Carteret-Hardy', 'https://clevelandart.org/art/1942.642'])
A('CMA145135', 'Portrait of Anne Louis Goislard de Montsabert, Comte de Richbourg-le-Toureil', 'A young man in an open shirt and powdered wig is wrapped in a swirl of orange-red cloth.\nNicolas de Largillière brings the sitter, aged twenty-six, close to the surface for an informal effect, down to the powder dusting his shoulders. Warm colour and thick brushwork show how closely he had studied Flemish masters such as Van Dyck.', [
    sp(0.506, 0.261, 0.08, 'Easy expression', 'A level gaze and slight smile suggest a relaxed and easy self-confidence.'),
    sp(0.381, 0.277, 0.08, 'Powdered wig', 'Long grey curls fall loosely onto the dark velvet shoulders.'),
    sp(0.734, 0.689, 0.11, 'Swirling drapery', 'Deep folds of warm red cloth sweep around the body.'),
], ['Cleveland Museum of Art: Portrait of Anne Louis Goislard de Montsabert, Comte de Richbourg-le-Toureil', 'https://clevelandart.org/art/1970.31'])
A('CMA143140', 'Study, North Conway, New Hampshire', 'Broken boulders, moss and splintered branches fill a riverbed at the edge of a dense wood.\nDavid Johnson studied this spot with great exactness. North Conway was a popular base for visitors to the White Mountains, though guidebooks warned that scrambling into such wild corners could easily end in injury.', [
    sp(0.214, 0.342, 0.09, 'Mossy boulder', 'A great tilted block wears a green cap of moss.'),
    sp(0.61, 0.608, 0.06, 'Trickle of water', 'A thin white stream of water slips down between the jumbled stones.'),
    sp(0.793, 0.468, 0.1, 'Pink rock', 'Cracked slabs in warm tones are drawn face by sharp face.'),
], ['Cleveland Museum of Art: Study, North Conway, New Hampshire', 'https://clevelandart.org/art/1967.125'])
A('CMA123435', 'Sophie Crouzet', 'A young woman in a high-waisted white dress turns from her writing table, a paper in hand.\nThe simple muslin recalls ancient Roman dress and earlier English fashion. After the French Revolution clothing could signal political loyalty and character. Louis Hersent sets the pale figure against cool grey panelling with great clarity.', [
    sp(0.509, 0.292, 0.08, 'Over the shoulder', 'She looks back at the viewer with a bright, open expression.'),
    sp(0.438, 0.553, 0.08, 'Inkstand and quill', 'Writing things on the table suggest a letter in progress.'),
    sp(0.6, 0.647, 0.09, 'White muslin', 'The light fabric and short puffed sleeve are painted very delicately.'),
], ['Cleveland Museum of Art: Sophie Crouzet', 'https://clevelandart.org/art/1943.659'])
A('CMA150043', 'Still Life with Herring, Bread, and Cheese', 'Smoked herrings hang above a wedge of cheese, a loaf, a knife and a metal cup.\nAlexandre-Gabriel Decamps made a set of pictures for his own dining room, each showing a stage of a meal. Here he delights in contrasting textures, and a Latin motto above praises the virtue of living on little.', [
    sp(0.686, 0.23, 0.08, 'Smoked herrings', 'Their golden, wrinkled skins shine against the deep brown of the wall.'),
    sp(0.317, 0.741, 0.08, 'Soft cheese', 'A white wedge rests on a plate beside the knife.'),
    sp(0.774, 0.657, 0.06, 'Crusty loaf', 'Rough bread with a pale crumb sits behind the blade.'),
], ['Cleveland Museum of Art: Still Life with Herring, Bread, and Cheese', 'https://clevelandart.org/art/1980.254.2'])
A('CMA149769', 'Susanna Anderson Rose', 'An elderly woman in a lace bonnet with blue ribbons and a fur cloak gazes aside.\nFrederick Sandys painted the sitter at sixty-seven, recording every line of the face, the silver curls and pale blue eyes. The crisp detail and love of older art place the work close to the Pre-Raphaelites.', [
    sp(0.433, 0.362, 0.08, 'Lined face', 'Each wrinkle and the watery blue eyes are observed without flattery.'),
    sp(0.512, 0.125, 0.08, 'Lace bonnet', 'Delicate frills and a broad azure ribbon surround her curls.'),
    sp(0.906, 0.167, 0.07, 'Window view', 'A small glimpse of garden and building opens at the upper right.'),
], ['Cleveland Museum of Art: Susanna Anderson Rose', 'https://clevelandart.org/art/1979.81'])
A('CMA142659', 'The Cliffs at Beg-ar-Fry, Saint-Jean-du-Doigt', "Vivid green cliffs plunge into a churning sea of blue, turquoise and white foam in Brittany.\nMaxime Maufra left business to paint and worked along the coasts of Normandy and Brittany. After meeting Gauguin's circle at Pont-Aven he began to turn what he saw into bold, flat shapes of strong colour.", [
    sp(0.153, 0.263, 0.09, 'Green headland', 'A broad slope of bright grass crowns the dark rock.'),
    sp(0.437, 0.852, 0.09, 'Dark rock', 'A rounded mass breaks the surf in the near foreground.'),
    sp(0.773, 0.451, 0.1, 'Open sea', 'Short curling strokes set the deep blue water in motion.'),
], ['Cleveland Museum of Art: The Cliffs at Beg-ar-Fry, Saint-Jean-du-Doigt', 'https://clevelandart.org/art/1966.382'])
A('CMA97421', '“Old Pat,” The Independent Beggar', "A weathered man with tangled hair and grizzled stubble stares out from under a heavy brow.\nSamuel Lovett Waldo was a successful society portrait painter in New York. This study, perhaps of a man named Patrick MacGregor, unsettles the city's picture of its own prosperity, and his forceful look asks for more than pity.", [
    sp(0.519, 0.292, 0.09, 'Piercing eyes', 'Red-rimmed and direct, they hold the viewer without any pleading.'),
    sp(0.519, 0.501, 0.09, 'Grey stubble', 'Short rough strokes give the chin a grizzled, unshaven texture.'),
    sp(0.191, 0.751, 0.1, 'Worn coat', 'A coarse brown garment is brushed in broadly and simply.'),
], ['Cleveland Museum of Art: “Old Pat,” The Independent Beggar', 'https://clevelandart.org/art/1916.998'])
A('CMA148964', 'View of Saint-Cloud, Near the Seine', 'A wooded park falls away to a village and the winding Seine under a clear evening sky.\nThe royal château of Saint-Cloud was famous for terraced gardens above the river, and this view was a popular one. Little is known of Alexandre Pau de Saint-Martin, whose surviving works are chiefly landscapes.', [
    sp(0.641, 0.521, 0.07, 'The Seine', 'A pale ribbon of river glints in the middle distance.'),
    sp(0.173, 0.474, 0.09, 'Wooded slope', 'Dense dark trees of the park climb the hill at the left.'),
    sp(0.092, 0.916, 0.07, 'Road', 'A sandy track curves past rows of young trees below.'),
], ['Cleveland Museum of Art: View of Saint-Cloud, Near the Seine', 'https://clevelandart.org/art/1977.121'])
A('CMA128393', 'Still Life with Rayfish', 'A split rayfish is strung across the top above a red kettle and round fruit on a white cloth.\nChaïm Soutine often painted carcasses, stressing their vulnerability and violent deaths. The fish appears to cry out like a person, and may carry some of his own remembered hardship, in thick, convulsive paint.', [
    sp(0.39, 0.157, 0.09, 'Face of the fish', 'Mouth and nostrils on the underside look startlingly like a human face.'),
    sp(0.221, 0.689, 0.09, 'Red kettle', 'The metal pot twists and leans as if recoiling from above.'),
    sp(0.638, 0.783, 0.08, 'Fruit', 'Ripe red and yellow shapes cluster on the crumpled white cloth.'),
], ['Cleveland Museum of Art: Still Life with Rayfish', 'https://clevelandart.org/art/1951.357'])
A('CMA148365', 'Landscape Near Paris', 'A vast plain and a dark hill lie beneath heavy rolling clouds, with tiny figures on a track.\nGeorges Michel never went to Italy and painted only French places, probably here near Paris. His love of Dutch art earned him the nickname of the French Ruisdael, and light, sky and space are his real subjects.', [
    sp(0.61, 0.21, 0.12, 'Storm clouds', 'Dark masses roll across the sky and threaten the land below.'),
    sp(0.417, 0.765, 0.06, 'Figures', 'A few small travellers give scale to the lonely sweep of ground.'),
    sp(0.773, 0.81, 0.08, 'Winding road', 'A pale track catches the light and leads the eye inward.'),
], ['Cleveland Museum of Art: Landscape Near Paris', 'https://clevelandart.org/art/1975.78'])
A('CMA150118', 'The Bathers, Souvenir of the Banks of the Anio River at Tivoli', 'Women bathe and rest beside a still river under tall, drooping trees and distant blue cliffs.\nThéodore Caruelle d’Aligny studied in Italy in the 1820s, drawing around Tivoli. He painted this view decades later in France from memory and studies, arranging the foliage into a calm, idealised retreat far from city life.', [
    sp(0.58, 0.736, 0.07, 'Standing bather', "A pale figure stands at the water's edge in the sunlight."),
    sp(0.183, 0.813, 0.08, 'Resting group', 'Companions sit together on the grassy bank at the left.'),
    sp(0.58, 0.286, 0.11, 'Willows', 'Long trailing branches form soft curtains of green over the river.'),
], ['Cleveland Museum of Art: The Bathers, Souvenir of the Banks of the Anio River at Tivoli', 'https://clevelandart.org/art/1980.4'])
A('CMA163042', 'Apollo, God of Light, Eloquence, Poetry, and the Fine Arts with Urania, Muse of Astronomy', "Apollo stands with a laurel wreath held out, while Urania leans on a globe and gazes up at him.\nCharles Meynier painted this for a set of five pictures on Apollo and the Muses, commissioned to decorate a businessman's house in Toulouse. The smooth forms and clear light follow the Neoclassical taste of revolutionary France.", [
    sp(0.099, 0.14, 0.07, 'Laurel wreath', 'The god extends the crown that rewards achievement in the arts.'),
    sp(0.73, 0.303, 0.07, 'Urania', 'The muse of astronomy rests her chin and looks up thoughtfully.'),
    sp(0.594, 0.209, 0.07, 'Lyre', 'His golden stringed instrument, the sign of poetry and music, stands between them.'),
], ['Cleveland Museum of Art: Apollo, God of Light, Eloquence, Poetry, and the Fine Arts with Urania, Muse of Astronomy', 'https://clevelandart.org/art/2003.6.3'])
A('CMA307326', 'Portrait of Francesca Gommi Maratti', "A dark-haired woman in blue and gold displays a drawing and glances away to the side.\nCarlo Maratti married Francesca Gommi in 1700, after many years together and the birth of their daughter. The drawing she shows depicts Venus forging love's darts for Cupid, an allegorical compliment to his new wife.", [
    sp(0.469, 0.303, 0.08, 'Sidelong glance', 'Curled hair and pearl drops frame a confident, thoughtful face.'),
    sp(0.841, 0.626, 0.09, 'Drawing', 'The sheet with small classical figures is turned towards the viewer.'),
    sp(0.593, 0.908, 0.06, 'Silver dish', 'A shallow vessel rests on the red table at the front.'),
], ['Cleveland Museum of Art: Portrait of Francesca Gommi Maratti', 'https://clevelandart.org/art/2018.1'])
A('CMA124804', 'The Contemplator', "A reclining figure gazes up at a crescent moon and faint stars in a haze of brown.\nEugène Carrière painted it as one of five works marking Victor Hugo's centenary, inspired by the poem Boaz Sleeping. The moon was thought to stir poets to inspiration and melancholy, and everything here dissolves like a dream.", [
    sp(0.193, 0.599, 0.08, 'Dreaming face', 'The head tips back softly, barely emerging from the shadow.'),
    sp(0.742, 0.125, 0.07, 'Crescent moon', 'A thin curve of light hangs at the top of the sky.'),
    sp(0.163, 0.237, 0.09, 'Faint stars', 'Small dim sparks are scattered through the veiled night air.'),
], ['Cleveland Museum of Art: The Contemplator', 'https://clevelandart.org/art/1946.283'])
A('CMA320778', 'Banks of the Oise at Dawn', 'A quiet river curves between pale banks and misty trees, built entirely from small dots of colour.\nLouis Hayet was an early Neo-Impressionist. Seen from a distance, his separate touches of pink, orange, blue, yellow and green blend into the soft light of early morning, before the sun is fully up.', [
    sp(0.325, 0.754, 0.09, 'Reflections', 'Trees are mirrored faintly in the still water of the river.'),
    sp(0.559, 0.739, 0.05, 'Small boat', 'A small dark craft lies moored close to the right-hand bank.'),
    sp(0.671, 0.825, 0.08, 'Path on the bank', 'Warm pink and violet dots shape the slope in the foreground.'),
], ['Cleveland Museum of Art: Banks of the Oise at Dawn', 'https://clevelandart.org/art/2019.18'])
A('CMA149396', 'The Artist in His Room at the Villa Medici, Rome', 'A young man stands reading in a bare grey room, beside an open window on the Roman countryside.\nLéon Cogniet won the Prix de Rome in 1817, which brought him to the French Academy at the Villa Medici. A helmet, shield and swords at the left recall his calling as a painter of history.', [
    sp(0.411, 0.553, 0.09, 'Open window', 'Bright fields and cypresses contrast with the cool shadowed walls.'),
    sp(0.609, 0.699, 0.07, 'Reading artist', 'Absorbed in a letter, the painter stands near his bed.'),
    sp(0.127, 0.449, 0.08, 'Arms and armour', 'A plumed helmet and weapons hang ready as studio props.'),
], ['Cleveland Museum of Art: The Artist in His Room at the Villa Medici, Rome', 'https://clevelandart.org/art/1978.51'])
A('CMA110566', 'Allegorical Figure', 'A woman in red with one breast bare rests among pieces of armour and looks upward.\nBernardo Strozzi painted several figures representing the arts and learning. Scholars now see Minerva here: the goddess of war has laid her armour aside for quieter pursuits, and her raised eyes seek inspiration from above.', [
    sp(0.494, 0.177, 0.07, 'Upward gaze', 'Her lifted face suggests wisdom waiting for a higher idea.'),
    sp(0.121, 0.417, 0.07, 'Helmet', 'The gleaming steel is put aside, still close under her hand.'),
    sp(0.727, 0.689, 0.09, 'Red skirt', 'Broad folds of crimson sweep down to her sandalled feet.'),
], ['Cleveland Museum of Art: Allegorical Figure', 'https://clevelandart.org/art/1929.133'])
A('CMA150841', 'A Painter', 'A man in old-fashioned dress crouches on a stool, bent closely over a small canvas.\nErnest Meissonier often showed artists and musicians of earlier centuries at work, here in a costume about a hundred years out of date. The picture on the easel shows a nymph and satyr, and he exhibited the scene in 1857.', [
    sp(0.449, 0.333, 0.07, 'Concentration', 'His face nearly touches the work as he adds fine strokes.'),
    sp(0.277, 0.333, 0.06, 'Canvas on the easel', 'A warm-toned scene from ancient myth is slowly taking shape before him.'),
    sp(0.531, 0.094, 0.06, 'Studio bust', 'A sculpted head presides from the top of the dark cabinet.'),
], ['Cleveland Museum of Art: A Painter', 'https://clevelandart.org/art/1982.247'])
A('CMA159504', 'The Sunlight', 'A monk in white leans in a deep window recess and looks out at the bright landscape.\nMonastic life was a popular subject in Munich, where Ture Nikolaus Cederström spent much of his career. A finger marks his place in a book, and his relaxed absorption suggests longing for the world outside the walls.', [
    sp(0.590, 0.249, 0.07, 'Lifted face', 'Eyes half closed, he turns towards the warmth and light.'),
    sp(0.399, 0.568, 0.05, 'Marked book', 'The small volume waits in his hand while his thoughts wander.'),
    sp(0.34, 0.313, 0.08, 'View outside', 'Fresh green foliage fills the window with the colours of summer.'),
], ['Cleveland Museum of Art: The Sunlight', 'https://clevelandart.org/art/1996.274'])
A('CMA121946', 'Portrait of Mrs. Leneve', 'A woman in black bodice and pale blue satin stands before a curtain and evening sky.\nPeter Lely gave her the heavy lids, soft chin and long fingers admired in the seventeenth century. Later repainting had altered her face to suit modern taste, and these changes were removed so that she looks as he intended.', [
    sp(0.493, 0.249, 0.07, 'Heavy lids', 'Half-lowered eyes and pearl drops give the fashionable languid air.'),
    sp(0.262, 0.553, 0.1, 'Blue satin', 'A shimmering wrap swirls loosely around her arm and waist.'),
    sp(0.891, 0.71, 0.06, 'Pointing hand', 'Long slender fingers extend gracefully towards the right edge of the picture.'),
], ['Cleveland Museum of Art: Portrait of Mrs. Leneve', 'https://clevelandart.org/art/1942.247'])
A('CMA129803', 'Tobias and the Angel', 'A winged angel leans from a rock and points while a boy kneels to draw a fish from the water.\nFrancesco Guardi painted a series on meetings between people and angels. Tobias, sent on an errand for his blind father, is guided by Raphael in disguise, and the fish will provide the cure.', [
    sp(0.631, 0.384, 0.09, 'Raphael', 'The angel bends forward with wide wings and directs the boy.'),
    sp(0.336, 0.753, 0.07, 'Tobias', 'The young traveller crouches at the stream to seize the fish.'),
    sp(0.519, 0.767, 0.06, 'Dog', 'A white dog waits close beside its master on the bank.'),
], ['Cleveland Museum of Art: Tobias and the Angel', 'https://clevelandart.org/art/1952.235.2'])
A('CMA159270', 'The Slotskirken of Christiansborg, Copenhagen', 'Light falls softly through the dome of a tall neoclassical chapel where a few visitors stand.\nThe royal chapel of Christiansborg was completed in 1826. Heinrich Hansen, probably inspired by Dutch church interiors of the seventeenth century, records its architecture faithfully, with angels carved in the curved corners below the dome.', [
    sp(0.453, 0.167, 0.09, 'Dome and arches', 'Coffered vaults rise in pale tiers towards the hidden skylight.'),
    sp(0.453, 0.699, 0.06, 'Altar and cross', 'A golden cross marks the focus at the end of the aisle.'),
    sp(0.761, 0.814, 0.07, 'Woman in green', 'A lone figure in a white cap stands near the benches.'),
], ['Cleveland Museum of Art: The Slotskirken of Christiansborg, Copenhagen', 'https://clevelandart.org/art/1995.66'])
A('CMA157228', 'A Calm Watering Place—Extensive and Boundless Scene with Cattle', "Cattle drink and rest at the water's edge while a ferry brings passengers across.\nAlvan Fisher was among the first Americans to specialise in landscape, finding it more profitable and pleasant than portraits. The handsome herd, golden distance and well-dressed travellers together present country life as prosperous, settled and calm.", [
    sp(0.376, 0.763, 0.09, 'Drinking cattle', 'A white cow and companions wade into the shallow water.'),
    sp(0.508, 0.662, 0.07, 'Ferry', 'A low boat crowded with figures crosses to the shore.'),
    sp(0.773, 0.317, 0.11, 'Great trees', 'A dense bank of foliage closes the view on the right.'),
], ['Cleveland Museum of Art: A Calm Watering Place—Extensive and Boundless Scene with Cattle', 'https://clevelandart.org/art/1994.106'])
A('CMA83635', 'Breton Landscape', 'Patches of green, rust and violet form rolling fields, crossed by slender trees under a grey sky.\nJan Verkade, a Dutch painter, was captivated by Brittany, so unlike Amsterdam, and there converted to Catholicism. Flat, outlined areas of colour simplify the land before his art later turned towards religious painting.', [
    sp(0.521, 0.179, 0.08, 'Round treetop', 'A single dark green crown rises against the narrow sky.'),
    sp(0.328, 0.334, 0.1, 'Coloured fields', 'Flat bands of rust, violet and green climb up the hillside.'),
    sp(0.758, 0.856, 0.09, 'Boulders', 'Blue and green rounded shapes lie across the orange ground.'),
], ['Cleveland Museum of Art: Breton Landscape', 'https://clevelandart.org/art/2020.117'])
A('CMA173656', 'Maternal Solicitude', 'A doe stands alert in the snow over her fawns as a black raven approaches with raised wings.\nOne fawn lies dying, and the hungry bird waits. Arthur Fitzwilliam Tait, born in England, specialised in animal pictures for private buyers and was himself a keen hunter, yet here invites sympathy for the deer.', [
    sp(0.397, 0.312, 0.07, 'Watchful doe', 'Head lifted and ears forward, the mother confronts the intruder.'),
    sp(0.549, 0.761, 0.07, 'Fallen fawn', 'The weak young one is curled motionless in the snow.'),
    sp(0.193, 0.661, 0.08, 'Raven', 'Spread black wings make a harsh shape against the white slope.'),
], ['Cleveland Museum of Art: Maternal Solicitude', 'https://clevelandart.org/art/1915.693'])
A('CMA172828', 'Holiday on the Hudson', 'Rowing boats crowd a landing stage on deep blue water, as people in light summer clothes wait.\nGeorge Luks usually painted gritty tenement life, so this sunny scene of middle-class leisure is unusual for him. Thick strokes set the hulls and their long reflections rocking gently on the broad Hudson River.', [
    sp(0.244, 0.462, 0.07, 'Boatman', 'A man in a yellow shirt stands upright in a white boat.'),
    sp(0.783, 0.377, 0.08, 'Parasols', 'Ladies in pale dresses shade themselves on the crowded pier.'),
    sp(0.254, 0.852, 0.1, 'Reflections', 'Broken vertical strokes mirror the boats in the rippling river.'),
], ['Cleveland Museum of Art: Holiday on the Hudson', 'https://clevelandart.org/art/1933.2291'])
A('CMA135517', 'The Circus', 'Performers, clowns and a rider fill a bright ring beneath a tall roof, watched by packed stands.\nThe attribution to Suzanne Valadon is disputed: some reject it, others see an unusual early work, signed and dated 1889. Valadon taught herself, modelled for Renoir and others, and was the mother of Maurice Utrillo.', [
    sp(0.376, 0.477, 0.07, 'Bareback rider', 'A woman in a pale skirt sits on a chestnut horse.'),
    sp(0.559, 0.665, 0.08, 'Clowns', 'Costumed figures tumble and caper on the sand in the middle.'),
    sp(0.224, 0.828, 0.09, 'Audience', 'Dark hats and backs of spectators line the near side.'),
], ['Cleveland Museum of Art: The Circus', 'https://clevelandart.org/art/1958.56'])
A('CMA99443', 'Jeremiah Belknap', "A boy of about seven stands very upright in a grown man's style of coat, with a dog beside him.\nJoseph Badger began as a painter of houses and signs in Boston before turning to portraits. He often gave children fruit and pets: the ripening peach suggests growing up, and the dog stands for loyalty.", [
    sp(0.507, 0.188, 0.07, 'Serious face', 'The child looks out solemnly with neatly drawn back hair.'),
    sp(0.497, 0.536, 0.05, 'Peach', 'He holds the fruit, a sign of youth coming to maturity.'),
    sp(0.753, 0.814, 0.08, 'Dog', 'The spaniel sits up and raises a paw towards its young master.'),
], ['Cleveland Museum of Art: Jeremiah Belknap', 'https://clevelandart.org/art/1919.1016'])

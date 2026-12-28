# Met batch 230: European paintings from the Metropolitan Museum of Art (two hotspots each; thin sourcing).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET435703', 'Weaning the Calves',
  'A cow and a group of young calves gather on a stony slope, with one calf lying curled up on the ground at the right. Fallen branches and a rough fence lie among the rocks, and a long ridge of pale mountains stretches across the horizon under a soft sky.\nRosa Bonheur signed and dated this in 1879. She was the most famous animal painter of her day, and she made close studies of livestock before painting them.',
  [sp(0.75, 0.7, 0.07, 'Calf at rest', 'The calf curled up in the dirt is painted in warm gold and is one of the quietest and most carefully drawn animals in the group.'),
   sp(0.55, 0.12, 0.12, 'Mountain range', 'The distant peaks are painted in thin, cool pink and grey, which makes the foreground animals seem warmer and more solid.')])

A('MET435711', 'An Egyptian Peasant Woman and Her Child',
  'A tall woman in a dark robe stands against a pale, empty ground, with a bare child sleeping across her shoulders and the child\'s feet crossed in front of her. A silver bracelet, a strand of beads and a red tassel on a cord can be seen against the black cloth.\nLéon Bonnat painted this in 1869 to 1870, after a journey to Egypt. The strong vertical composition and the plain background are close to the manner of Spanish painting that he admired.',
  [sp(0.37, 0.46, 0.05, 'Silver bracelet', 'A bright bracelet circles the wrist that supports the child, one of the few shining highlights in the dark clothing.'),
   sp(0.55, 0.58, 0.05, 'Red tassel', 'A red cord with a tassel hangs from her neck, a small spot of strong colour on the black robe.')])

A('MET436065', 'Children and a Cow',
  'Two boys with long herding staffs stand beside a large red-and-white cow, while a girl in a turquoise dress sits on the grass with a lamb in her lap. A little dog runs through the bushes, and a goat peeks in from the left edge. A broad, cloudy sky rises above the green pasture.\nThe picture was painted about 1635 to 1639 and is attributed to Aelbert Cuyp of Dordrecht. It is an early example of the animal and pasture scenes that Dutch painters made popular.',
  [sp(0.44, 0.68, 0.05, 'Small dog', 'The white and brown dog trots in the lower middle, a lively touch that is easy to overlook beside the large cow.'),
   sp(0.9, 0.87, 0.05, 'Straw hat', 'A broad-brimmed hat lies on the grass at the girl\'s side, with its inner lining painted in pale yellow.')])

A('MET436191', 'Diana',
  'The goddess Diana strides forward in a pale yellow drapery with a bow in her hand, a quiver at her side and a young cupid at her feet holding a lit torch. Her companions crowd around her, and a large greyhound runs close to her side under a canopy of dark trees.\nNarcisse-Virgile Diaz de la Peña painted this in 1849. The dark leafy setting and glowing flesh recall the late work of Correggio and other painters of the Renaissance whom he admired.',
  [sp(0.75, 0.7, 0.1, 'The greyhound', 'The hound runs next to Diana with its long snout lowered, and it signals her role as goddess of the hunt.'),
   sp(0.75, 0.45, 0.06, 'The bow', 'Her bow is held low in one hand, drawn as a thin curve against the dark cloth behind it.')])

A('MET436347', 'Trompe l\'oeil with Palettes and Miniatures',
  'Painted objects seem to hang and rest on a plain wooden board: two palettes with dabs of colour, a pair of compasses, a small oval portrait, a print pinned at the top right, and a sheet of paper curled back to reveal a tiny scene of two monks. A brush, knife and pot of paint lie on a narrow shelf below.\nJean François de Le Motte painted the picture to trick the eye. Artists\' tools were a favourite subject for such pictures because they allowed painters to show their skill.',
  [sp(0.15, 0.1, 0.1, 'Palette with colour', 'The palette on its nail is covered with fresh dabs of paint in red, yellow, blue and white, and every one casts a tiny shadow.'),
   sp(0.8, 0.28, 0.07, 'Pinned print', 'A small engraving is held to the board by a single pin and curls slightly at the corner.')])

A('MET436423', 'The Night-Hag Visiting Lapland Witches',
  'A pale, heavy figure wrapped in a black fur cloak kneels over a small child lying on a white cloth, her face raised in a howl. A shaft of light breaks through dark clouds at the top and a band of riders and witches sweeps across the right background. A jagged blade is held up at the right.\nHenry Fuseli painted this in 1796. The scene is taken from John Milton\'s poem Paradise Lost, and Fuseli favoured such dark, dream-like subjects.',
  [sp(0.74, 0.74, 0.06, 'The blade', 'A long pale blade held by a hand at the right catches the light and points toward the figures on the left.'),
   sp(0.57, 0.12, 0.08, 'Break in the clouds', 'The brightest part of the painting is the burst of light at the top, which lights up the heavy clouds.')])

A('MET436424', 'A Basket and Birds',
  'Small dead birds with red and brown feathers lie on a dark stone ledge beside a tall wicker basket, while a larger bird with white wings lies in front. The background fades into deep brown shadow, and the light picks out the feathers one by one.\nJan Fyt, an Antwerp specialist in game and animal pieces, made this still life in the seventeenth century. Such hunting trophies were often painted for wealthy hunters and collectors.',
  [sp(0.28, 0.2, 0.1, 'Woven basket', 'The basket handle and thick wicker are drawn in long, rough strokes of brown and ochre, which gives a convincing coarse texture.'),
   sp(0.65, 0.88, 0.08, 'Small finches', 'A group of finches with red breasts lies on the ledge, and their bright colour stands out in a dark picture.')])

A('MET436425', 'A Hare and Birds',
  'A large hare lies on its side on a dark floor, its legs stretched out and its head resting on a bundle of straw, with small birds in front and a group of birds hung by their feet at the upper left. The paint is loose and warm, and the fur is built up in thick strokes of orange, white and brown.\nJan Fyt painted this in the seventeenth century. The soft handling of the fur shows why he was so highly regarded as a painter of animals.',
  [sp(0.23, 0.22, 0.07, 'Birds hung by their feet', 'A small bundle of birds hangs from a cord at the upper left, balancing the weight of the hare below.'),
   sp(0.68, 0.88, 0.06, 'A chaffinch', 'A bird with a pink breast lies near the front, painted with quick, thick dabs of colour.')])

A('MET436725', 'Grandmother\'s Treasure',
  'In a dim cottage room, an old woman dozes in a high-backed chair while a girl in a white cap sits nearby and reads from a large book on her lap. A window lets in a faint light, and blue and white tiles decorate the wall behind them. A row of pots and fruit sits on the mantel at the top.\nJozef Israëls was a leading painter of the Hague School. His quiet interiors with ordinary people drew on the example of Rembrandt.',
  [sp(0.45, 0.37, 0.08, 'Painted tiles', 'The blue-and-white tiles behind the chair show tiny windmills and figures, a typical piece of Dutch domestic decoration.'),
   sp(0.34, 0.88, 0.06, 'Shoes on the floor', 'A pair of small shoes lies on the brick floor beside the girl, which is a homely detail that suggests she has kicked them off.')])

A('MET436890', 'Battle Scene',
  'A cavalry battle rages below a round fortress, with horsemen in turbans and plumed hats clashing in dust and smoke, and several figures fallen in the foreground. A broken tree rises at the left and a mountain range disappears into storm clouds on the right.\nJohannes Lingelbach painted this in 1671. Dutch and Flemish painters often made small, busy battle scenes like this, which concentrate on the movement of men and horses rather than on a specific historic event.',
  [sp(0.36, 0.52, 0.08, 'Round fortress', 'The tower flies a red pennant and is wrapped in smoke, which marks it as the object of the fight.'),
   sp(0.53, 0.78, 0.07, 'White horse', 'The pale horse rearing in the middle of the dark crowd is the brightest point and anchors the composition.')])

A('MET436936', 'Nuns at Work',
  'In a warm, dim workroom lit by a high window, five nuns sit at their tasks: one spins thread, two work with white cloth, and another bends over a sewing table. A seventh figure walks in at the back carrying something on a tray, while shelves of pots and jugs line the wall at the right.\nThe picture is by a follower of Alessandro Magnasco, a Genoese painter who liked small, shadowy scenes of monks and nuns, painted in quick, flickering strokes.',
  [sp(0.4, 0.06, 0.06, 'Leaded window', 'The window glass is painted in pale blue-green squares, and it is the cool note in an otherwise brown and yellow picture.'),
   sp(0.68, 0.55, 0.07, 'Spinning wheel', 'The wheel at the right edge of the group is drawn with thin quick lines and shows that the women are making thread as well as cloth.')])

A('MET436971', 'The Flood Gate',
  'A red-brown cow stands in a shallow stream at the edge of a green meadow, lifting her head toward the viewer, beside a timber sluice gate that holds back the water. More cows graze in the distance under a huge, stormy sky with sunlit white clouds.\nÉmile van Marcke, a French painter of cattle, shows a gently rolling pasture in a rainy light. The wide sky takes up more than half of the picture.',
  [sp(0.15, 0.41, 0.09, 'Timber sluice', 'The wooden frame with its tall posts is used to control the water level, and it is painted in dark, damp brown.'),
   sp(0.6, 0.46, 0.06, 'Distant cattle', 'Tiny cows graze in the middle distance, which makes the foreground cow look large by comparison.')])

A('MET437072', 'Tavern Scene',
  'A man in a wide black hat and red-trimmed stockings sits at a table smoking a clay pipe while a woman in a white headcloth leans over his shoulder and lifts a pewter jug. A cloth with red and green stripes hangs from the table, and playing cards lie on the floor. Blue and white plates stand on a shelf behind them.\nGabriël Metsu, who worked in Leiden and Amsterdam, painted many small scenes of daily life like this one.',
  [sp(0.67, 0.13, 0.1, 'Plates on the shelf', 'Blue-and-white plates are propped on the high shelf, a standard sign of a well-kept Dutch interior.'),
   sp(0.28, 0.24, 0.05, 'Hanging violin', 'A violin hangs on the wall at the left, a quiet hint of music and entertainment in the tavern.')])

A('MET437074', 'A Cavalry Engagement',
  'A knot of horsemen in dark coats, plumes and red sleeves wheel and charge on a dusty road, swords raised, while smoke from firearms drifts through the trees. A thatched barn closes the view at the left, and a second skirmish can be seen far off at the right.\nAdam Frans van der Meulen was a Flemish painter who worked for the French court, and he was well known for his clear, brightly lit battle scenes.',
  [sp(0.5, 0.86, 0.05, 'Dropped hat', 'A black hat lies in the road in the foreground and suggests that someone has just been knocked out of the saddle.'),
   sp(0.88, 0.76, 0.06, 'Second skirmish', 'A smaller fight takes place in the distance at the right, a reminder that the battle covers a much wider area.')])

A('MET437149', 'Four Figures',
  'Four figures in costume gather on a dark shore: one in a thick yellow robe with a high head-dress stands at the left, two women in green and white bend over a small basket or pool in the middle, and another figure in red stands at the right. The paint is applied in heavy, almost sculpted lumps against a deep green-black background.\nAdolphe Monticelli worked in Marseille and was known for these glowing, jewel-like scenes of elegant figures, which were later admired by Vincent van Gogh.',
  [sp(0.3, 0.35, 0.14, 'Yellow robe', 'The yellow cloak is built from thick ridges of paint that stand out from the surface and catch the light.'),
   sp(0.62, 0.55, 0.11, 'Green skirts', 'The women\'s skirts in the middle are painted in streaks of green, white and gold laid on side by side.')])

A('MET437184', 'The Spring (La Source)',
  'A young woman in a loose white silk dress leans on a stone urn that tips out a stream of water, with her hair dressed with pearls and flowers. Tall green reeds rise behind her and the water ripples around her. Her pink cheeks and pale shoulders stand out against a soft grey-brown background.\nJean-Marc Nattier painted this in 1738. He often showed fashionable sitters dressed as goddesses and nymphs, in the manner of mythological portraits.',
  [sp(0.17, 0.76, 0.1, 'The tipped urn', 'The carved stone urn pours water that runs down the front of the picture and gives the picture its title.'),
   sp(0.09, 0.2, 0.08, 'Tall reeds', 'The broad blades of the reeds at the left edge give the setting its marshy, spring-like character.')])

A('MET437256', 'Concert Champêtre',
  'A company of elegantly dressed men and women sit in a shady clearing, with a man in an orange costume resting on his cane and a woman in a silvery gown in the centre. Some hold musical instruments and a couple converse at the left. At the upper right a group of stone cupids rests on a pedestal, and the sky glows warmly behind distant hills.\nJean-Baptiste Joseph Pater was a pupil of Watteau and kept up the "fête galante" style, painting graceful outdoor parties.',
  [sp(0.78, 0.33, 0.06, 'Stone cupids', 'The carved cupids on the pedestal look down on the party and signal that the afternoon is about love.'),
   sp(0.25, 0.46, 0.06, 'Distant town', 'A small town on a hill glows in a pink haze beyond the trees, a gentle touch of landscape.')])

A('MET437306', 'Bather in the Woods',
  'A nude woman bends to dry her foot with a white cloth at the edge of a pool, in the middle of a sunny clearing between thick trees. The whole picture is made up of short dabs of green, yellow, orange and blue, which blend in the eye to a sparkling light.\nCamille Pissarro painted this in 1895. In the 1880s and 1890s he tried a method of dotted brushwork, though he later returned to a looser touch.',
  [sp(0.58, 0.75, 0.05, 'White cloth', 'The towel she holds is a small patch of white that stands out against the dense green and gold.'),
   sp(0.31, 0.89, 0.09, 'Pool of water', 'The water at the bottom is painted in strokes of green and blue that echo the leaves above it.')])

A('MET437384', 'Salome',
  'A young woman with long, loose black hair sits on a carved chest, holding a large brass platter in her lap with a dagger or blade resting on it. She wears a gold gauze dress that falls off one shoulder, and a leopard skin and a patterned rug lie at her feet. A glowing yellow curtain fills the background.\nHenri Regnault painted this in 1870. He was killed in the Franco-Prussian War the next year, and this is among the most admired of his few finished paintings.',
  [sp(0.62, 0.48, 0.1, 'Brass platter', 'The wide, shining dish on her knees has a hammered gold surface and holds the blade, which hints at the story.'),
   sp(0.14, 0.72, 0.08, 'Inlaid chest', 'The box she sits on is decorated with fine geometric inlay in the manner of Moorish furniture.')])

A('MET437472', 'Arches in Ruins',
  'A pair of broken stone arches covered with plants rises over a quiet river valley, with two small figures resting at the base, one kneeling at a stone and one sitting. Poplar trees and blue mountains stand in the distance beneath a pale sky.\nHubert Robert, a French painter of ruins, made this long, narrow picture around the 1780s. It probably hung as part of a room decoration, in a set with other views of ruined buildings.',
  [sp(0.5, 0.8, 0.08, 'Figures at the arch', 'The tiny people at the base of the arch give the scale of the ruin, which would otherwise look no bigger than a house.'),
   sp(0.79, 0.19, 0.08, 'Plants on the stone', 'Grass and small shrubs grow on top of the arches, a sign that the building has been abandoned for a long time.')])

A('MET437474', 'Bridge over a Cascade',
  'A stone bridge with two arches spans a stream that tumbles over a small waterfall, with tiny people crossing at the top. In the foreground a rider and a man in a red jacket gather reeds beside a white horse and a resting ox. Tall pale trees and a great overhanging rock frame the scene.\nHubert Robert painted this view, probably in the later 1700s. Landscapes with old bridges and rustic figures were a mainstay of his work.',
  [sp(0.77, 0.28, 0.06, 'Walkers on the bridge', 'Tiny figures cross the top of the bridge, a reminder of how large the structure is.'),
   sp(0.41, 0.72, 0.07, 'White horse', 'The white horse is painted with bright, clean strokes, and it is the lightest thing in the shadowy lower part.')])

A('MET437475', 'A Colonnade in Ruins',
  'A long curved colonnade ends in a temple front with a broken roof, standing on a hill under a cloudy sky with blue mountains behind. In the foreground at the right, a group of people sit on the grass, one holding a sketchbook or large sheet, while a woman and a dog are nearby.\nHubert Robert was a French painter who made many views of ancient and imagined Roman ruins, and often included artists drawing from them.',
  [sp(0.31, 0.52, 0.12, 'Curved colonnade', 'The long row of columns bends gently in the distance and gives the picture a sense of depth along its narrow format.'),
   sp(0.8, 0.33, 0.07, 'Artist and companions', 'A small group sits on the hilltop, apparently sketching, which makes the ruins a subject for study as well as a backdrop.')])

A('MET437633', 'Cephalus and Procris',
  'A young woman in a blue bodice and a red skirt lies back on the forest floor, her eyes closed and a red wound on her breast, as a young man in a dark coat bends over her with one hand raised. An arrow with a red tip lies at the right, and the trees are dark with a faint glow of evening light in the distance.\nGodfried Schalcken, a Dutch painter known for candlelit scenes, painted this subject from Ovid, in which Cephalus mistakenly harms his wife in a wood.',
  [sp(0.79, 0.84, 0.05, 'Dropped arrow', 'The arrow lying on the ground is a quiet pointer to what has just happened.'),
   sp(0.91, 0.17, 0.08, 'Evening light', 'A pale glow in the upper right corner shows that dusk is falling beyond the dark trees.')])

A('MET437697', 'Soldiers Bivouacking',
  'Soldiers in broad hats and plumes gather on a sandy road under a large bare tree, some resting, some arguing over loot and some seated on their horses. A thatched inn stands at the left, and at the right a gallows stands against the open sky. Villagers and pack animals move along the road beyond.\nPieter Snayers was a Flemish painter of battles and camp scenes, and he painted such pictures in the 1600s to show the hardships soldiers brought to the countryside.',
  [sp(0.85, 0.55, 0.07, 'The gallows', 'A gibbet on the right horizon is a grim reminder of army discipline.'),
   sp(0.08, 0.55, 0.07, 'Thatched inn', 'The roadside inn with its steep thatched roof is nearly hidden by the trees on the left.')])

A('MET437886', 'Harbor Scene with a Grotto and Fishermen',
  'In grey, hazy twilight, fishermen cast their lines from the rocks at the left while a small boat moves across the water. A great rock with a natural arch rises at the right, with a distant tower and a moored ship in the mist. The sky is covered by heavy cloud with a pink glow at the horizon.\nJoseph Vernet was the leading French painter of seascapes in the mid-1700s, and he often painted calm harbour views at different times of day.',
  [sp(0.78, 0.45, 0.09, 'Natural arch', 'The hollow in the rock lets a pale light through, a striking feature that frames the glowing horizon.'),
   sp(0.25, 0.8, 0.08, 'Fishermen on the rocks', 'The tiny dark figures with their rods are almost lost in the shadows at the left edge.')])

A('MET437896', 'The Missionary\'s Adventures',
  'In a grand room with dark panelling, thick curtains and a patterned carpet, a group of cardinals and monks relax around a table with silver dishes. One cardinal sleeps on a sofa, another lifts a glass, and a monk in black seems to tell a story to the listeners. A painting in a carved frame hangs on the wall.\nJean-Georges Vibert painted this about 1883. He was famous for such comic scenes of clergy at leisure, painted in precise detail.',
  [sp(0.29, 0.35, 0.1, 'Painting on the wall', 'A large dark picture in a gilded frame hangs on the left wall, and its subject can only just be seen.'),
   sp(0.13, 0.76, 0.05, 'Red skull cap', 'A red cap lies on a footstool at the left, matching the red of the cardinals\' robes.')])

A('MET437946', 'Allegory of the Arts',
  'A shaped painted frame in grey, drawn with a shadow, opens onto a view of clouds where winged and draped figures float, with cherubs and tools and instruments of the arts gathered among them. The canvas around the oval is left a plain grey-brown.\nJacob de Wit painted this in 1742, probably as a design for a ceiling decoration. He worked in Amsterdam, where he painted ceilings and overdoors for wealthy houses.',
  [sp(0.1, 0.26, 0.07, 'Painted frame', 'The scrolled border is drawn only with brown lines and shadow, but it looks like a carved moulding.'),
   sp(0.52, 0.2, 0.1, 'Flying figure', 'A figure with a billowing cloak floats at the top of the oval and leads the eye upward.')])

A('MET437947', 'Flora and Zephyr',
  'In an oval frame painted in shades of brown, the goddess Flora, in an orange robe, floats on a cloud holding a basket of flowers, while cherubs carry a garland nearby. A second figure rests on clouds at the left, and the grey canvas around the oval is left bare.\nJacob de Wit painted this in 1743 as a design for a decorative ceiling or overdoor. The soft colours and floating figures are typical of the Rococo taste in the Netherlands.',
  [sp(0.47, 0.37, 0.08, 'Cherubs with a garland', 'The little cherubs carry a flower garland between the figures and tie the two sides of the composition together.'),
   sp(0.1, 0.5, 0.06, 'Feigned moulding', 'The frame\'s stepped moulding is painted in light and dark brown to make it look carved.')])

A('MET438559', 'The Sack of Jerusalem by the Romans',
  'A rearing horse and an armoured rider with a raised axe charge through a crowd of fleeing and fallen figures, in front of tall temple columns and thick smoke. A pale figure is dragged from the left, and a heap of bodies lies on the steps at the lower right.\nFrançois Joseph Heim painted this in 1824. It shows the kind of crowded, dramatic history painting that was taught and rewarded in the French academy.',
  [sp(0.68, 0.2, 0.07, 'Raised axe', 'The axe held high is the sharpest dark shape against the smoke and marks the top of the violent movement of the composition.'),
   sp(0.93, 0.23, 0.07, 'Temple columns', 'A row of columns recedes at the right, suggesting the great temple at the centre of the story.')])

A('MET441351', 'Men Seated in a Moorish Interior',
  'Four men in pale robes and turbans sit on a patterned rug at the foot of a whitewashed wall, with another leaning in an arched doorway. A row of long horns and ornamented sabres hangs on the wall above them, and large carpets with red and gold patterns are draped from the carved ceiling.\nGeorges Clairin painted this in 1872, after travelling in Spain and North Africa. The strong light and the dense pattern of carpets and tiles are typical of the Orientalist style.',
  [sp(0.35, 0.35, 0.1, 'Horns and sabres', 'Long trumpet-like horns and cords with tassels hang together on the wall, a decorative display of arms.'),
   sp(0.68, 0.27, 0.1, 'Hanging carpets', 'The large rugs with geometric borders hang from the ceiling like banners and make a dense red and gold pattern.')])

A('MET441352', 'The Sultan\'s Tiger',
  'A tiger lies stretched out on a tiled terrace at the foot of a wall with a red carpet hung over it, a rope round its neck. Beyond the wall, a tall pair of domed lamp posts rise over a group of guards with spears and a figure lying on the ground against a far white mountain range.\nBenjamin-Constant, a French painter of Orientalist subjects, painted this later in the nineteenth century. The picture is made up of very large, plain shapes of colour.',
  [sp(0.28, 0.77, 0.1, 'The tiger', 'The big cat lies flat on the pavement, tethered by a cord, and its stripes are painted quickly in dark brown on orange.'),
   sp(0.2, 0.14, 0.08, 'Domed lamp standards', 'The two ornate metal posts with onion-shaped tops frame the scene and carry the eye up to the sky.')])

A('MET441358', 'Halt of Caravans at the Wells of Saba',
  'A large caravan of men, camels and sheep gathers at a well on a golden desert slope, where men in turbans, bare-chested men and women tend animals and unpack bundles. A long line of camels stretches along the ridge in the distance under a deep blue sky.\nCharles de Coubertin painted this in 1850. He showed the crowded halt in precise detail, with many types of clothing and equipment, as a record of life in the Middle East.',
  [sp(0.75, 0.86, 0.06, 'Stone well', 'The round stone curb of the well lies at the lower right and is the reason for the gathering.'),
   sp(0.63, 0.44, 0.1, 'Camel line on the ridge', 'A procession of tiny camels climbs the hill in the distance and shows the length of the caravan.')])

A('MET782307', 'Dying Stag',
  'A red deer stag lies on the ground with its head thrown back and its mouth open, antlers pale against the bare cream canvas. Only the head and body are fully painted; the legs and the grass at the bottom are left as pencil lines and thin washes of yellow-green.\nSir Edwin Henry Landseer painted this about 1830 as an oil study of a stag, and it was probably a preparation for a larger picture. The unfinished parts show how he began his animals.',
  [sp(0.36, 0.9, 0.08, 'Pencil-only legs', 'The hooves and lower legs are only sketched in pencil, and show the first stage of the drawing.'),
   sp(0.55, 0.18, 0.1, 'Pale antlers', 'The branching antlers are done with a few thin strokes of white and grey and look almost transparent.')])

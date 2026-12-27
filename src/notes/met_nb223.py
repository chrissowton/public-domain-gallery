# Met batch 223: paintings from the Metropolitan Museum of Art (thin sourcing: two hotspots only where there is a real fact to add).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET436051', 'Madonna and Child Enthroned',
  'The Virgin sits on a high marble throne against a ground of beaten gold, the Child on her knee raising two fingers in blessing. Her robe is covered in a dense pattern of gold and dark green, and a pear lies on the step at her feet beside a signature and the date 1472.\nCarlo Crivelli worked in the Marche on the Adriatic coast and became known for this almost jeweller\'s finish: gold leaf, raised and tooled surfaces and painted fruit so sharp it seems to be lying on the frame of the picture.',
  [sp(0.82, 0.9, 0.06, 'Pear on the step', 'Painted fruit is a Crivelli trademark. It sits right at the lower edge as though it might roll out of the picture, and fruit was often read as a sign of paradise regained.'),
   sp(0.45, 0.68, 0.11, 'Patterned robe', 'The cloth is built from foliage and fruit motifs that echo woven brocade, a luxury textile the painter could render stroke by stroke in gold and dark green.')])

A('MET436053', 'Pietà',
  'The dead Christ is propped upright and held by his mother, Saint John and Mary Magdalen, their heads crowded together against a gold ground tooled with fine patterns. The grey-green flesh and the tears on the mourners\' faces are painted with a hard, brittle clarity.\nCarlo Crivelli made it in 1476 for a church altarpiece, and the arched top follows the shape of the original frame. The dark ledge in front pushes the group forward, so that Christ\'s limp hand hangs over the edge toward the viewer.',
  [sp(0.6, 0.86, 0.07, 'Hand over the ledge', 'Crivelli lets the heavy hand drop over the stone ledge, breaking the line between the painted world and ours. It is the point where the grief becomes physical.'),
   sp(0.5, 0.1, 0.1, 'Tooled gold', 'The leafy pattern in the gold above the figures was pressed into the surface with small punches, so the background glitters differently as the light moves.')])

A('MET437892', 'Madonna and Child',
  'The Virgin looks down at the Child, who stands on a stone ledge with a thin veil around his waist and one hand raised. Behind them a pale valley dissolves into blue hills, and a rose and a pair of cherries lie on the parapet.\nAndrea del Verrocchio ran the busiest workshop in Florence in the 1460s and 70s, and Leonardo da Vinci trained there. Works like this one, with a smooth landscape and carefully observed folds of cloth, show the setting in which that younger painter learned his craft.',
  [sp(0.53, 0.91, 0.06, 'Cherries and rose', 'Cherries and roses appear on parapets in many Madonna pictures, where they are often read as signs of the sweetness of paradise and of Christ\'s Passion.'),
   sp(0.88, 0.38, 0.1, 'The valley', 'The hazy blue distance is painted to look far away, a way of handling landscape that Florentine painters were just then perfecting.')])

A('MET436967', 'The Holy Family with Saint Mary Magdalen',
  'Mary holds the standing Child in front of her, with Joseph close behind on the left and a woman in orange identified as Mary Magdalen at the right. Dark foliage hung with oranges and apples fills the space behind their heads.\nAndrea Mantegna painted it around 1495 to 1500 in distemper on canvas, a thin, quick-drying paint that gives a matte, almost chalky surface. Few pictures in this medium have survived in good condition, which is part of what makes this one unusual.',
  [sp(0.32, 0.09, 0.06, 'Fruit in the leaves', 'The garland of oranges and apples behind the figures turns the background into a kind of canopy. Oranges were an expensive imported fruit in Italy, painted here with great care.'),
   sp(0.4, 0.9, 0.09, 'Cloth under the Child', 'The Child stands on a bundle of white cloth. Painters often used such linen as a quiet reminder of the shroud that would later wrap his body.')])

A('MET436895', 'Madonna and Child Enthroned with Two Angels',
  'The Virgin sits on a carved marble throne with the Child on her knee reading from an open book, while two angels in green stand on either side. One of them holds a long paper scroll.\nFra Filippo Lippi was a Carmelite friar in Florence, and around 1440 he was painting in a manner that mixed gold and bright colour with a new interest in lifelike space. The panel has been transferred from its original support, and the arched top shows the shape it once had in an altarpiece.',
  [sp(0.2, 0.38, 0.07, 'Scroll', 'The angel at the left holds a scroll with a hand-lettered text, a device that lets a painting carry words as well as images.'),
   sp(0.5, 0.48, 0.07, 'The book', 'The Child holds an open book in his lap, a rare sign in these pictures that he is already learned, and a reminder that the Virgin was often shown as a reader.')])

A('MET437371', 'The Agony in the Garden',
  'Christ kneels with his hands joined on a grassy slope, while three disciples sleep near him despite his request to stay awake. A small angel in the sky at the upper right holds out a chalice, the cup he prays to be spared from.\nThis is one of the small predella panels that Raphael painted around 1504 for an altarpiece, the lower strip that sits beneath the main scene. The tiny scale gives the figures an intimate, quiet air and a delicately painted landscape.',
  [sp(0.74, 0.06, 0.08, 'Angel with the chalice', 'The angel carries the cup mentioned in the Gospel account of the prayer in the garden. It is painted small and high, so the focus stays on the praying figure.'),
   sp(0.35, 0.78, 0.09, 'The sleeping disciples', 'Peter, James and John fall asleep in different postures, one slumped forward, one propped on his arm. Raphael uses the varied poses to show how the watch has failed.')])

A('MET437824', 'Madonna and Child',
  'The Virgin holds the Child against her red dress and blue cloak while she looks down at him, with trees and a calm water view behind. A thin veil falls over her shoulder and around the Child.\nTitian painted this around 1508, when he was in his early twenties and strongly influenced by Giorgione. The soft light, the warm skin and the relaxed pastoral setting are signs of that Venetian style. The wooden support still shows cracks and a join in the panel, and the green background has darkened with time.',
  [sp(0.58, 0.2, 0.1, 'Distant water', 'A pale blue gap in the trees opens onto a broad stretch of water, a Venetian touch that lets the figures sit in a real landscape.'),
   sp(0.17, 0.83, 0.09, 'The veil', 'The thin, almost see-through cloth over the Child is painted so lightly that his skin can be seen through it, a showpiece of fine handling.')])

A('MET437820', 'The Finding of Moses',
  'In a leafy riverside setting, two richly dressed women bend over a basket and the baby within, while more attendants appear on the far bank and a few tiny figures play in the water at the right. The story comes from the Book of Exodus, where Pharaoh\'s daughter finds the infant Moses among the reeds.\nJacopo Tintoretto painted it in the 1560s, when he was working in Venice at great speed. The loose handling and the dark, glowing greens are typical of his quick, free technique.',
  [sp(0.44, 0.73, 0.08, 'The basket', 'The basket with its white cloth lies at the water\'s edge in the foreground, the one still object in the picture, and the reason the women are there at all.'),
   sp(0.93, 0.45, 0.07, 'Distant swimmers', 'The tiny swimmers and walkers on the right bank are flicked in with a few strokes, a good place to see how fast Tintoretto could work.')])

A('MET437523', 'Atalanta and Meleager',
  'A hunter and a woman bend over the head of an enormous boar, while a satyr-like figure blows a horn behind them. The myth tells of the Calydonian boar hunt, when Meleager gave the trophy to the huntress Atalanta because she had wounded the beast first.\nPeter Paul Rubens painted this around 1616. The two figures are almost touching and share a look, and the boar\'s tusked snout in the foreground is handled with a rough, bristly attack that contrasts with the smooth skin of the people.',
  [sp(0.3, 0.25, 0.08, 'The hunting horn', 'The horn calls attention to the triumph of the hunt. It is blown by a figure half in shadow, who adds noise and energy to a quiet exchange of glances.'),
   sp(0.15, 0.78, 0.13, 'The boar\'s head', 'The tusks and coarse hair are painted in thick, quick strokes. The head marks the prize at the centre of the myth and fills the lower left of the picture.')])

A('MET436798', 'The Holy Family with Shepherds',
  'A candle lit by a bearded man throws warm light on Mary and the newborn Child, while shepherds crowd in from the left and above to look. Almost everything outside the little pool of candlelight is hidden in darkness.\nJacob Jordaens was about twenty-three when he painted this in 1616. He was working in Antwerp near Rubens and had seen the dramatic lighting of Caravaggio\'s followers, and he took the idea of night scenes lit by one flame and made it his own.',
  [sp(0.68, 0.46, 0.06, 'The candle', 'The single flame is the light source for the whole picture. Light falls first on the Child and on the faces nearest to it.'),
   sp(0.22, 0.12, 0.08, 'Shepherd\'s straw hat', 'The broad straw hat on the shepherd at the left marks him as a country man. His profile is hidden in shadow, an effect that makes the people who are nearest to the viewer seem darker.')])

A('MET436623', 'Portrait of a Man',
  'A long-haired man in black stands with one hand on his hip and the other holding a wide hat at his side. White cuffs and a plain white collar are the only bright notes against his dark clothing and the brown wall behind him.\nFrans Hals painted this in the early 1650s, near the end of his long career in Haarlem. The sitter is not identified. Hals uses loose, visible strokes, especially in the white linen and the sash, to give the whole figure a lively, off-the-cuff air.',
  [sp(0.12, 0.47, 0.09, 'Slashed sleeve', 'The white of the shirt shows through openings in the black sleeve, painted with broad, quick strokes that show how Hals could suggest cloth with very little.'),
   sp(0.68, 0.71, 0.11, 'Hat', 'The dark hat held at his side almost disappears into the black clothes. Hals gives each black a slightly different tone to keep the shapes separate.')])

A('MET437389', 'Bellona',
  'A young figure in a gold-crested helmet and silver armour stands with one hand on a large shield and looks directly out at the viewer. The shield carries the snake-haired head of Medusa, and a dark vaulted space fills the background.\nRembrandt painted it in 1633 as a picture of Bellona, the Roman goddess of war, and it is one of his earliest big pictures in this vein. He may have used a model dressed in studio armour, but he lavished attention on the metal and embroidery.',
  [sp(0.82, 0.52, 0.12, 'Medusa shield', 'Medusa\'s gaze turned people to stone in the Greek myth, so her head on a shield works as a protective emblem. Rembrandt makes it look cast in metal.'),
   sp(0.52, 0.2, 0.07, 'Plumed helmet', 'The crest is painted with thick, gold-coloured paint that stands up from the surface, an example of Rembrandt building up highlights.')])

A('MET437393', 'The Toilet of Bathsheba',
  'A woman sits on the edge of a stone seat while one servant dresses her hair and another, kneeling at her feet, tends them. A dark garden and a distant tower are lit by a low gold glow, and a peacock is half hidden at the right.\nRembrandt painted it in 1643. The biblical story, from the second book of Samuel, tells how King David watched Bathsheba bathe from his palace roof. Here the king is not shown, and the focus is on the quiet, private moment before the story turns.',
  [sp(0.2, 0.32, 0.08, 'The distant palace', 'The faint towers at the left suggest the royal palace from which, in the biblical account, David first saw Bathsheba.'),
   sp(0.86, 0.79, 0.08, 'Peacock', 'The peacock stands in the shadows at the lower right. It was a familiar symbol of pride and luxury, a hint of the vanity that surrounds the scene.')])

A('MET436657', 'Benedikt von Hertenstein',
  'A young man in a red cap, black coat and wide pink sleeves looks straight out of the frame. Behind him a carved frieze of fighting soldiers runs along the top of a stone corner, and an inscription is cut into the wall at the left.\nHans Holbein the Younger painted it in 1517, when he was working in Lucerne. The inscription records that the sitter was twenty-two and gives the date, followed by the painter\'s initials. Hertenstein died in 1522.',
  [sp(0.14, 0.22, 0.07, 'The inscription', 'The text is painted to look carved into the stone, and it records the sitter\'s age and the date, together with the painter\'s initials.'),
   sp(0.55, 0.07, 0.1, 'Painted relief', 'The band of soldiers at the top is painted to imitate a classical stone frieze, an early sign of Holbein\'s interest in Italian and antique motifs.')])

A('MET437054', 'Virgin and Child with Saints Catherine of Alexandria and Barbara',
  'Mary sits under a canopy in a walled garden, the Child on her lap, with two women kneeling and sitting at her sides and angels making music behind. A donor in black kneels at the far left and a castle stands in the distance.\nHans Memling painted it in the early 1480s. The two saints are identified by their attributes: Catherine by a broken wheel and a sword, Barbara by the tower that rises at the right. The picture was made for a patron who is included in the corner.',
  [sp(0.9, 0.34, 0.08, 'The tower', 'Barbara\'s father is said to have locked her in a tower, so a tower became her badge. Memling puts one at the right so that viewers know who she is.'),
   sp(0.74, 0.38, 0.08, 'Angel with a harp', 'The angels on either side play instruments, adding music to the scene while also bringing heaven into the garden.')])

A('MET436283', 'Virgin and Child in a Niche',
  'Mary stands inside a tall Gothic canopy of pierced stone, holding the Child against her cheek. Her red robe stands out sharply from the pale tracery that rises above and beside her, and Latin lettering runs along the base and on a banner across the top.\nThe narrow panel was probably made to fill a similar shape, as if the whole picture were a small carved shrine. The painter has imitated stone and sculpture so closely that the architecture almost looks real.',
  [sp(0.08, 0.2, 0.06, 'Painted statuettes', 'The tiny figures in the side niches are painted to look like carved statues, as though the whole structure were made of stone.'),
   sp(0.5, 0.1, 0.12, 'Gothic canopy', 'The delicate crockets and pinnacles above are the kind of thing a church sculptor would carve. Here they are painted in light and shade on a flat panel.')])

A('MET435725', 'Christ\'s Descent into Hell',
  'A wide, barren landscape under a dark sky is lit by fires, with tiny figures running, falling and crowding around ruins and caves. The subject is the moment when Christ is believed to have descended to free the souls of the righteous.\nThe picture follows the manner of Hieronymus Bosch, whose strange visions of hell inspired many followers in the Netherlands in the 1500s. The dense detail needs close looking, because the story is told by small figures spread across the entire plain.',
  [sp(0.63, 0.14, 0.06, 'Fires on the horizon', 'The glowing blaze at the top of the picture marks the burning city of the damned. It is the main source of colour in an otherwise brown and grey scene.'),
   sp(0.79, 0.84, 0.08, 'Demons and souls', 'The small figures in the lower right are the heart of the story. Many are drawn out of the shadows with quick brush strokes.')])

A('MET437874', 'Portrait of a Man, Possibly a Self-Portrait',
  'A man with dark curling hair and a moustache turns his head toward the viewer, his dark jacket almost melting into a grey-brown background. A stiff white collar is the only bright area.\nThe painting is attributed to Velázquez and dated about 1635. It has been suggested that he painted himself, though that is not certain. The paint is thin and quick, with the face resolved in a few directly placed touches.',
  [sp(0.63, 0.5, 0.1, 'The golilla collar', 'The stiff linen collar is a golilla, a plain, starched style that became fashionable in Spain after the 1620s as a simpler replacement for the elaborate ruff.'),
   sp(0.3, 0.85, 0.12, 'Dark jacket', 'The dark clothing is handled with very little paint, broad and thin, so that the cloth seems to dissolve into the background.')])

A('MET436042', 'Venus and Cupid',
  'A slender nude Venus stands against a black ground in a huge red hat trimmed with white feathers, her long hair loose and a transparent veil wrapped around one hand. Cupid, with his bow, stands on a block at the lower left and looks up toward her.\nLucas Cranach the Elder painted many such small mythological pictures for German courts in the 1520s. The round panel has a decorative painted rim, and the dark background makes the pale figure stand out sharply.',
  [sp(0.38, 0.1, 0.05, 'Feathered hat', 'The enormous hat is a fashionable accessory of the day, and Cranach often dressed his goddesses in contemporary jewels and hats, mixing myth and the court.'),
   sp(0.67, 0.62, 0.09, 'Sheer veil', 'The almost invisible gauze that falls from her hand is painted with fine white lines against the black ground, a delicate effect that Cranach used often.')])

A('MET436598', 'Santa Maria della Salute',
  'Across a calm stretch of water the great domed church of the Salute rises beside a long wall, with gondolas and small boats drifting in front. A furled sail leans in from the left under a sky of broken cloud.\nFrancesco Guardi painted Venice in the 1760s in a loose style, flicking in people and boats with a quick touch. The church was built after a plague in the 1600s as a thank-offering, and it still marks the entrance to the Grand Canal.',
  [sp(0.55, 0.4, 0.12, 'The Salute', 'The church was designed by Baldassare Longhena and begun after the plague of 1630, and its white domes are one of the best-known features of Venice.'),
   sp(0.5, 0.82, 0.1, 'Boats and boatmen', 'The tiny gondoliers are made from a few dabs of colour, the flickering touch that became Guardi\'s signature.')])

A('MET438025', 'The Holy Family with Saint John the Baptist',
  'Mary sits in an open landscape with the Child on her lap, with the young John the Baptist beside her and a crowd of small winged children playing around them and in the tree above. A lamb rests at the lower right and baskets of fruit lie nearby.\nNicolas Poussin painted this around 1627, soon after settling in Rome. The calm, balanced arrangement and the dense, classical grouping are characteristic of the clear, ordered style he developed.',
  [sp(0.46, 0.12, 0.1, 'Children in the tree', 'The cherubs pull down fruit from the branches. The fruit tree behind the family gives the scene a harvest-like feeling of abundance.'),
   sp(0.9, 0.86, 0.06, 'The lamb', 'A lamb traditionally stands for Christ\'s sacrifice, and John the Baptist is usually shown with one, since he called Jesus the Lamb of God.')])

A('MET435740', 'Allegory of Autumn',
  'Three plump winged children tumble through clouds with grapes, apples and pears, and a tambourine lies beside them. The picture is set in a curving gilded frame fixed to a pale wall, in the way it was once installed above a door.\nFrançois Boucher painted it in 1753 as part of a decorative scheme that included the carved panelling around it. The whole room was designed so that painting, carved wood and gilding worked together.',
  [sp(0.28, 0.7, 0.08, 'Tambourine', 'The tambourine beside the grapes hints at the merrymaking of the wine harvest, which is how Autumn was often represented.'),
   sp(0.49, 0.86, 0.09, 'Carved frame', 'The gilded cartouche at the bottom is built from scrolls and shell shapes, the curving rocaille ornament that gave the Rococo its name.')])

A('MET435746', 'Washerwomen',
  'Beside a stream with a small weir, women wash clothes at the water\'s edge while another group rests, and at the left a donkey stands piled with bundles. Large trees and a stony bank rise in the middle, under a sky of soft clouds.\nFrançois Boucher painted this in 1768, near the end of his life, and he turned everyday chores into a pleasant country idyll. The people are neat and relaxed, and the scene looks more like a stage set than real work.',
  [sp(0.62, 0.83, 0.1, 'At the water', 'The women are shown kneeling at the stream in a relaxed mood, in the idealised countryside beloved of eighteenth-century French taste.'),
   sp(0.55, 0.6, 0.1, 'Old weir', 'The stone bank and little cascade add a spot of bright, broken water at the centre of the dark greens.')])

A('MET437181', 'Madame Marsollier and Her Daughter',
  'A woman in blue and white silk sits at a dressing table with her young daughter beside her, under a heavy swag of dark drapery. The daughter holds a small gilded box and touches her hair, and a lace-covered tabletop and mirror fill the left side.\nJean Marc Nattier painted this in 1749. He was a leading portraitist at the French court, known for flattering likenesses in which sitters appear graceful and fresh, and for the lustrous way he painted silk.',
  [sp(0.55, 0.72, 0.06, 'Gilt casket', 'The small box is the kind used to hold jewels or trinkets, one of several accessories that mark the setting as a lady\'s dressing room.'),
   sp(0.1, 0.72, 0.1, 'Lace tablecloth', 'The lace cloth is painted with fine, delicate touches to show the pattern of the textile.')])

A('MET437470', 'The Mouth of a Cave',
  'Three tiny figures stand on a rocky ledge at the mouth of a high sea cave, looking out toward the sea, while a thin waterfall falls at the bottom. The towering orange rock frames a bright strip of sky and water.\nHubert Robert painted this in 1784. He was known for ruins, caves and picturesque scenes, and he loved the contrast between the huge forms of nature and the small people who walk in them.',
  [sp(0.34, 0.77, 0.07, 'Three visitors', 'The three small figures show how big the cave is, since their tiny size makes the rock look enormous.'),
   sp(0.45, 0.4, 0.1, 'The bright opening', 'The light sky seen through the rock gives a dramatic contrast with the dark cave and makes the arch look even taller.')])

A('MET854370', 'General Letellier on His Deathbed',
  'A man lies on his back in a bed of white linen, his head turned and his eyes closed, in a dark room hung with curtains. At the right a sword and other equipment lie within reach, and a small folded paper rests on a bedside table.\nThéodore Géricault painted it about 1818 to 1820. The picture shows a quiet, unflinching interest in death, a subject he studied closely in these years. It joined the Metropolitan Museum\'s collection in 2023.',
  [sp(0.14, 0.88, 0.07, 'Paper on the table', 'A folded paper lies on the small table at the lower left. It is not explained, and it adds a human note to the bare room.'),
   sp(0.92, 0.55, 0.08, 'Sword and gear', 'The hilt and other equipment at the right edge are the only signs of the soldier\'s career.')])

A('MET438338', 'The Burial of Christ',
  'In the dark, a group lowers the body of Christ toward a tomb, and a woman kneels at the right in red with her hands clasped. The sky at the top is a narrow strip of evening blue, and most of the space is deep shadow.\nAnnibale Carracci painted it in 1595 on a small sheet of copper. A smooth metal surface lets an artist work in precise detail and gives dark colours a deep, glossy quality.',
  [sp(0.9, 0.25, 0.04, 'Evening sky', 'The narrow pale strip of sky at the top is the one area of light, and it sets off the dark trees and figures below.'),
   sp(0.78, 0.86, 0.09, 'Red drapery', 'The strong red of the kneeling figure\'s cloak is the main colour in the dark lower half, and draws attention to the mourner at the edge of the scene.')])

A('MET436262', 'Virgin and Child with Saint Catherine of Alexandria',
  'Mary holds the naked Child on her knees while a young woman with a palm in her hand leans in to look. A rose bush and apple tree hang behind them against a patch of blue sky.\nAnthony van Dyck painted it around 1630. He was Rubens\'s most gifted assistant and later painter to the English court, and this early devotional picture shows his soft, flowing way of handling flesh and cloth.',
  [sp(0.96, 0.24, 0.05, 'Martyr\'s palm', 'The palm frond identifies Catherine as a martyr. It is one of the few clues to which saint she is, together with the wheel on which she was said to have been condemned.'),
   sp(0.2, 0.18, 0.08, 'Roses and apples', 'The roses and apples in the background are painted loosely, and they are traditional symbols, roses for the Virgin and apples for the fall and redemption.')])

A('MET435829', 'Echo',
  'A young woman sits on a rocky ledge with a sheer white wrap over her legs and a dark cloth over her hair. She presses her hands to her head with a startled, pained look, framed by a wall of reddish-brown rock.\nAlexandre Cabanel painted Echo in 1874. In the Greek myth she was a nymph who faded away from love of Narcissus until only her voice was left, which is why the painter places her against a cliff.',
  [sp(0.8, 0.5, 0.12, 'The rock face', 'The craggy rock behind her recalls the myth, in which Echo wasted away until only her voice remained in cliffs and caves.'),
   sp(0.4, 0.75, 0.12, 'Gauze drapery', 'The translucent cloth over her legs is painted with smooth, thin layers, a polished finish for which Cabanel was admired at the Paris Salon.')])

A('MET436562', 'The Conversion of Saint Paul',
  'A rider lies on the ground thrown from his horse, while a burst of golden rays pours down from the sky. Men in bright red, blue and yellow stockings run around him, and a small white dog trots across the lower left.\nBenozzo Gozzoli painted it on a small panel, with a painted border around the edge. It tells the story of Saul, the persecutor, who was struck down on the road to Damascus and became the apostle Paul.',
  [sp(0.7, 0.1, 0.06, 'Rays of light', 'The beam of gold from the sky is the divine light of the story. The golden lines are drawn very fine and fall onto the fallen man.'),
   sp(0.23, 0.87, 0.07, 'Little dog', 'The small dog in the lower left has no part in the story and is simply a lively detail typical of Gozzoli\'s narrative style.')])

# Met batch 229: panel paintings and landscapes from the Metropolitan Museum of Art (two hotspots each; thin sourcing).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET435656', 'The Assumption of the Virgin',
  'The Virgin stands in prayer inside an oval of angels, crowned from above by Christ, while rows of musician angels in coloured robes surround her. Below, a ring of apostles gathers at the empty tomb, and a pale hill landscape with a walled town stretches between the two scenes.\nBergognone, a Lombard painter active in Milan and Pavia, made this panel around 1510. The strict vertical stacking of earth and heaven and the bright, clear colours are typical of his late work.',
  [sp(0.46, 0.8, 0.07, 'Hill town landscape', 'A small walled town on a green hill separates heaven from the apostles below, and it is painted in pale blues and greens in a very small area.'),
   sp(0.1, 0.29, 0.05, 'Angel with a lute', 'Several of the angels play instruments, and the lute at the left is one of the clearest, most carefully drawn.')])

A('MET438690', 'The Dormition of the Virgin',
  'The Virgin sits in a chair in a dim columned hall, her hands pressed together, while the apostles crowd close around her in red, green, orange and brown robes, some kneeling and some leaning in to speak. Books lie on the floor at the lower left, and the architecture recedes into shadow.\nCarlo Saraceni painted this about 1612. A follower of Caravaggio, he places the sacred event in an ordinary room and lets strong side light pick out the heavy folds of the clothing.',
  [sp(0.42, 0.36, 0.07, 'Blue mantle', 'The deep blue mantle is the coolest and brightest area in the picture and leads the eye straight to the Virgin.'),
   sp(0.07, 0.92, 0.05, 'Books on the floor', 'Closed books lie in the lower left corner, a quiet piece of still life painted with real attention.')])

A('MET438387', 'The Virgin Adored by Saints',
  'The Virgin sits on a bank of storm clouds with angels and cherubs around her, while below, a crowd of saints in monastic robes and bishops\' vestments gather on a dark shore, gazing and gesturing upward. A pale evening sky and a distant shoreline fill the horizon.\nScarsellino of Ferrara painted this around 1609. His small, crowded, softly lit scenes show the influence of Venetian painting on the Ferrarese school.',
  [sp(0.77, 0.4, 0.05, 'Crescent in the sky', 'A narrow crescent shape floats above the saints on the right and may be a symbol attached to one of the figures.'),
   sp(0.38, 0.86, 0.05, 'Small dog', 'A little brown dog sits among the saints at the lower left, a homely touch beside the grand figures.')])

A('MET437368', 'Holy Family with an Angel',
  'The Virgin holds the Child on her lap in front of a blue cloth of honour, with Joseph at the right and an angel at the left. Behind them, broken columns and ruined arches open onto a hazy blue landscape of rocks and distant buildings.\nRaffaellino del Garbo painted this around 1490 in Florence. The pale, rosy flesh, the clear outlines and the careful classical ruins are typical of the late fifteenth-century Florentine style.',
  [sp(0.5, 0.1, 0.09, 'Cherubs holding the cloth', 'Tiny blue cherubs at the top hold up the cloth behind the Virgin, and they are painted in the same blue as the curtain.'),
   sp(0.2, 0.32, 0.09, 'Classical ruins', 'The broken arch and column at the left suggest an ancient ruin and are a reminder that the older pagan world gave way to Christ\'s birth.')])

A('MET458970', 'Saint Ambrose',
  'A bishop with a high jewelled mitre looks down to the right, holding a book and a staff against a gold ground. His cope is embroidered with gold flowers and his white collar band is decorated with leaves. Knotted cords hang down from a staff in front of him.\nGiovanni di Paolo painted this in Siena around 1465 to 1470, probably as part of a larger altarpiece. The Sienese preference for gold backgrounds, patterned cloth and fine lines is clear throughout.',
  [sp(0.52, 0.14, 0.1, 'Jewelled mitre', 'The mitre is set with red and green stones and strings of pearls, all painted in tiny raised dabs of colour.'),
   sp(0.2, 0.8, 0.08, 'Knotted cords', 'Several cords with knots hang from the staff, and they are probably the scourge that is often shown with this saint.')])

A('MET458985', 'Saint Bernardino',
  'A thin, bald Franciscan friar in a grey-brown habit holds up a board with a radiant monogram, set on a deep blue background, with a gold halo that is decorated with a fine pattern of dots. The tablet has a lettered red border and a cross rising above three letters in a sunburst.\nThis small panel comes from the workshop of Sano di Pietro, a Sienese painter who made many pictures of Bernardino soon after the saint\'s death in 1444. The monogram of the name of Jesus was the saint\'s best-known emblem.',
  [sp(0.43, 0.73, 0.12, 'The radiant monogram', 'The letters IHS with a cross above are the saint\'s emblem, set on blue within a burst of gold rays.'),
   sp(0.52, 0.07, 0.07, 'Punched halo', 'The halo is decorated with rows of tiny punched dots in the gold, made with a pointed tool before the gilding was burnished.')])

A('MET458990', 'Saint Francis',
  'The saint stands against a gold ground in a dark brown habit, holding a red book and pointing to a wound in his hand. A border of fine punched ornament runs around the edges, and his halo is made of tiny raised dots.\nSano di Pietro painted this around 1447 in Siena. Marks of the Passion on his hands and side were the central sign of Francis\'s sanctity, and they appear in nearly every picture of him.',
  [sp(0.39, 0.65, 0.05, 'Wound in the hand', 'A small red wound shows on the open palm, a sign that is one of the stigmata of Saint Francis.'),
   sp(0.78, 0.72, 0.09, 'The red book', 'The book bound in red with a blue clasp is painted in sharp perspective and is the strongest colour on the panel.')])

A('MET458995', 'The Blessed Andrea Gallerani',
  'A man in a long black gown and a black cap stands barefoot on a narrow patch of ground, one hand gathering a fold of his cloak. A pointed arch in the gold background frames him, and a small red mark is painted on his chest.\nGiovanni di Paolo painted this around 1447 to 1465 for a Sienese church, alongside a companion panel of another local holy man. The lives of these local figures were honoured as part of the city\'s sacred history.',
  [sp(0.39, 0.27, 0.04, 'Red mark on the chest', 'A small red emblem is stitched or painted on the dark cloak and probably identifies the confraternity he belonged to.'),
   sp(0.5, 0.94, 0.07, 'Painted ground', 'The strip of pink and green ground at the bottom is sketched with quick dabs of colour.')])

A('MET458996', 'The Blessed Ambrogio Sansedoni',
  'A friar in a white habit and a black hooded cloak stands in a pointed arch, holding a small red book in one hand. His head is bent, and the plain gold background and fine arch show that this was originally one of a set of narrow panels.\nGiovanni di Paolo painted this around 1447 to 1465 in Siena. The saint was a Dominican from Siena, and his image was kept alive in the city after his death in the thirteenth century.',
  [sp(0.63, 0.52, 0.07, 'Small red book', 'The little book in the friar\'s hand is the one saturated red in the panel, and it picks up the red of his cap.'),
   sp(0.42, 0.82, 0.12, 'White scapular', 'The folds of the white scapular and robe are modelled with fine grey shading to give the cloth weight.')])

A('MET459026', 'An Apostle',
  'A man with short dark hair looks upward with his lips parted and one finger raised, a scroll covered in dense script held in the other hand. A halo of punched gold stands behind him, and the folds of his pale cloak are drawn with strong brown outlines.\nCarlo Crivelli painted this around 1471 to 1473, probably as part of the same altarpiece as other apostle panels. The sharp linear drawing and the hard, jewel-like finish are typical of his work.',
  [sp(0.35, 0.8, 0.12, 'Scroll with script', 'The scroll is covered in tiny lines of writing, painted with a fine brush as part of the saint\'s attributes.'),
   sp(0.55, 0.06, 0.08, 'Punched halo', 'Rings of tiny punch marks decorate the gold halo and catch the light as the viewer moves.')])

A('MET459044', 'Saints John the Evangelist and Mary Magdalen',
  'Two grieving saints stand shoulder to shoulder against a gold ground, one in a blue tunic with a mauve cloak, the other in a red hood, her hands pressed together. Two small angels fly at the top and a band of lettering runs along each border.\nThis panel was made around 1335 to 1345 by a follower of Giotto working in Naples. It probably comes from a Crucifixion, where such figures stood at the foot of the cross.',
  [sp(0.37, 0.11, 0.05, 'Flying angels', 'Two small angels at the top, one in blue and one in purple, are dashed in with fine lines on the gold.'),
   sp(0.93, 0.28, 0.04, 'Lettered border', 'A line of lettering runs down the right edge, part of the inscription that frames the picture.')])

A('MET459047', 'The Nativity',
  'The Virgin kneels in a pale robe beside a large wooden manger with the Child inside, while Joseph sits wrapped in a yellow cloak at the right. An ox and a donkey look out from the roof of the shelter, and bare, tilted rocks fill the rest of the panel.\nPuccio di Simone painted this around 1350 in Florence. It was probably one of a row of small scenes in the predella of an altarpiece, and the plain rocky stage is typical of the period.',
  [sp(0.5, 0.28, 0.06, 'Ox and donkey', 'The two animals appear behind the manger, and they are traditional witnesses of the birth, though not named in the Gospels.'),
   sp(0.78, 0.46, 0.04, 'Tiny flowers', 'Small red and white flowers are scattered over the rock, bright details on the bare ground.')])

A('MET459057', 'Saint Christopher and the Infant Christ',
  'A bearded giant wades through a blue-green river in a red cloak, leaning on a long staff with the Child perched on his shoulders and raising a hand in blessing. Rocky cliffs rise on either side, and tiny buildings and boats dot the far shores.\nThe panel is by a follower of Dieric Bouts and was painted after 1485 in the Netherlands. According to the legend, the giant carried the Child across a river and felt the weight of the whole world.',
  [sp(0.92, 0.38, 0.05, 'Hermit with a lantern', 'A small hermit stands at the cliff on the right, holding a lantern, as in the legend, in which a hermit guided Christopher.'),
   sp(0.2, 0.4, 0.05, 'Boat on the river', 'Tiny boats and a village on the far shore show the painter\'s delight in miniature detail.')])

A('MET459104', 'Fir Trees in Les Trembleaux, near Marlotte',
  'A sunlit track winds up through tall, slender pines on a hillside, with two small walkers on the path in the middle distance, one holding a gun. Patches of blue sky show between the trees, and warm light falls on the sandy ground.\nHenri-Joseph Harpignies painted this in 1854, near the Forest of Fontainebleau, an area favoured by many French landscape painters. It dates from early in his career, before he settled on the watercolours he later became known for.',
  [sp(0.45, 0.61, 0.07, 'Two walkers', 'A man with a gun and a child walk along the path, tiny figures that give the scale of the tall trees.'),
   sp(0.33, 0.35, 0.1, 'Patch of blue sky', 'A gap in the pines lets a bright patch of sky through, which makes the dark trunks stand out.')])

A('MET459128', 'Figures and a Dog in a Landscape',
  'A young woman in a pink satin gown sits at the foot of an autumn tree with a child beside her, while a man in a dark red coat leans in from behind and a long-haired dog lies at the left. The painting is thick and rough, with golden leaves and a stormy blue sky.\nNarcisse-Virgile Diaz de la Peña painted this in 1852. He worked near Fontainebleau and was known for small, richly coloured scenes of costumed figures in woods.',
  [sp(0.2, 0.7, 0.09, 'The dog', 'The shaggy dog is built from thick, rough strokes of brown and grey, a fine example of the loose handling of the picture.'),
   sp(0.78, 0.68, 0.1, 'Pink satin gown', 'The satin skirt glows in pinks and whites against the dark ground and is the brightest passage.')])

A('MET436563', 'Saint Peter and Simon Magus',
  'On a bare courtyard, Saint Peter and Saint Paul kneel in prayer before a seated emperor and his guards, as a body lies stretched on the ground in the foreground. A wooden tower stands behind them and a winged figure rises in the sky above.\nBenozzo Gozzoli painted this small panel around 1461 to 1462 as one of a set of scenes from the lives of the saints. It tells the story of the sorcerer Simon Magus, who tried to fly and fell when the saints prayed.',
  [sp(0.46, 0.45, 0.1, 'Wooden tower', 'The tall lattice of timbers is the platform from which the sorcerer is said to have launched his flight.'),
   sp(0.44, 0.09, 0.06, 'Figure in the air', 'A small figure with spread arms floats above the courtyard, supported by tiny demons around him.')])

A('MET436565', 'Totila before Saint Benedict',
  'A king in a golden suit of armour and a red mantle kneels in front of the seated Saint Benedict, a white-bearded monk in black, who points at him while monks stand behind. The king\'s courtiers wait at the left, and a pink Romanesque church stands behind in a green garden.\nBenozzo Gozzoli painted this small scene around 1461 to 1462. Totila, a Gothic king, is said to have tried to deceive the saint and to have been rebuked for it.',
  [sp(0.45, 0.2, 0.1, 'Pink church', 'The church is painted in a flat rose colour with small arched windows, a clear picture of Italian church architecture of the time.'),
   sp(0.33, 0.65, 0.08, 'Gold armour', 'The king\'s armour is gilded and drawn in sharp lines, and it shows how richly Gozzoli painted military dress.')])

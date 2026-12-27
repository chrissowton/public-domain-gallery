# Met batch 228: paintings from the Metropolitan Museum of Art (two hotspots each; thin sourcing).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET10085', 'James Badger',
  'A child in a long grey-brown gown with a black neck ribbon stands in a garden holding a small yellow bird against the chest and a few red cherries in the other hand. Embroidered panels decorate the skirt, and a stone urn, a tree and a hazy blue sky fill the background.\nJoseph Badger painted the portrait in 1760 in Boston. Children in the colonies were often shown with pets and fruit, which added colour and a hint of innocence to the picture.',
  [sp(0.5, 0.4, 0.05, 'Small yellow bird', 'The bird perched on the child\'s hand is painted in bright yellow and is the first colour the eye picks out against the grey gown.'),
   sp(0.41, 0.62, 0.04, 'Cherries in hand', 'A few red cherries in the child\'s fingers repeat the red accents in the embroidery on the skirt.')])

A('MET11040', 'Molly Wales Fobes',
  'A woman in a pink dress and a tall feathered hat sits stiffly in a chair, holding a folding fan painted with roses. Beside her a blue-green parrot perches on a hoop, a black cat peers from the lower left, and a bird sits on the chair back.\nRufus Hathaway painted this in 1790. He was a physician as well as a self-taught painter, and the flat shapes and crackled paint are typical of New England folk portraiture.',
  [sp(0.25, 0.4, 0.08, 'Parrot on a ring', 'The parrot hangs in a hoop on a thin cord, a pet that signals wealth since such birds were imported.'),
   sp(0.28, 0.65, 0.09, 'The painted fan', 'The open fan is decorated with pink roses and green leaves and echoes the pattern on her bodice.')])

A('MET11610', 'Job Perit',
  'A man in a green-blue coat and a striped waistcoat with a ruffled white shirt front sits with his hand tucked into his vest, his other arm resting on a table. At the lower left lie quill pens in a stand and a sheet of paper.\nReuben Moulthrop painted him in 1790, along with a matching portrait of his wife Sally. Moulthrop worked in New Haven, Connecticut, and his sitters\' flat features and crisp costume details are typical of his style.',
  [sp(0.07, 0.74, 0.07, 'Quills and inkwell', 'The pens and inkwell at the lower left are props that suggest the sitter\'s work or his habit of writing.'),
   sp(0.5, 0.5, 0.1, 'Ruffled shirt front', 'The white ruffle is painted in long light and dark strokes to give the look of crisp linen.')])

A('MET11611', 'Sally Sanford Perit',
  'A woman in a pale blue dress and a gauzy shawl holds a small pendant on a black ribbon, wearing a huge ribboned hat that rises above her dark hair. The background is deep green-grey.\nReuben Moulthrop painted this in 1790 as the companion to his portrait of her husband, Job Perit. The extravagant hat shows the fashion for tall, ribbon-trimmed headwear in the late 1700s.',
  [sp(0.52, 0.1, 0.12, 'Ribboned hat', 'The hat is piled high with folded silk ribbons, a showpiece of fashion in the painting.'),
   sp(0.2, 0.63, 0.05, 'Pendant on a ribbon', 'She holds a small oval pendant on a black ribbon, probably a keepsake portrait or a locket.')])

A('MET813585', 'Hayne Hudjihini, Eagle of Delight',
  'A woman with dark braided hair and a red patterned blouse looks calmly toward the viewer, wearing beaded necklaces, a choker and ornaments at her ears. A pale fur wrap rests around her arms, and the background is dark and plain.\nHenry Inman painted the portrait in 1832 to 1833. In the early 1800s American portraitists made many likenesses of Native American visitors and leaders, and these pictures are now valued as records of dress and ornament.',
  [sp(0.47, 0.66, 0.12, 'Strands of beads', 'Several necklaces in blue, yellow and white beads lie one over another on the red blouse and show the care taken with the jewellery.'),
   sp(0.58, 0.93, 0.04, 'Silver wrist band', 'A bright silver band at the wrist catches the light and is a small, polished detail in the lower part of the picture.')])

A('MET813594', 'Pes-Ke-Le-Cha-Co',
  'A man with a tall red crest of hair and ornaments in his ears turns his head to the side, a black choker at his neck and a medal on a red cord on his chest. A blanket with a painted red horse is draped across his shoulder, against a stormy sky and a line of trees.\nHenry Inman painted this portrait in 1832 to 1833. Medals like the one shown were given to Native leaders by the United States government, and they appear in many portraits of the period.',
  [sp(0.48, 0.72, 0.06, 'Silver medal', 'The round medal on a red cord carries a profile portrait, and it was a typical gift to Native leaders in the early 1800s.'),
   sp(0.33, 0.25, 0.1, 'Red crest', 'The stiff red crest of hair is painted in fine feathery lines, and it is the brightest colour in the picture.')])

A('MET10800', 'Boy of the Crossfield Family (Possibly Thomas)',
  'A young boy in a blue-green coat, an embroidered brown waistcoat and white stockings stands with one hand on his hip and a small book in the other. A heavy red curtain falls behind him, and a row of books can be seen on a shelf at the right.\nJohn Durand painted this about 1766 to 1768 in New York. The books and the grand curtain show the family\'s wish to be seen as educated and well off.',
  [sp(0.12, 0.45, 0.06, 'Book in hand', 'He holds a small book as a sign of education, which was one of the most prized qualities for children of well-off families.'),
   sp(0.88, 0.23, 0.07, 'Shelf of books', 'The shelf at the right edge holds more books, and it adds to the picture\'s message that the family valued learning.')])

A('MET12860', 'Boy with a Fawn',
  'A boy in a powdered wig and a long grey coat with silver braid stands with one hand on his hip while the other dangles a treat over a small fawn on the left. His waistcoat is covered in red flowers, and a distant landscape with a house shows at the left.\nThe painter is unknown, and the picture is dated about 1720. Its flat pattern and the oversized coat are typical of portraits of colonial children, who were often dressed as small adults.',
  [sp(0.09, 0.6, 0.05, 'The fawn', 'The small fawn at his side is likely a pet and a favoured motif in portraits of children in the early 1700s.'),
   sp(0.45, 0.6, 0.1, 'Flowered waistcoat', 'The waistcoat is covered with red blooms and leaves, which are drawn carefully one by one.')])

A('MET435813', 'Aeneas and the Sibyl in the Underworld',
  'Two small figures, a man in armour and a woman in rose and green, walk across a rocky ledge in the middle of a vast cavern filled with fire, smoke and crowds of tiny souls. A burning fortress glows at the right and a green storm light spills in at the left.\nJan Brueghel the Younger painted it in the 1630s, following a long family tradition of crowded fantasy scenes. The subject comes from Virgil\'s Aeneid, in which the hero visits the underworld.',
  [sp(0.35, 0.67, 0.1, 'Aeneas and the Sibyl', 'The two travellers are tiny against the cavern, and it makes the underworld seem vast.'),
   sp(0.72, 0.12, 0.09, 'Burning fortress', 'A tower glows red at the upper right, and the fire lights up the smoke and rock around it.')])

A('MET435894', 'Bathsheba at Her Bath',
  'A woman with a gold ribbon in her hair sits on a cushioned chair beside a silver basin as a maid holds up a mirror and another kneels to dry her foot. A blue curtain hangs at the left and a palace terrace rises above the right.\nGiuseppe Bartolomeo Chiari painted this about 1700. The Old Testament story says that King David watched Bathsheba bathing, and the small figure on the terrace is shown looking down at the scene.',
  [sp(0.8, 0.14, 0.07, 'Watcher on the terrace', 'A tiny figure at the top of the palace steps looks down at the scene, and it is the king whose gaze drives the story.'),
   sp(0.19, 0.86, 0.09, 'Silver basin', 'The large silver bowl with its shell handles shines in the lower left and shows the luxury of the household.')])

A('MET437180', 'The Rebuke of Adam and Eve',
  'In the Garden of Eden, God appears among clouds and cherubs and points down toward Adam and Eve, who have covered themselves with leaves. Eve wipes her eyes and Adam clasps his hands as an apple tree stands above them, and animals rest at the edge of the scene.\nCharles-Joseph Natoire painted this in 1740. It is a lively, high-keyed version of the story in the light, elegant style of the French Rococo.',
  [sp(0.13, 0.7, 0.05, 'Coiled serpent', 'The snake wound at the left edge of the picture is the cause of the fall, though it is easily overlooked in the foliage.'),
   sp(0.8, 0.27, 0.08, 'Apples on the tree', 'The red apples hang among green leaves, and they are painted as bright, round dabs in the branches.')])

A('MET437457', 'The Baptism of Christ',
  'In a wooded landscape glowing with golden light, John the Baptist pours water over Christ while angels and cherubs hover above and a dove descends from a burst of light. Bathers and onlookers crowd the river bank. The scene is framed by a painted stone arch crowned with sculpted angels.\nSebastiano Ricci painted it about 1713 to 1714. The illusionistic frame makes the picture look like an opening in an architectural wall.',
  [sp(0.48, 0.27, 0.05, 'The dove', 'The dove of the Holy Spirit descends in a beam of light, the usual sign of divine approval at the baptism.'),
   sp(0.07, 0.55, 0.07, 'Painted statue', 'The standing figure in the niche at the left looks like carved stone, but it is painted to deceive the eye.')])

A('MET437778', 'Judith with the Head of Holofernes',
  'A woman in a blue satin gown and a plumed hat stands with a sword in her hand, while an older servant in a white headscarf beside her holds the cloth sack that contains the head of Holofernes. A dark tent hangs behind them under a stormy sky, and the walls of a city rise in the distance.\nDavid Teniers the Younger painted this in the 1650s. It tells the biblical story of Judith, the widow who saved her city, and Teniers treats it as a quiet, almost theatrical portrait.',
  [sp(0.7, 0.9, 0.07, 'Sword blade', 'The long blade crosses the foreground and is the one hard, bright line in the dark lower part of the painting.'),
   sp(0.33, 0.12, 0.13, 'Tent canopy', 'The deep blue tent with its tassels locates the scene in a military camp and fills the upper left with dark fabric.')])

A('MET437784', 'Alexander the Great Rescued from the River Cydnus',
  'Soldiers in armour gather around a pale, naked man at the edge of a river and lift him from the water, while a seated man rests at the left. A tent stands at the right and a column of smoke rises into a streaked evening sky.\nPietro Testa painted this about 1650. The story comes from an episode in the life of Alexander the Great, who is said to have fallen ill after bathing in a cold river.',
  [sp(0.7, 0.55, 0.12, 'Rescuers at the water', 'The armoured men bend over the pale figure at the water\'s edge, and their dark metal contrasts with the bare skin.'),
   sp(0.15, 0.56, 0.09, 'Resting figure', 'A seated figure at the left, partly in shadow, sits apart from the group and provides a quiet counterpoint.')])

A('MET438462', 'The Massacre of the Innocents',
  'A young woman in a yellow robe bends over a pale child who lies across her lap, while a girl in blue reaches toward the child and an older woman behind them stares in alarm and covers another child\'s mouth. Small figures beyond an arch suggest the soldiers in the street.\nFrançois-Joseph Navez painted this in 1824. The picture shows the grief and fear of the families, without showing the violence directly, which was typical of the restraint of French and Belgian neoclassical painters.',
  [sp(0.23, 0.22, 0.1, 'Street beyond the arch', 'The cause of the panic is shown only as tiny figures far off in the street, so the picture concentrates on the feelings of the women.'),
   sp(0.27, 0.88, 0.07, 'Gold bowl and cloth', 'The gleaming bowl and linen cloth at the lower left show the simple domestic tasks interrupted by the event.')])

A('MET438724', 'The Annunciation',
  'In a dark room, the Virgin kneels in blue and red beside a small lectern, her hands raised in surprise, as the angel Gabriel sweeps in on a shaft of golden light with a lily in his hand. A white dove hovers in the beam and cherubs drift in at the upper left.\nPhilippe de Champaigne painted it about 1644. He worked for the French court and for the religious community at Port-Royal, and the clear light and calm geometry are typical of his devotional paintings.',
  [sp(0.63, 0.08, 0.06, 'White dove', 'The dove marks the presence of the Holy Spirit and sits at the centre of the beam of light that crosses the picture.'),
   sp(0.88, 0.33, 0.07, 'Lily', 'Gabriel carries a white lily, the traditional flower of the Virgin\'s purity.')])

A('MET438850', 'The Penitent Magdalen',
  'Mary Magdalen leans against a rock with one hand on her heart, her hair loose and her face turned upward, while a young angel and two cherubs gather around her. An open book, a crucifix and a skull lie on the rock at the right.\nCorrado Giaquinto painted it about 1750. The skull and cross are the standard attributes of the penitent saint, and the soft, glowing figures belong to the lighter taste of Italian painting in the mid-1700s.',
  [sp(0.9, 0.68, 0.08, 'Skull and book', 'The skull and the open book are usual props for a saint who withdrew to pray, and the skull stands for the shortness of life.'),
   sp(0.8, 0.1, 0.07, 'Cherub with a wreath', 'A small cherub at the top holds a wreath, which suggests that the saint will be rewarded for her repentance.')])

A('MET441229', 'Hagar and the Angel',
  'A woman in a heavy red brocade robe kneels on the ground with an outstretched hand, looking up at a tall angel with large golden wings who stands in a long yellow garment. The setting is a wooded landscape with blue hills and pale sky.\nFrancesco Maffei painted this about 1657. The story from the Book of Genesis tells how an angel guided Hagar when she was cast out into the wilderness, and Maffei paints it with loose, feathery strokes of paint.',
  [sp(0.17, 0.65, 0.1, 'Brocade robe', 'The red robe is stitched with gold patterns that are suggested with quick flicks of yellow paint.'),
   sp(0.6, 0.28, 0.09, 'Angel\'s wings', 'The wings are built up with broad strokes of warm cream and gold, so that the angel looks bright against the dark trees.')])

A('MET441234', 'Medea Rejuvenating Aeson',
  'In a ruined, overgrown hall, a woman in a pale gown points a wand toward an old man lying on the ground, while a goddess on a cloud looks down from the upper left. Herbs and a cauldron lie scattered at the foot of a stone altar.\nCorrado Giaquinto painted this around 1760. It shows the story from Ovid in which the sorceress Medea restores the youth of Jason\'s father with a magic brew, and the light, feathery style is typical of Italian Rococo painting.',
  [sp(0.57, 0.74, 0.1, 'The old man Aeson', 'He lies stretched out on the ground at the centre of the picture, waiting for Medea\'s spell to take effect.'),
   sp(0.75, 0.14, 0.1, 'Ruined arch', 'The broken arches and the palm leaves overhead give the scene an ancient, magical setting.')])

A('MET441965', 'Dead Christ Supported by Angels',
  'The pale body of Christ slumps across the lap of a seated figure while two young angels lean in, one holding him up at the shoulder and the other looking upward. A crumpled white cloth lies across his hips and a faint halo shows behind his head against a dark background.\nFrancesco Trevisani painted this about 1710 in Rome. The grieving but graceful angels follow a type of devotional image in which the focus is the body.',
  [sp(0.5, 0.73, 0.09, 'White shroud', 'The folded cloth across his lap is the lightest area in the lower half and has soft cool shadows.'),
   sp(0.12, 0.47, 0.06, 'Blue mantle and brooch', 'The left angel\'s blue mantle is pinned at the shoulder with a small brooch, and it is the only cool colour in a warm, dark picture.')])

A('MET816515', 'Allegory of Sacred and Profane Love',
  'A young man with a blue cloak and a laurel crown reclines against a ledge, holding a wreath high in one hand and resting his other arm on a heap of musical instruments, books and a sword. A blindfolded Cupid stands at the left with his hands behind his back, and a calm blue lake lies behind.\nMichele Desubleo painted this in the late 1600s. The books, music and weapons set out the choices between the arts and war, and between different kinds of love.',
  [sp(0.88, 0.5, 0.1, 'Lute and music', 'The lute, violin and open music books at the right stand for the arts, and are painted with great care.'),
   sp(0.41, 0.12, 0.06, 'Laurel wreath', 'The wreath of laurel leaves is the traditional prize of poets and victors.')])

A('MET816519', 'Still Life of Grapes and Peaches',
  'A glass dish on a tall stem holds a ripe peach and pale green grapes, with more peaches and dark grapes spilling over the edge in front of a plain dark wall. A vine leaf and a small insect lie on the fruit.\nPanfilo Nuvolone painted this about 1617. He was a Milanese painter who made some of the earliest independent still lifes in Italy, and the quiet arrangement and strong light show the clarity of that tradition.',
  [sp(0.5, 0.47, 0.1, 'The ripe peach', 'The central peach glows with soft pink and gold and has a velvety bloom that the painter caught with thin paint.'),
   sp(0.5, 0.78, 0.08, 'Glass dish', 'The stem of the dish is painted as dark glass with a gold band, a carefully rendered object that is easy to miss beneath the fruit.')])

A('MET816618', 'Judgment of Paris',
  'The shepherd Paris kneels at the left and offers an apple to one of three goddesses who stand side by side, each posed in a different direction. Hermes, in a winged helmet, watches, and Cupid stands near the middle goddess, while a small dog sleeps on the ground.\nAlessandro Turchi painted this about 1640. The story, in which a mortal chooses the most beautiful goddess, was a favourite subject for the nude in painting.',
  [sp(0.37, 0.9, 0.07, 'Sleeping dog', 'The curled-up dog in the foreground is a quiet detail that has nothing to do with the contest.'),
   sp(0.09, 0.22, 0.06, 'Winged helmet', 'The helmet marks Hermes, the messenger of the gods, who has brought Paris to the contest.')])

A('MET816629', 'The Flight into Egypt',
  'Joseph strides ahead through a stream and reaches back to help Mary, who holds the Child in her blue cloak. A group of cherubs carrying flower baskets floats in a cloud overhead, and a palm and a small angel frame the group at the left.\nCarlo Maratti painted it about 1664. The light-filled, graceful composition shows the clear, calm style of Roman painting in the middle of the 1600s.',
  [sp(0.88, 0.8, 0.08, 'Bundle and staff', 'A bundle and a walking staff lie on the opposite bank, a reminder that the family has set out in a hurry.'),
   sp(0.45, 0.14, 0.1, 'Cherubs with flowers', 'The small angels hold a basket of flowers high above the travellers and scatter a little joy into the dangerous journey.')])

A('MET817124', 'Cain Slaying Abel',
  'Cain raises a club over his fallen brother in a lonely landscape of large trees and blue distant mountains, with a smouldering altar and a thin column of smoke behind them. A wide, cloudy sky lights the rest.\nPier Francesco Mola painted this about 1650 to 1652. The picture deals with the first murder in the Book of Genesis, and Mola places it in a wild, dark landscape in the manner of Venetian painters whom he admired.',
  [sp(0.2, 0.6, 0.15, 'Smoking altar', 'The altar fire sends a thin line of smoke up through the trees, a reminder of the offering that caused the quarrel.'),
   sp(0.6, 0.3, 0.1, 'Distant mountains', 'The blue hills behind the figures give a far, cool horizon against the dark trees and the violent scene.')])

A('MET665702', 'The Sacrifice of Iphigenia',
  'An oval scene against a red ground shows a young woman at an altar with a veiled man at her side, while a goddess descends from the clouds above and cherubs hover below. Smoke rises at the left and soldiers sit watching at the lower right.\nGaetano Gandolfi painted this in 1789. The ancient Greek story tells how the goddess Artemis saved Iphigenia at the last moment, and Gandolfi shows the moment of divine intervention.',
  [sp(0.55, 0.12, 0.08, 'Goddess in the clouds', 'The goddess floats in at the top and extends her arm downward, in the moment that changes the outcome of the story.'),
   sp(0.15, 0.5, 0.09, 'The altar', 'The stone altar at the left with its flame and animal shape is where the sacrifice is about to happen.')])

A('MET670765', 'The Death of Cleopatra',
  'A woman in a pink robe with a gold collar looks up, eyes wet, as a small dark snake wraps around her arm and coils at her chest. A pearl drop hangs from her ear and a shaft of cool light falls across the dark background.\nGuido Cagnacci painted this about 1645 to 1655, near the end of his career, which he spent in Venice and Vienna. The story of the queen of Egypt\'s suicide was a popular subject, and he turns it into a quiet, emotional portrait.',
  [sp(0.4, 0.62, 0.08, 'The snake', 'The snake loops around her arm and rests against her chest, and its glossy black body is the darkest accent in the picture.'),
   sp(0.6, 0.13, 0.1, 'Shaft of light', 'A cool beam falls from the upper right and separates the lit figure from the dark wall.')])

A('MET687513', 'The Lamentation',
  'The pale head and shoulders of the dead Christ rest against his mother\'s arm and chest while she, in a green veil, bows her head in grief, and two mourners stand beside them. The dark cross rises behind, and the black background sets off the faces.\nLuis de Morales painted this around 1560. He worked in Extremadura in western Spain and was nicknamed the Divine because he made many intensely emotional devotional images like this.',
  [sp(0.55, 0.87, 0.07, 'Hand on the chest', 'Mary\'s hand rests on the wounded chest in a gentle, protective gesture that is the physical centre of the picture.'),
   sp(0.57, 0.07, 0.08, 'The cross', 'The dark wood of the cross rises behind the group and almost disappears against the black background.')])

A('MET712013', 'Grape Vines and Fruit, with Three Birds',
  'Clusters of green and dark grapes hang among broad leaves and peaches, figs and apples against a dark ground, with small birds and a handful of strawberries on the ground below. The whole canvas is filled with the vine, like a hanging tapestry.\nBartolomeo Cavarozzi painted this around 1615 to 1618. He was an Italian follower of Caravaggio who worked in Rome and in Spain, and this is among the earliest independent still lifes made in that circle.',
  [sp(0.56, 0.93, 0.05, 'Wild strawberries', 'A small heap of red strawberries lies at the bottom, one of the few bright red notes in the dark picture.'),
   sp(0.9, 0.89, 0.05, 'Bird at the edge', 'A small pale bird stands at the lower right among the leaves, a lively detail in the still life.')])

A('MET888924', 'Still Life with a Vase of Flowers, Melon, Peaches and Grapes',
  'A cut-crystal vase of white roses and blue flowers stands on a stone ledge beside a split melon with a fly on its flesh, three ripe peaches and a bunch of green grapes. The peaches and vine leaf are painted with a soft, fuzzy bloom.\nThe picture is dated 1780 and was painted by an aristocratic woman, Charlotte Eustache Sophie de Fuligny-Damas. The sharp finish and carefully arranged fruit follow the Dutch and French still-life tradition.',
  [sp(0.6, 0.47, 0.04, 'Fly on the melon', 'A tiny fly sits on the cut melon, a small illusionistic joke that reminds viewers of how quickly ripe fruit spoils.'),
   sp(0.33, 0.44, 0.07, 'Crystal vase', 'The vase is cut with a diamond pattern and gold mounts, and the clear glass is rendered with sharp highlights.')])

A('MET436858', 'The Rape of Tamar',
  'A man in a loose cream and blue drapery lunges toward a woman in a gold gown with a blue wrap, who pulls back with a cup falling from her hand. A heavy red curtain and a column fill the upper part of the scene, and a servant at the left turns away from the struggle.\nEustache Le Sueur painted this probably in the early 1640s. It illustrates a story from the Book of Samuel, and he composes it with the balance and clear colour of French classical painting.',
  [sp(0.75, 0.12, 0.13, 'Red curtain', 'The red hanging fills the upper right with rich colour and gives the scene a dramatic backdrop.'),
   sp(0.08, 0.74, 0.08, 'Gold ewer', 'The gilded ewer on the floor at the lower left is a precise piece of still-life painting in the corner.')])

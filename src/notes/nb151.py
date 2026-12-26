# Batch 151: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q121411536', 'Portrait of Isaac Newton', "A man with long grey curls sits in a dark gown, looking steadily to one side.\nGodfrey Kneller painted Isaac Newton in 1689, when the scientist was in his forties. The picture was little seen in Newton's lifetime and became widely known only in the 1860s, through an engraving and a painted copy.", [
    sp(0.565, 0.271, 0.12, 'The face', 'Deep-set eyes and a firm mouth give him an intent expression.'),
    sp(0.565, 0.14, 0.11, 'Grey hair', 'His own long silvery hair falls loose, with no wig to cover it.'),
    sp(0.289, 0.897, 0.1, 'The hand', 'Long fingers gather the folds of the gown across his body.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Isaac_Newton')
A('Q133261608', 'Adam and Eve in the Garden of Eden', 'Two small figures sit beneath a great fruit tree, surrounded by birds and beasts.\nJan Brueghel the Younger painted this panel in the seventeenth century. Adam and Eve have eaten the forbidden apple, and around them gather creatures from distant lands, including lions, macaws and guinea pigs. The garden is lush and dark.', [
    sp(0.362, 0.637, 0.1, 'Adam and Eve', 'The pale bodies of the couple stand out against the dark foliage.'),
    sp(0.356, 0.23, 0.08, 'Macaw', 'A bright red parrot from the New World perches in the branches.'),
    sp(0.668, 0.935, 0.06, 'Guinea pigs', "Small furry animals from South America nibble at the water's edge."),
], 'https://en.wikipedia.org/wiki/Adam_and_Eve_in_the_Garden_of_Eden')
A('Q137655378', 'The Love of James the First, of Scotland', 'A young woman in a deep blue gown reaches up a stone wall to offer a flower.\nJohn Everett Millais painted this in 1858 and 1859. It draws on the story of King James the First of Scotland, a prisoner at Windsor, who fell in love with Lady Joan Beaufort as she walked below.', [
    sp(0.36, 0.083, 0.12, 'The hand above', 'Fingers reach out from the prison opening to take the flower.'),
    sp(0.54, 0.25, 0.14, 'Lady Joan', 'She turns her face aside, as though watching for anyone approaching.'),
    sp(0.56, 0.449, 0.14, 'Basket of flowers', 'Spring blooms she has gathered spill from the basket at her waist.'),
], 'https://en.wikipedia.org/wiki/The_Love_of_James_the_First,_of_Scotland')
A('Q137784826', 'The Highland Lassie', 'A girl in a striped pink jacket looks directly out from a painted oval.\nJohn Everett Millais painted this in Scotland in 1854. Who she was is uncertain: she has been called an unnamed Scottish girl, and also Effie Gray, who fell in love with Millais on a holiday in the Trossachs.', [
    sp(0.493, 0.271, 0.13, 'Her gaze', 'Pale eyes meet the viewer with a calm and serious look.'),
    sp(0.478, 0.626, 0.16, 'Striped jacket', 'Fine pink and red stripes are drawn with careful, separate strokes.'),
    sp(0.896, 0.897, 0.08, 'Bare paper', 'Outside the oval the pale ground is left almost untouched.'),
], 'https://en.wikipedia.org/wiki/The_Highland_Lassie')
A('Q140357829', "Kate Nickleby at Madame Mantalini's", "A young woman in black pauses over a heap of white fabric in a workroom.\nWilliam Powell Frith painted this in 1842 to illustrate Dickens's novel Nicholas Nickleby. Kate works for a milliner and her thoughts have drifted. Dickens commissioned the picture and later hung it in his dining room.", [
    sp(0.642, 0.376, 0.1, 'Kate', 'She looks out wistfully, her needlework momentarily forgotten in her lap.'),
    sp(0.308, 0.647, 0.14, 'The gown', 'A great cloud of white gauze waits to be sewn.'),
    sp(0.887, 0.09, 0.08, 'Workroom sign', 'Painted lettering on the wall tells where she is employed.'),
], 'https://en.wikipedia.org/wiki/Kate_Nickleby_at_Madame_Mantalini%27s')
A('Q13571594', 'The Rape of Europa', 'A bull swims out to sea carrying a woman who clings to its horn.\nPeter Paul Rubens copied this from Titian while in Madrid in 1628 and 1629. It tells how Zeus, disguised as a bull, carried the Phoenician princess Europa off to Crete, while her companions call helplessly from the shore.', [
    sp(0.742, 0.471, 0.09, 'Europa', 'Her head is thrown back beneath a swirl of rose-red drapery.'),
    sp(0.895, 0.617, 0.1, 'The bull', 'The garlanded white head looks out calmly above the waves.'),
    sp(0.264, 0.11, 0.1, 'Cupids', 'Little winged archers tumble through the sky above the scene.'),
], 'https://en.wikipedia.org/wiki/The_Rape_of_Europa_(Rubens)')
A('Q15880879', 'Countess Katarzyna Potocka', 'A young woman in richly coloured eastern dress stands within an oval.\nFranz Xaver Winterhalter painted her in 1854, at the request of her sister Elzbieta Krasinska. The costume recalls the time the countess and her husband spent in exile in the Middle East. She looks every inch a great lady.', [
    sp(0.463, 0.282, 0.12, 'Her face', 'Dark eyes and parted hair frame a cool, composed expression.'),
    sp(0.498, 0.501, 0.1, 'Pearls', 'Long ropes of pearls fall across the red silk bodice.'),
    sp(0.202, 0.605, 0.12, 'Embroidered sleeve', 'Gold thread and bright stripes glow against the darker landscape.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Countess_Potocka')
A('Q16038710', 'An Elderly Couple', 'An old man and an old woman sit with folded hands before a shared landscape.\nHans Memling painted these panels around 1470 to 1472. Once a pair side by side, they are now apart: the man is in Berlin and the woman has been in the Louvre since 1908. Both are painted with care.', [
    sp(0.244, 0.448, 0.09, 'The husband', 'Lines and sagging skin are recorded honestly but with great dignity.'),
    sp(0.736, 0.17, 0.1, 'White headdress', 'A tall linen veil falls in crisp folds around her face.'),
    sp(0.498, 0.398, 0.09, 'Shared view', 'The view behind continues across both panels and links them.'),
], 'https://en.wikipedia.org/wiki/Diptych_of_an_elderly_couple')
A('Q16934583', 'View of Florence from San Miniato', 'A wide evening panorama shows a city of towers and domes in a valley.\nThomas Cole painted this in 1837, remembering his time in Italy. The view is taken from the hill of San Miniato, and the soft glowing light turns the whole of Florence into a Romantic vision. The sky is very wide.', [
    sp(0.822, 0.5, 0.12, 'The cathedral', "Brunelleschi's great dome rises above the roofs of the city."),
    sp(0.559, 0.463, 0.07, 'Palazzo Vecchio', 'A slender tower marks the old seat of the city government.'),
    sp(0.529, 0.88, 0.07, 'Resting figures', 'Small people relax on the terrace wall in the foreground.'),
], 'https://en.wikipedia.org/wiki/View_of_Florence_from_San_Miniato')
A('Q123114831', 'Admiral Rodney', "An admiral in blue stands on a ship's deck with one arm flung out.\nThomas Gainsborough painted this in 1783. George Rodney is shown aboard the captured French flagship Ville de Paris, with the smoke of his victory at the Battle of the Saintes, fought in April 1782, still behind him.", [
    sp(0.607, 0.261, 0.09, 'Rodney', 'He gazes into the distance like a commander surveying events.'),
    sp(0.23, 0.897, 0.14, 'French flag', "The enemy's lily-covered standard lies in a heap beside his feet."),
    sp(0.846, 0.793, 0.07, 'Lettering', 'Painted words record his name and the date of the battle.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Admiral_Rodney')
A('Q17863946', 'Portrait of a Dutch Family', 'A couple and two little girls pose before a curtain and a garden.\nFrans Hals painted this around 1635. The father stands in black with a broad hat, and the mother sits at the centre. Fruit and a glass rest on the table, and a town shows in the distance.', [
    sp(0.413, 0.455, 0.1, 'The mother', 'Her wide white ruff and smile make her the centre of attention.'),
    sp(0.84, 0.6, 0.09, 'Youngest girl', 'The smallest child glows in an orange dress and white cap.'),
    sp(0.219, 0.282, 0.08, 'The father', 'He turns out and gestures as though introducing his family.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Dutch_Family')
A('Q17906604', 'Maria Pietersdochter Olycan', "A woman with a lace collar and a closed fan looks out with a slight smile.\nFrans Hals painted her around 1638. She was a Haarlem brewer's daughter who married Andries van Hoorn that year, and the portrait is thought to make a pair with one of her husband. It is a cheerful likeness.", [
    sp(0.482, 0.282, 0.11, 'Her smile', 'A lively, amused look brings the whole portrait to life.'),
    sp(0.5, 0.553, 0.13, 'Lace collar', 'Layer upon layer of lace is suggested with quick, sure touches.'),
    sp(0.231, 0.877, 0.1, 'The fan', 'She holds a folded fan loosely in her lower hand.'),
], 'https://en.wikipedia.org/wiki/Maria_Pietersdr_Olycan')
A('Q18225002', 'Young Girl in a Gold-Trimmed Cloak', 'A pale girl with loose reddish hair gazes out from an oval panel.\nRembrandt signed and dated this in 1632, soon after moving to Amsterdam. It passed through the collection of the Prince of Liechtenstein and others, and now belongs to the Allentown Art Museum in Pennsylvania. She sits very still.', [
    sp(0.524, 0.344, 0.13, 'Her face', 'Soft light falls across her round cheeks and steady eyes.'),
    sp(0.425, 0.689, 0.11, 'Gold trim', 'Thick touches of paint make the embroidered golden edge sparkle.'),
    sp(0.906, 0.532, 0.07, 'Signed and dated', "The painter's monogram and the date 1632 sit beside her shoulder."),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Young_Woman_(Rembrandt)')
A('Q17340681', 'Saints Christopher and Anthony', 'Two saints stand like stone statues in a pair of arched niches.\nThese are the closed outer wings of a small triptych of the Adoration of the Magi by Jacob Cornelisz van Oostsanen, dated 1517. Painted in muted tones, Christopher and Anthony Abbot greet the viewer before the altarpiece is opened.', [
    sp(0.249, 0.397, 0.13, 'Saint Christopher', 'He leans on his staff while carrying the Christ child on his shoulder.'),
    sp(0.763, 0.449, 0.1, 'Saint Anthony', 'The bearded hermit bends over an open book in his hands.'),
    sp(0.249, 0.877, 0.08, 'Name band', 'Lettering below each figure tells the worshipper who is shown.'),
], 'https://en.wikipedia.org/wiki/Adoration_of_the_Magi_(Jacob_van_Oostsanen)')
A('Q18746675', 'A Weeping Woman', "A young woman bows her head and presses a cloth to her cheek.\nThis small study of around 1644 was probably made by a pupil of Rembrandt, copying the master's own study. Carel Fabritius, Samuel van Hoogstraten and Nicolaes Maes have all been suggested as its painter. It is very tender.", [
    sp(0.279, 0.407, 0.14, 'Her face', 'Lowered eyes and a reddened nose convey quiet, real grief.'),
    sp(0.2, 0.668, 0.11, 'The cloth', 'She dabs her tears with a veil gathered in her hand.'),
    sp(0.825, 0.689, 0.11, 'Warm colour', 'Loose strokes of red and brown build up her shawl.'),
], 'https://en.wikipedia.org/wiki/A_Woman_Weeping')
A('Q17818491', 'Girl Singing', 'A girl sings from a book, set within a small diamond-shaped panel.\nFrans Hals painted this around 1628 as one of a pair with a boy playing the violin. Since 2025 it has been owned jointly by the Frans Hals Museum in Haarlem and the Mauritshuis in The Hague. It is full of life.', [
    sp(0.487, 0.47, 0.11, 'Singing', 'Lowered eyes and parted lips show her concentrating on the music.'),
    sp(0.684, 0.762, 0.1, 'The songbook', 'Quick pale strokes describe the pages fanned open in her hands.'),
    sp(0.829, 0.495, 0.06, "Hals's initials", "The painter's linked initials are placed on the plain background."),
], 'https://en.wikipedia.org/wiki/Girl_Singing_(Hals)')
A('Q17863925', 'Woman Holding a Fan', 'A woman in black with a great lace collar turns within an octagonal panel.\nFrans Hals painted this oak panel around 1635, probably in Haarlem. She holds a closed silver fan. An octagonal portrait of a man was made as its companion, and the panel is now in Stuttgart. The brushwork is brisk.', [
    sp(0.504, 0.334, 0.11, 'Her face', 'She looks out levelly, with the slightest suggestion of a smile.'),
    sp(0.418, 0.532, 0.14, 'Lace collar', 'Deep scalloped lace spreads over her shoulders in bright touches.'),
    sp(0.9, 0.61, 0.09, 'Silver fan', 'The closed fan catches the light in a single sharp stroke.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Woman_Holding_a_Fan_(Hals;_Stuttgart)')
A('Q23898', 'Triptych of the Sedano Family', 'The Virgin and Child sit between angel musicians, with donors kneeling on either side.\nGerard David painted this around 1495 for Jean de Sedano, a Castilian merchant. John the Baptist presents the men of the family on the left, and John the Evangelist stands on the right. The setting is calm.', [
    sp(0.498, 0.492, 0.12, 'Virgin and Child', 'Mary sits in a flowing red mantle with the infant at her breast.'),
    sp(0.112, 0.622, 0.1, 'The merchant', 'Jean de Sedano kneels in prayer beneath his patron saint.'),
    sp(0.864, 0.635, 0.1, 'His wife', 'She kneels in black with her hands joined in devotion.'),
], 'https://en.wikipedia.org/wiki/Triptych_of_the_Sedano_family')
A('Q21614138', 'Rest on the Flight into Egypt', 'The Virgin sits on a rock nursing her child, with a tall forest behind.\nGerard David painted this around 1515. Joseph and the donkey rest to one side as the family pauses on its way to Egypt. Some think this version may be a copy by Adriaen Isenbrandt. The mood is quiet.', [
    sp(0.48, 0.56, 0.11, 'Mother and child', "Mary's blue robe spreads around them as she feeds the infant."),
    sp(0.828, 0.626, 0.08, 'Joseph', 'He stoops with his basket and stick, taking a short rest.'),
    sp(0.189, 0.47, 0.09, 'Distant town', 'Buildings and blue hills lie far behind the resting family.'),
], 'https://en.wikipedia.org/wiki/Rest_on_the_Flight_into_Egypt_(David,_Antwerp)')
A('Q21614171', "Altarpiece of the Archers' Guild", 'Christ rises in triumph at the centre of a crowded three-part altarpiece.\nMaerten de Vos painted it around 1590. Christ tramples a dragon, a skull and a scorpion, standing for sin, death and heresy, while the side wings show scenes from the life of Saint George, patron of archers. It is full of figures.', [
    sp(0.508, 0.313, 0.14, 'Christ', 'Draped in red and white, he steps forward in a blaze of light.'),
    sp(0.301, 0.452, 0.13, 'Saint George', "The saint stands in armour with a banner at Christ's side."),
    sp(0.504, 0.835, 0.11, 'The books', 'Open volumes at the bottom are held up for all to read.'),
], 'https://en.wikipedia.org/wiki/Archers%27_Guild_Altarpiece')
A('Q28016353', 'Timon of Athens', 'A ragged man sits by a cave as a soldier and two women approach.\nNathaniel Dance-Holland painted this scene from Shakespeare around 1767. Timon, living in bitter exile, is visited by the general Alcibiades and two courtesans, and flings them gold that he has dug from the ground. Soldiers wait behind.', [
    sp(0.89, 0.47, 0.12, 'Timon', 'The embittered exile turns away, dressed only in skins and cloth.'),
    sp(0.244, 0.195, 0.11, 'Alcibiades', 'The general wears a crested helmet and carries a long spear.'),
    sp(0.488, 0.344, 0.12, 'The women', 'One holds out her golden gown to catch what Timon offers.'),
], 'https://en.wikipedia.org/wiki/Timon_of_Athens_(painting)')
A('Q28024411', 'The Marriage of Princess Alice', 'Bridesmaids in billowing white crowd a drawing room as a couple exchange vows.\nGeorge Housman Thomas painted this for Queen Victoria in 1862 and 1863. Her daughter Alice married Prince Louis of Hesse in the dining room at Osborne House on 1 July 1862, still a time of royal mourning.', [
    sp(0.615, 0.645, 0.07, 'The bride', 'Alice stands in white facing her groom before the officiant.'),
    sp(0.732, 0.342, 0.14, 'Family portrait', 'A large painting of the royal family presides over the ceremony.'),
    sp(0.224, 0.786, 0.14, 'Bridesmaids', 'Full white skirts trimmed with blue ribbon fill the foreground.'),
], 'https://en.wikipedia.org/wiki/The_Marriage_of_Princess_Alice')
A('Q27960454', 'John Knox Preaching before the Lords of the Congregation', 'A preacher leans from his pulpit, arm raised, over a packed and shadowed church.\nDavid Wilkie painted this in 1832, imagining John Knox at St Andrews on 10 June 1559. Catholic bishops bristle with outrage, Protestant lords listen closely, and the Countess of Argyll sits between the two camps. The mood is tense.', [
    sp(0.722, 0.364, 0.09, 'John Knox', 'The preacher thrusts forward with fierce energy from the pulpit.'),
    sp(0.336, 0.644, 0.11, 'The Countess', 'A woman in pale silk catches the light in the middle.'),
    sp(0.153, 0.51, 0.11, 'A bishop', 'Church leaders on the left watch with evident alarm and anger.'),
], 'https://en.wikipedia.org/wiki/The_Preaching_of_John_Knox_Before_the_Lords_of_the_Congregation')
A('Q28048979', 'Henry Brougham', 'A dark-haired man in black stands before a red curtain holding a paper.\nThomas Lawrence painted this in 1825. Brougham, a lawyer and politician, had made his name defending Queen Caroline in 1820 when George the Fourth tried to divorce her. He is said to have disliked the portrait. He looks ready to speak.', [
    sp(0.512, 0.25, 0.11, 'The face', 'Bright eyes and a long nose give him an alert, combative air.'),
    sp(0.541, 0.918, 0.09, 'Clasped hands', 'His hands hold a rolled paper, the tool of an advocate.'),
    sp(0.293, 0.167, 0.13, 'Red curtain', 'A sweep of crimson sets off the pale face and linen.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Henry_Brougham')
A('Q28017903', 'The Marriage of the Duke of Edinburgh', "Light falls through a high domed chapel on a royal couple at the altar.\nNicholas Chevalier painted this in 1874 and 1875. It records the Orthodox wedding of Queen Victoria's son Alfred to Grand Duchess Maria of Russia in the chapel of the Winter Palace in January 1874. The crowd is large.", [
    sp(0.432, 0.793, 0.09, 'The couple', 'Bride and groom stand before the priest amid candlelight and incense.'),
    sp(0.424, 0.47, 0.11, 'Chandelier', 'A huge hanging light draws the eye down to the ceremony.'),
    sp(0.488, 0.125, 0.14, 'The dome', 'Gilded arches and painted vaults soar far above the guests.'),
], 'https://en.wikipedia.org/wiki/The_Marriage_of_Prince_Alfred,_Duke_of_Edinburgh')
A('Q300536', "A Rake's Progress", "Eight crowded scenes, here set side by side, follow one young man to ruin.\nWilliam Hogarth painted them between 1732 and 1734. Tom Rakewell inherits a miser's fortune, abandons Sarah Young, squanders everything on pleasure and gambling, marries for money, loses that too, and ends in the madhouse of Bethlem.", [
    sp(0.122, 0.268, 0.14, 'The inheritance', "The first scene shows Tom being measured amid his father's hoard."),
    sp(0.624, 0.268, 0.14, 'Among the hangers-on', 'Newly rich, he is surrounded by teachers and flatterers eager for money.'),
    sp(0.875, 0.756, 0.14, 'The madhouse', 'The story closes with Tom stripped and raving, Sarah beside him.'),
], 'https://en.wikipedia.org/wiki/A_Rake%27s_Progress')

A('Q3395798', 'Cervara Altarpiece', 'Seven panels show the Virgin enthroned, saints, an Annunciation and a Crucifixion.\nGerard David painted them by 1507 for the Genoese nobleman Vincenzo Sauli. The altarpiece was split up after the monastery it served was suppressed, and its parts are now in Genoa, New York and Paris. The colours are deep and rich.', [
    sp(0.492, 0.73, 0.11, 'Virgin and Child', 'Mary sits quietly on a throne against a red hanging.'),
    sp(0.492, 0.313, 0.12, 'Crucifixion', 'Mary and John stand on either side of the cross.'),
    sp(0.492, 0.083, 0.09, 'God the Father', 'At the top he raises his hand in blessing among angels.'),
], 'https://en.wikipedia.org/wiki/Cervara_Altarpiece')
A('Q3565300', 'Triptych of Nava and Grimon', 'A Nativity among classical ruins is flanked by two crowded ceremonies.\nPieter Coecke van Aelst painted this in 1546, and Tomas Grimon brought it from Brussels to Tenerife. The wings show the Circumcision and the Presentation in the Temple. The panels were once divided between two families. The scenes are busy.', [
    sp(0.431, 0.495, 0.09, 'The Virgin', 'Mary bends over the newborn amid fallen stone and arches.'),
    sp(0.504, 0.165, 0.09, 'Angels', 'A flurry of winged figures descends from above the ruins.'),
    sp(0.122, 0.514, 0.1, 'The left wing', 'Figures gather round a table for the rite of circumcision.'),
], 'https://en.wikipedia.org/wiki/Triptych_of_Nava_and_Grimon')
A('Q30005108', 'The Infanta Isabella Clara Eugenia', 'A Spanish princess stands full length in black with a towering lace ruff.\nThis portrait of 1599 has been given to Sofonisba Anguissola, though it was once credited to Sanchez Coello. Isabella, daughter of Philip the Second, rests one hand on a chair and holds a handkerchief in the other.', [
    sp(0.494, 0.157, 0.14, 'Her face', 'A calm, pale face sits above a great pleated ruff.'),
    sp(0.457, 0.344, 0.14, 'Jewels', 'Pearls, rubies and diamonds loop down the front of her gown.'),
    sp(0.64, 0.574, 0.12, 'Handkerchief', 'A lace-edged white cloth hangs from her lowered left hand.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Infanta_Isabella_Clara_Eugenia_(Anguissola)')
A('Q3937530', 'Folco Portinari', 'A young man in a black cap joins his hands and looks quietly to one side.\nThe portrait, attributed to Hans Memling and painted around 1490, is thought to show Folco Portinari, nephew of the Medici banker Tommaso Portinari in Bruges. It was first recorded in the Uffizi in 1863.', [
    sp(0.51, 0.34, 0.12, 'His face', 'Smooth, even light models the features with very great precision.'),
    sp(0.816, 0.897, 0.1, 'Clasped hands', 'A ring shows on the hands folded at the lower edge.'),
    sp(0.408, 0.188, 0.12, 'Black cap', 'The dark cap nearly merges with the plain black background.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Folco_Portinari')
A('Q52252392', 'View on the Arno', 'A golden evening sky hangs over a quiet river, a wooded crag and a ruin.\nRichard Wilson painted this around 1760, drawing on his years in Italy. He made more than thirty versions of the view, which helped to teach British collectors to love an idealised landscape. The mood is calm.', [
    sp(0.732, 0.287, 0.09, 'The ruin', 'A broken tower crowns the dark hill above the water.'),
    sp(0.61, 0.804, 0.11, 'Figures', 'A few small people rest and talk beside the river.'),
    sp(0.122, 0.258, 0.14, 'Leaning trees', 'Thin trunks frame the left side and lead the eye inward.'),
], 'https://en.wikipedia.org/wiki/View_on_the_Arno')
A('Q56614340', 'Let the Little Children Come unto Me', 'Jesus sits among a jostling crowd as mothers bring their children to him.\nRembrandt painted this around 1627 in Leiden. It was sold in 2014 as an anonymous Netherlandish work, then recognised by the dealer Jan Six. The varied dress may reflect refugees arriving in the city. The colours are bright.', [
    sp(0.77, 0.397, 0.11, 'Jesus', 'He looks upward while speaking, wrapped in a rose-coloured robe.'),
    sp(0.472, 0.71, 0.11, 'The child', 'A small child stands with their back to us before him.'),
    sp(0.373, 0.25, 0.1, 'Turbaned man', 'Rich eastern headgear and a gold cloak stand out in the crowd.'),
], 'https://en.wikipedia.org/wiki/Suffer_little_children_to_come_unto_me')
A('Q50691742', 'Chesham Street', "A man lifts his shirt while an elderly doctor listens at his side.\nGeorge Washington Lambert painted this in 1910. Friends identified the model as an ex-sailor called Williams, though the face resembles the painter's own. It was shown in London to mixed reviews, and some read it as a self-portrait.", [
    sp(0.467, 0.094, 0.11, 'The patient', 'He throws back his head, with an air of weary patience.'),
    sp(0.328, 0.563, 0.14, 'Bare chest', 'Strong light picks out the bare torso against deep shadow.'),
    sp(0.632, 0.47, 0.11, 'The doctor', 'His grey head bends close as he concentrates on listening.'),
], 'https://en.wikipedia.org/wiki/Chesham_Street')
A('Q64787019', 'The Torgau Altarpiece of the Holy Kinship', "The Virgin and Saint Anne sit with the Christ child among their large family.\nLucas Cranach the Elder painted this in 1509. Anne's three husbands look down from a balcony, and portraits of the Saxon rulers Frederick the Wise and John the Steadfast appear among the holy relatives. Children play below.", [
    sp(0.462, 0.484, 0.11, 'The Virgin', "Mary in blue reaches toward the child on Anne's knee."),
    sp(0.443, 0.145, 0.1, 'The gallery', 'Three men lean over the balustrade and discuss the scene.'),
    sp(0.336, 0.823, 0.11, 'Children', 'Young cousins play on the chequered floor in the foreground.'),
], 'https://en.wikipedia.org/wiki/Torgauer_Altar')
A('Q602530', 'Triptych of the Baptism of Christ', 'Christ stands in the Jordan as John pours water over his head.\nGerard David painted this between about 1502 and 1508. On the side wings Jan de Trompes, treasurer of Bruges, and his second wife Elisabeth van der Meersch kneel with their children and patron saints. A wide landscape runs across the panels.', [
    sp(0.502, 0.505, 0.09, 'The baptism', 'Christ waits calmly in clear water that laps around him.'),
    sp(0.502, 0.147, 0.08, 'The dove', 'God the Father and the Holy Spirit appear in the sky.'),
    sp(0.854, 0.603, 0.1, 'Donor family', 'Elisabeth kneels with daughters, presented by a saint behind her.'),
], 'https://en.wikipedia.org/wiki/The_Baptism_of_Christ_(David)')
A('Q43284760', 'Triptych of Benedetto Portinari', 'A monk reading, the Virgin and Child, and a young man at prayer form a set.\nHans Memling painted these panels in 1487. Saint Benedict and the Madonna are now in Berlin, while the third panel, probably showing Benedetto Portinari himself, is in Florence. Each figure is calm and still.', [
    sp(0.203, 0.201, 0.11, 'Saint Benedict', 'The patron saint bends intently over the pages of his book.'),
    sp(0.53, 0.755, 0.08, 'The apple', 'The Christ child holds a fruit as he sits before his mother.'),
    sp(0.783, 0.358, 0.11, 'The donor', 'A young man with long hair joins his hands in prayer.'),
], 'https://en.wikipedia.org/wiki/Benedetto_Portinari_Triptych')
A('Q3999110', 'Annunciation Triptych', 'An angel enters a bedchamber where the Virgin turns from her reading.\nRogier van der Weyden painted this around 1434, early in his career, reworking ideas from Robert Campin and Jan van Eyck. The centre panel is in the Louvre and the two wings are in Turin. The room is richly furnished.', [
    sp(0.417, 0.417, 0.11, 'The angel', 'Gabriel raises a hand in greeting, dressed in rich brocade.'),
    sp(0.641, 0.616, 0.11, 'Mary', 'She sits low in a dark blue gown with her book.'),
    sp(0.671, 0.278, 0.13, 'Red bed', 'A great scarlet canopy and hanging dominate the whole room.'),
], 'https://en.wikipedia.org/wiki/Annunciation_Triptych_(van_der_Weyden)')
A('Q9395955', 'Saint Luke Painting the Virgin', "Saint Luke leans in at his easel while the Virgin and Child sit for him.\nMaarten van Heemskerck painted this in 1532 and gave it to the Haarlem painters' guild before leaving for Rome. The two panels were later joined into one, and have recently been restored to two. The colours are bold.", [
    sp(0.135, 0.33, 0.07, 'The Child', "The lively infant sits on his mother's lap and looks out."),
    sp(0.755, 0.27, 0.1, 'The painter', 'Luke in a red cap works carefully on the likeness.'),
    sp(0.35, 0.085, 0.07, 'The torch', 'An angel holds up a flame to light the sitting.'),
], 'https://en.wikipedia.org/wiki/Saint_Luke_Painting_the_Virgin_(Heemskerck)')

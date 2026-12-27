# Met batch 225: paintings from the Metropolitan Museum of Art (thin sourcing: two hotspots only where there is a real fact to add).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET437156', 'The Entombment',
  'Mourners lower the pale body of Christ toward a stone tomb, with the Virgin leaning over him and a young man in red lifting his arm. Dark rock rises behind, and the sky above a distant hill is full of heavy cloud.\nMoretto da Brescia painted it in 1554, in the last years of his life. The long, stretched body and the cool, silvery flesh are typical of the elegant style of north Italian painters of the generation after Titian.',
  [sp(0.63, 0.94, 0.06, 'Words on the tomb', 'The lettering cut into the stone ends with the Latin words for "unto death," which recalls the line from Saint Paul that Christ was obedient even to death.'),
   sp(0.15, 0.17, 0.07, 'Crosses on the hill', 'On the horizon at the upper left, three tiny crosses mark Calvary, the place where the scene just before this one took place.')])

A('MET437168', 'Christ Shown to the People',
  'Christ, wearing the crown of thorns and a white cloth, is led forward with his hands tied while an official in a red coat gestures to the crowd. A street of Gothic buildings recedes behind, with a small group of women in the middle distance.\nJan Mostaert worked in Haarlem in the Netherlands, and set the Gospel scene in a Netherlandish town with high-roofed houses and a church, not an eastern city. The panel is dated about 1510 to 1515.',
  [sp(0.26, 0.74, 0.07, 'Bound hands', 'The rope around the wrists is carefully painted, and it is the visual centre of the scene, since the scene is built around a captive displayed to a crowd.'),
   sp(0.53, 0.22, 0.09, 'A Netherlandish street', 'The tall, stepped gables and church tower belong to a northern European town. Painters regularly set the Passion in their own streets.')])

A('MET437229', 'Virgin and Child with Angels',
  'Mary sits on the grass in a walled garden and hugs the Child to her cheek, while two angels read from a book beside a tall Gothic fountain. A pair of peacocks and a palace with an arched gateway stand behind, and a hilly landscape fills the distance.\nBernard van Orley was a Brussels painter who worked for the court of Margaret of Austria. Around 1518 he combined the crisp detail of the Netherlandish tradition with Italian ideas about architecture, which shows in the carved gate.',
  [sp(0.1, 0.55, 0.08, 'Gothic fountain', 'The spired fountain at the left is an image of life and purity. It is painted like a miniature piece of carved stone architecture.'),
   sp(0.7, 0.44, 0.05, 'Peacocks', 'Peacocks were traditional symbols of immortality in Christian art, and this pair stands on the steps behind the Virgin.')])

A('MET437231', 'The Adoration of the Shepherds',
  'The Child lies on a white cloth on the grass while Mary kneels in blue with her hands folded, and Joseph leans on a stone ledge beside her. Two shepherds kneel at the right and an old herdsman rests in the distance, with a lake, a city and blue rocky hills beyond.\nL\'Ortolano worked in Ferrara in northern Italy, and painted this in the late 1520s. The picture has been transferred from its original canvas, but the clear colours and wide landscape still convey the region\'s taste.',
  [sp(0.48, 0.85, 0.07, 'Child on the ground', 'The infant is laid directly on a cloth on the ground, a way of showing the Nativity that follows a popular medieval vision of the scene.'),
   sp(0.8, 0.2, 0.09, 'City and hills', 'The pale city and craggy blue mountains in the distance are painted in softer, cooler colours, which makes them look far away.')])

A('MET436311', 'Madonna and Child',
  'The Virgin wears a deep red hood and holds the Child close against her cheek, his arms thrown around her neck. A small green landscape and strip of sky show behind them, and both have gold halos. A wide gilded border runs around the edge of the panel.\nVincenzo Foppa, a leading painter in Lombardy, made it around 1480 using tempera, oil and gold. The sombre, almost sculpted faces are typical of his serious style.',
  [sp(0.84, 0.35, 0.04, 'Cross in the halo', 'The Child\'s halo carries a cross in its design, a hint of his later Passion that is built into the gold itself.'),
   sp(0.04, 0.5, 0.04, 'Gilded border', 'The gold frame with its worn surface is part of the panel and shows how such pictures were meant to glow in candlelight.')])

A('MET436909', 'Madonna Adoring the Child with the Infant Saint John the Baptist',
  'Mary kneels with her hands pressed together, looking down at the Child who lies on a blue cloth, while the infant John the Baptist kneels at the left. The tondo opens into a landscape with a lake, soft blue hills and a stone building at the right.\nLorenzo di Credi was a Florentine painter who trained in the workshop of Verrocchio, where Leonardo da Vinci was also a pupil. This round panel from the early 1490s shows his clear outlines and smooth, enamel-like finish.',
  [sp(0.32, 0.4, 0.08, 'Lake and hills', 'The distant lake and mountains fade into blue haze, a way of showing depth that was being refined in Florence in these years.'),
   sp(0.3, 0.83, 0.07, 'Blue cloth', 'The pale blue cloth and cushion under the Child make a bright resting place against the dark ground.')])

A('MET435614', 'Madonna and Child with the Young Saint John the Baptist',
  'The Virgin sits on a stone bench at an open window holding the standing Child, who raises his hand in blessing, while the young Saint John looks up from the lower right. Through windows on both sides, farmland and small buildings lie under a blue sky.\nFra Bartolomeo was a Dominican friar in Florence who painted in a calm, balanced manner that influenced his friend Raphael. This panel is dated about 1497.',
  [sp(0.15, 0.38, 0.08, 'Tiny riders', 'In the window at the left, minute horsemen gallop across a green field, a lively detail set far from the quiet figures in front.'),
   sp(0.86, 0.25, 0.08, 'Farmstead', 'The little house, trees and fields at the right window give a glimpse of the Tuscan countryside.')])

A('MET435651', 'The Lamentation',
  'The dead Christ lies across the lap of his mother, supported by Saint John at the left and Mary Magdalen at the right, with the cross standing behind them and a pale town on a hill in the distance. A crown of thorns, nails and a jar of ointment lie on the ground.\nAmbrosius Benson was active in Bruges in the 1520s and 1530s. The still-life of objects in the foreground is arranged like a row of relics.',
  [sp(0.25, 0.91, 0.09, 'Crown and nails', 'The crown of thorns and the nails lie on the ground at the left, the instruments of the Passion set out neatly like relics.'),
   sp(0.79, 0.89, 0.05, 'Ointment jar', 'The jar is the usual attribute of Mary Magdalen, who brought ointment to the tomb to anoint the body.')])

A('MET436721', 'Christ Crowned with Thorns (Ecce Homo), and the Mater Dolorosa',
  'Christ, in a green cloak with his arms tied and the crown of thorns on his head, stands beside his mother, who clasps her hands in grief, in front of an arched stone frame. A distant walled city can be seen through the openings.\nAdriaen Isenbrant worked in Bruges, a city famed for paintings of this devotional type, in which the two sorrowing figures were meant to prompt private prayer. The picture dates to about 1530 to 1540.',
  [sp(0.27, 0.75, 0.07, 'Tied wrists', 'The rope looped around Christ\'s wrists and the reed in his hand are the signs of his mockery by the soldiers.'),
   sp(0.38, 0.17, 0.07, 'City in the distance', 'The small walled city behind the arches is painted like a northern European town with towers and rooftops.')])

A('MET436795', 'Virgin and Child',
  'The Virgin holds her sleeping Child on her knee and points to a page of an open prayer book, with a bowl of fruit, a cut lemon and a glass on the table in front. Behind them a wide landscape of rocks, villages and a distant bay runs to a high horizon.\nJoos van Cleve was a leading painter in Antwerp, and he painted this around 1525. The still-life details are painted with the same sharp realism as the figures.',
  [sp(0.29, 0.82, 0.08, 'Bowl of fruit', 'The gilded cup is piled with grapes and a split pomegranate. The pomegranate was often used as a sign of the Resurrection.'),
   sp(0.86, 0.93, 0.05, 'Cut lemon', 'The half lemon with its skin, peel and pith is a showpiece of imitation, like a miniature still life tucked into the corner.')])

A('MET435755', 'The Baptism of Christ',
  'Christ stands in the river with his arms crossed over his chest and a white cloth around his hips, while John the Baptist pours water over him from the right. An angel offers a cloth at the lower right, and two cherubs hang in the sky at the upper left.\nSébastien Bourdon painted it around 1650 in an oval format. He worked in Paris and Rome, and the clear drawing and the balanced grouping reflect the classical taste of French painting at that time.',
  [sp(0.62, 0.8, 0.08, 'Angel\'s cloth', 'The angel holds a length of white cloth ready for Christ after the baptism, a gesture of care in the lower right.'),
   sp(0.4, 0.92, 0.07, 'River water', 'The shallow water breaks around Christ\'s legs in fine ripples. Here the Jordan is shown as a calm, wooded stream.')])

A('MET437286', 'The Death of Harmonia',
  'A woman in a white satin gown and a gold-patterned shawl collapses backward as a soldier in a leopard skin and red-plumed helmet reaches out to strike her, with other figures crowding behind. A second woman lies in the foreground draped in pink silk.\nJean-Baptiste Marie Pierre painted this scene from ancient history around 1740 to 1741. The rich fabrics and the strong twisting poses show the taste for drama in French academic painting of the time.',
  [sp(0.4, 0.25, 0.05, 'Plumed helmet', 'The soldier\'s helmet with its crimson plume gives the scene its sharpest touch of red and marks him as the aggressor.'),
   sp(0.78, 0.5, 0.08, 'Patterned shawl', 'The shawl in orange, gold and blue is painted with all the detail of real brocade, a showpiece of the painter\'s technique.')])

A('MET437845', 'The Triumph of Mordecai',
  'A crowd in oriental costume gathers in a city square lined with palaces, obelisks and domes, with a white horse and mounted guards at the centre and kneeling people at the lower right. A woman with an infant sits beside them.\nJean François de Troy painted it around 1736. The scene comes from the Book of Esther, in which Mordecai is honoured by the king. De Troy was one of the leading French painters of history subjects, and this lively design has the look of a preparation for something larger.',
  [sp(0.57, 0.6, 0.1, 'The white horse', 'In the Book of Esther, Mordecai is paraded through the city on the king\'s horse as a reward, and the white horse stands at the centre of the picture.'),
   sp(0.85, 0.27, 0.1, 'Palace and obelisks', 'The domed buildings and the pointed obelisk are an imagined eastern city, built from European ideas about ancient Persia.')])

A('MET437862', 'Pietà',
  'The dead Christ lies across a white shroud, his head resting on his mother\'s lap, while she lifts one hand in a gesture of grief. His wounds are visible on his hands, side and legs, and a crown of thorns rests on a dish at the left.\nJuan de Valdés Leal painted it around 1657 to 1660 in Seville. He was known for strong, unsparing realism and dramatic light, a style that stood against the gentler religious pictures of his rival Murillo.',
  [sp(0.15, 0.36, 0.06, 'Mary\'s raised hand', 'Her hand is held out over her son, a gesture that suggests both grief and the plea for the viewer to look.'),
   sp(0.08, 0.52, 0.08, 'Crown of thorns', 'The crown lies on a round dish at the left edge, painted with the same hard realism as the body.')])

A('MET437172', 'The Crucifixion',
  'Christ hangs from a plain wooden cross against a dark, stormy sky, his body pale in the light and a white loincloth tied at his hip. A small paper sign is nailed at the top, and a distant city lies under the clouds at the lower right.\nBartolomé Estebán Murillo, the most popular painter in Seville, made it around 1675. The single figure and the simple setting are meant to focus private prayer.',
  [sp(0.47, 0.07, 0.05, 'The inscription', 'The small sign at the top carries the letters INRI, the Latin initials for the title nailed above Christ.'),
   sp(0.62, 0.85, 0.08, 'The distant city', 'The small city at the horizon is lit by a thin line of light under the dark sky, which gives the picture a setting and a sense of distance.')])

A('MET438158', 'Springtime',
  'A young couple sit close together on a rope swing in a green wood, the girl in a sheer white dress and the boy in red, as their embrace carries them forward. Irises grow at the lower left, and dappled light falls through the leaves.\nPierre-Auguste Cot painted it in 1873. It was a great success and became one of the most widely reproduced French pictures of its time, standing for youth and the season of the title.',
  [sp(0.1, 0.72, 0.07, 'Irises', 'The purple irises at the lower left are painted with careful detail, a small botanical touch that supports the spring theme of the title.'),
   sp(0.65, 0.75, 0.08, 'Trailing veil', 'The thin gauze of the girl\'s dress hangs in a long curve below the swing, painted in thin white strokes over the dark leaves behind.')])

A('MET437463', 'Portrait of a General Officer',
  'A man in a powdered wig and steel armour with blue ribbons leans on a baton, his white silk sash tumbling in broad folds across his knees. A helmet lies at the right and a cavalry fight can be seen in the dusky distance at the left.\nHyacinthe Rigaud was the leading court portraitist of Louis XIV and later Louis XV, and this portrait dates to about 1710. The glittering armour and sweeping silk follow the formula that made his grand portraits famous.',
  [sp(0.85, 0.7, 0.07, 'Helmet', 'The polished helmet at the right reflects the surrounding light and is a counterweight to the sitter at the left.'),
   sp(0.1, 0.52, 0.07, 'Battle behind', 'A tiny cavalry skirmish at the left horizon marks the sitter as a military commander without needing any text.')])

A('MET436583', 'Study of a Woman\'s Head',
  'A young woman with reddish hair, a violet headscarf and a worried expression looks to the side, her blouse of grey-white satin open at the neck under a dark vest. The background is dark and plain.\nJean-Baptiste Greuze painted many such heads, which show a strong feeling and were sold as pictures in their own right. This one dates from about 1780 and is painted on a wooden panel.',
  [sp(0.25, 0.25, 0.09, 'Headscarf', 'The scarf is tied with a loose bow and painted with a soft violet sheen that is the most colourful part of the picture.'),
   sp(0.12, 0.72, 0.1, 'Satin sleeve', 'The white sleeve at the left is painted with sharp highlights and a cool grey, a good example of how Greuze rendered silky fabric.')])

A('MET436691', 'Richard Humphreys, the Boxer',
  'A shirtless young man in cream breeches and white stockings crouches in a fighting stance with his fists raised, against a hill and a dark stormy sky. A red garter ties one stocking below the knee.\nJohn Hoppner painted this portrait of Richard Humphreys, a celebrated English bare-knuckle boxer of the 1780s. The pose and the broad landscape follow the manner of grand portraits, which gives a sporting hero the look of a classical athlete.',
  [sp(0.57, 0.3, 0.08, 'Raised fists', 'The raised fists are held in the guard position of eighteenth-century bare-knuckle boxing, where the hands were held high.'),
   sp(0.88, 0.7, 0.05, 'Red garter', 'The red band at the knee is the one bright accent against the pale stockings and a small sign of the athlete\'s costume.')])

A('MET459111', 'Sea and Cliffs',
  'Pale golden cliffs with a green cap of grass rise above a shore where small fishing boats with orange and grey sails ride the waves. Swirling strokes of blue, pink and cream fill the sea and sky.\nAuguste Renoir painted it around 1885. He had been painting the Channel coast of France in the early 1880s and used short, feathery strokes of colour to capture light on water rather than outline each form.',
  [sp(0.42, 0.57, 0.1, 'Boats', 'The sails are the strongest colour accents in the whole picture, small notes of orange and grey among the blue surf.'),
   sp(0.56, 0.42, 0.1, 'Chalk cliffs', 'The cliffs are built from warm cream, yellow and pale pink rather than plain white, with the green grass above.')])

A('MET459029', 'The Molo, Venice, from the Bacino di San Marco',
  'Seen from the water, the waterfront of Venice runs across the picture, with the white library at the left, the bell tower rising in the centre and the long Gothic Doge\'s Palace at the right. Boats with awnings crowd the quay and a large ship rides at the left.\nLuca Carlevaris painted four Venetian views of this kind around 1709, and he is regarded as one of the founders of Venetian view painting.',
  [sp(0.78, 0.6, 0.1, 'Doge\'s Palace', 'The long palace façade, with its pointed arches and patterned wall, was the seat of the government of Venice.'),
   sp(0.15, 0.6, 0.08, 'The Library', 'The arcaded white building at the left is the library designed by Jacopo Sansovino, and faces the Doge\'s Palace across the small square.')])

A('MET459032', 'The Molo, Venice, Looking West',
  'Looking west along the waterfront, the corner of the Doge\'s Palace rises at the right, with the two tall columns of the Piazzetta beyond it and a crowd of tiny figures on the quay. A big ship is moored at the left and the domes of a church show across the water.\nLuca Carlevaris painted this around 1709 as one of a set of Venetian views. His many small figures and strong sunlight give the scene a lively, bustling feel.',
  [sp(0.56, 0.62, 0.07, 'Two columns', 'The two granite columns of the Piazzetta carry statues of Venice\'s patron saints, and mark the formal entrance to the city from the sea.'),
   sp(0.36, 0.6, 0.06, 'The Salute', 'The domes at the left belong to the church of Santa Maria della Salute, built after the plague of 1630.')])

A('MET10431', 'The Constitution and the Guerriere',
  'Two sailing ships lie side by side in a stormy sea, the American frigate at the left firing and flying stars and stripes while the damaged British ship at the right has torn sails and broken spars. A dramatic sky of white and grey cloud arches overhead.\nThomas Chambers painted this scene around 1845. It shows the famous battle of August 1812 in which the USS Constitution defeated HMS Guerriere, and Chambers\'s bold shapes and stylised waves are typical of his self-taught approach.',
  [sp(0.37, 0.12, 0.07, 'Stars and stripes', 'The flags fly from the masthead and stern, making the nationality of the victor clear to anyone looking.'),
   sp(0.69, 0.63, 0.1, 'Shattered rigging', 'The Guerriere\'s masts and sails are ripped and hanging, and the ship was so damaged that it was later burned.')])

A('MET11006', 'Godesberg',
  'A ruined stone wall is overgrown with thick ivy and green growth, with a narrow gap that opens on a patch of sky. The surface is built from detailed brown, grey and green strokes, and a signature and date of May 1852 are written in the lower left.\nJames M. Hart, a Scottish-born American painter, made this study on paper at Godesberg in Germany, where a ruined castle stands near Bonn. He had gone to study in Düsseldorf, a leading centre for landscape painting.',
  [sp(0.25, 0.17, 0.06, 'Gap in the wall', 'The narrow opening shows a small piece of pale sky, which gives depth to a picture that is otherwise all rock and leaves.'),
   sp(0.65, 0.25, 0.12, 'Ivy and moss', 'The green growth is built from many small strokes and dabs, each one catching light on a different leaf.')])

A('MET10508', 'The Hill of the Alhambra, Granada',
  'The red towers and walls of the Alhambra rise on a hill over the white houses of Granada, with a stone bridge, a dusty road and a few travellers in the foreground. Snow-capped mountains stand at the horizon under a warm blue sky.\nSamuel Colman painted this in 1865 after travelling in Spain, where he studied the landscape and the Moorish architecture. He was later one of the founders of the American Watercolor Society.',
  [sp(0.45, 0.4, 0.1, 'The Alhambra', 'The fortress-palace rises above the town, its towers painted in warm red-brown that blends into the hill beneath.'),
   sp(0.12, 0.33, 0.07, 'Sierra Nevada', 'The mountains in the distance carry snow and are painted in cool, pale blues, which makes the sunlit foreground seem warmer.')])

A('MET10805', 'Red School House (Country Scene)',
  'A red one-room schoolhouse stands in a snowy valley with a few children playing outside, while a horse-drawn sleigh with a driver comes along the road in front. Bare trees and distant hills fill the rest of the scene under a pale winter sky.\nGeorge Henry Durrie painted it in 1858. His snow scenes of New England farms were so popular that they were reproduced as prints, helping to shape the image of country life in the American Northeast.',
  [sp(0.67, 0.68, 0.08, 'Schoolhouse', 'The red building with its snowy roof is the one area of strong colour in the pale picture and draws the eye to the centre.'),
   sp(0.4, 0.86, 0.09, 'Sleigh', 'Two horses in harness pull a loaded sleigh along the road, a sign of the winter work that went on in the country.')])

A('MET16580', 'Art Students',
  'In a high studio under a skylight, several young women work at easels and drawing tables among plaster casts and books, while a woman in a dark dress watches from the doorway. Heavy green curtains frame the view into the room.\nLouis Lang painted this around 1871. It is a rare picture of women learning to paint and draw in the nineteenth century, and the plaster casts show how students trained by copying classical sculpture.',
  [sp(0.47, 0.07, 0.05, 'Skylight', 'A high window on the roof provided steady north light, and was the standard way of lighting a studio.'),
   sp(0.68, 0.42, 0.1, 'Plaster casts', 'The casts of antique heads and figures on the wall were what students drew from, in order to learn form and shadow before drawing from life.')])

A('MET10080', 'The Way They Live',
  'A woman in a red headscarf hoes a vegetable garden beside a log cabin with a stacked-stone chimney, while two small children wait nearby. Rows of cabbages grow in the foreground and tall corn and flowers crowd the left.\nThomas Anshutz painted this in 1879 and later became an important teacher at the Pennsylvania Academy of the Fine Arts, where he had studied with Thomas Eakins. The picture was painted outdoors and shows the sharp light of a summer afternoon.',
  [sp(0.75, 0.28, 0.1, 'Stone chimney', 'The chimney is built of stacked, irregular stones painted in warm grey and tan, and it is the strongest vertical in the picture.'),
   sp(0.3, 0.82, 0.1, 'Cabbage rows', 'The cabbages are arranged in a neat row leading into the picture, and their blue-green leaves are painted with great care.')])

A('MET10769', 'A River Glimpse',
  'Through an opening in the trees, a wide river or lake lies under a cloudy sky, with blue mountains in the distance. A path winds through the foreground, where a tiny figure walks beneath the shade of a large tree.\nThomas Doughty was among the first Americans to earn a living mainly by painting landscapes, and this quiet view dates to about 1843 to 1850. Its soft, silvery light helped prepare the way for the Hudson River School.',
  [sp(0.49, 0.7, 0.04, 'Tiny sail', 'A small white sail just shows between the trees, a hint that the lake is a working waterway. The small light dot is also the brightest point in the shaded middle ground.'),
   sp(0.31, 0.77, 0.04, 'Tiny walker', 'A very small figure on the path gives scale to the tree and the open landscape beyond.')])

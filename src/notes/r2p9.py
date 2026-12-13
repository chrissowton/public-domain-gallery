import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q5966323','en:Coronation of the Virgin (El Greco, Illescas)',"""Christ and God the Father, seated on clouds, lower a crown over the head of the Virgin, while a dove shines above and small angels swarm below.
El Greco painted this between 1603 and 1605, one of a group of pictures for the high altar of the Charity sanctuary at Illescas, between Toledo and Madrid. The oval shape was made for its place high in the structure, and the figures were designed to be seen from below. The canvas still hangs in the church for which it was painted.""",[
sp(.49,.45,.15,"The Virgin","Hands joined and head bowed a little, she sits between the two divine persons in a dress of deep red and dark blue, the calm centre around which everything else circles."),
sp(.33,.22,.14,"Christ","Partly bare and wrapped in crimson, the Son reaches across with one hand to hold the crown. His dark hair and warm flesh contrast with the pale figure opposite him."),
sp(.71,.22,.14,"God the Father","An old man with a white beard and flowing white robes takes the other side of the crown. The cloth is painted in quick, cold strokes that seem to give off light."),
sp(.45,.85,.2,"Cherubs","Clusters of small winged heads and bodies tumble among the clouds at the base, forming a living cushion that lifts the whole group upward into the light.")])

A('Q5781032','en:Concert of Angels (El Greco)',"""A group of tall angels in flowing robes sing and play instruments, their long bodies swaying against a grey and troubled sky.
El Greco painted this around 1608, late in his life in Toledo. It seems to have been the upper part of a commission for an Annunciation, and scholars have debated how far it was finished. The freely brushed forms show the daring of his final years, when figures became almost like flames. It is in the National Gallery in Athens. The effect is restless and visionary.""",[
sp(.85,.55,.14,"Large viol","An angel at the edge bows a deep instrument, its long neck forming one of the few firm straight lines among all the billowing drapery and bending figures."),
sp(.35,.45,.15,"Singer with a book","One figure in green holds open music and seems to lead the song. The pale page is a small still point that the other performers gather around."),
sp(.53,.32,.14,"Harp","The curved frame of a harp rises in the middle of the group, played by an angel who turns away, so that the music seems to move in every direction."),
sp(.12,.45,.15,"Robes","Cloth in yellow, grey and violet falls in broad, broken strokes. The paint itself is left visible and gives the surface an energy close to modern painting.")])

A('Q12901580','en:After Dinner at Ornans',"""Four men sit in a dim kitchen around a table at the end of a meal, one playing a violin while the others listen, smoke and drink.
Gustave Courbet painted this in the winter of 1848 to 1849 in his home town of Ornans. It was the first of his very large pictures of ordinary people there, giving to a quiet evening among friends a scale usually kept for history. It was bought by the state and is now in Lille. The dim light and earthy colours hold the scene together.""",[
sp(.82,.3,.12,"The violinist","Seated at the right with head bent over his instrument, he plays for the company. The others have fallen silent, each absorbed in his own thoughts as the music goes on."),
sp(.62,.35,.11,"Man lighting a pipe","With his back half turned and hat still on, he holds a light to his pipe, an unheroic and natural action of the kind that Courbet insisted on painting."),
sp(.55,.82,.16,"Dog under the chair","A large dog lies curled asleep beneath the seat, adding to the sense of warmth and leisure that follows a good supper on a winter evening."),
sp(.25,.55,.13,"Table","A white cloth with glasses and the remains of the meal catches the little light there is, and links the four figures into one quiet circle.")])

A('Q17353990','en:The Bacchante (Courbet)',"""A nude woman lies back in deep sleep on a red cloth and pale drapery, in a shadowy wooded place, with a cup and vessel beside her.
Gustave Courbet painted this between about 1844 and 1847, among his earliest surviving works, when he was still learning from the old masters. The title links it to the female followers of Bacchus, god of wine, and to Renaissance pictures of sleeping figures. The warm flesh glows against the dark surroundings. It belongs to the Rau Collection for UNICEF.""",[
sp(.34,.2,.15,"Head thrown back","With eyes closed and lips parted, the sleeper has given way entirely. The pose suggests the heavy rest that follows wine and fits the title the picture carries."),
sp(.5,.5,.2,"The figure","The body stretches diagonally across the canvas, modelled with soft transitions of light and shade that show how closely the young painter had looked at Venetian and Dutch art."),
sp(.22,.75,.15,"Cup and vessel","A fallen metal cup and jug lie by the drapery, small gleaming objects that explain her sleep and add a still life note to the corner."),
sp(.2,.5,.16,"Red drapery","A rich red cloth spreads beneath her and supplies the one strong colour, warming the skin and separating it from the brown darkness around.")])

A('Q18552705','sv:Madame de Pompadour (målning)',"""A woman in a wide silk gown stands in a shady corner of a garden beside a statue, with a small dog near her hand.
François Boucher painted this in 1759. The sitter was the chief companion of Louis the Fifteenth and one of the great patrons of the age, who set the fashion in dress and decoration and often employed Boucher. The garden sculpture is thought to carry a meaning about friendship that she wished to proclaim. It is in the Wallace Collection in London.""",[
sp(.47,.22,.13,"Her face","Powdered hair, rosy cheeks and a composed gaze present an elegant and self possessed woman, painted with the porcelain smoothness that the court admired in this artist."),
sp(.52,.65,.24,"Silk gown","A great spread of ribbons, lace and flowers over pale satin shows the taste she did so much to shape, and lets the painter display his skill with fabrics."),
sp(.3,.12,.16,"Statue","A carved group on a pedestal looks down from the foliage. Its figures comment on the sitter's chosen theme of loyal affection rather than passion."),
sp(.14,.76,.14,"Little dog","A small pet sits on the bench or ground by her, a familiar sign of faithfulness that supports the message of the sculpture above.")])

A('Q32381','en:Virgin and Child with Saint Anne (Masaccio)',"""The Virgin sits holding her solid, lifelike son, while her mother Saint Anne sits behind and above her and angels hold a patterned cloth of honour.
Masaccio painted this around 1424 to 1425, probably working with Masolino, an older painter. The Virgin and the Child are usually given to Masaccio: they have a weight and clear shadow new to Florentine art. Saint Anne and most of the angels are thought to be by Masolino. It is in the Uffizi. The gold ground still keeps an older manner.""",[
sp(.52,.55,.14,"The Child","Sturdy and upright on his mother's lap, he is modelled by strong light from one side like a small piece of sculpture, very unlike the delicate infants of earlier painting."),
sp(.45,.42,.14,"The Virgin","Her broad form and dark blue mantle make a firm pyramid. The simple, heavy folds give the sense that a real body sits beneath the cloth."),
sp(.5,.22,.14,"Saint Anne","In a red mantle she places a hand on her daughter's shoulder and stretches the other over the child's head, a gesture of protection that shows depth."),
sp(.2,.25,.16,"Angels","Figures in pink and red hold up the brocade and swing censers, lighter and more graceful in manner than the central pair they honour.")])

A('Q521671','en:Pietà of Villeneuve-lès-Avignon',"""The dead Christ lies arched across the lap of his praying mother, between Saint John and Mary Magdalene, against a plain golden sky, with a kneeling cleric at one side.
This painting of the mid fifteenth century was made in the south of France. Its author was long disputed, and it is now accepted as the work of Enguerrand Quarton. The stark outlines and silent gestures make it one of the outstanding images of the late Middle Ages. It is in the Louvre. The mood is solemn and still.""",[
sp(.45,.55,.18,"The body of Christ","Bent into a rigid curve with one arm hanging, the thin body cuts across the whole composition. Its angular shape expresses death with severe and unforgettable simplicity."),
sp(.49,.25,.13,"The Virgin","Her hands are joined and she does not touch her son. The white head cloth and dark hood frame a face of contained, motionless grief."),
sp(.09,.5,.13,"The donor","A man in a white surplice kneels with clasped hands, painted with sharp realism. He looks past the scene, as though seeing it in his prayers."),
sp(.7,.3,.14,"Mary Magdalene","Bowing low, she wipes her eyes with the edge of her cloak and holds the jar of ointment, her emotion more openly shown than the others.")])

A('Q605863','en:Portrait of a Young Man (Lotto, Venice)',"""A pale young man in black stands at a table and turns the pages of a large book, while looking out as if his thoughts were elsewhere.
Lorenzo Lotto painted this around 1530. On the green cloth lie scattered petals, a letter and other small things, and a little lizard. Many readers have seen signs of illness or of disappointment in love, and the picture is sometimes called the sick young man. It is in the Accademia in Venice. The colours are sober and cool.""",[
sp(.45,.2,.13,"Absent gaze","The long pale face and dark eyes look towards us without quite meeting us. The mood of introspection is what makes this one of the painter's most memorable likenesses."),
sp(.63,.55,.16,"The open book","His fingers move through the leaves of a heavy account or volume, but he is not reading; the gesture seems automatic, a habit while the mind is occupied."),
sp(.57,.68,.13,"Petals and letter","Fallen petals and an opened paper lie on the cloth. Such things have suggested a love affair now over, though the meaning is left for the viewer to weigh."),
sp(.08,.22,.14,"View outside","A narrow opening shows sky and countryside beyond the dim room, a glimpse of an active world from which the sitter seems withdrawn. The sky there is pale blue.")])

A('Q607598','en:Virgin of the Councillors',"""The Virgin sits on a carved Gothic throne holding the Child, while five city officials kneel at her sides with their patron saints behind them.
Lluís Dalmau painted this large panel for the chapel of the city government of Barcelona, commissioned in 1443. The king had sent him to Flanders, and the sharp detail, singing angels and landscape show how deeply he had studied Jan van Eyck. It is in the National Art Museum of Catalonia. Every surface, from stone to brocade, is described with care.""",[
sp(.5,.55,.12,"Mother and Child","Raised on the throne and framed by its tracery, they are the focus of every gaze. The soft, broad mantle spreads in folds after the Flemish manner."),
sp(.18,.65,.17,"Kneeling councillors","The officials are painted as individual portraits, with their own faces and crimson gowns, an unusually direct record of the men who governed the city."),
sp(.82,.5,.15,"Patron saints","Behind one group stands Saint Andrew with a large cross, presenting the magistrates to the Virgin and vouching for their devotion. He wears a dark robe."),
sp(.18,.35,.16,"Singing angels","Seen through the arched windows, a choir with open mouths stands before a distant landscape, a motif taken from van Eyck's great altarpiece at Ghent.")])

A('Q732821','en:Portrait of Luca Pacioli',"""A friar in a grey habit demonstrates a geometrical figure on a slate, with an open book before him, while a well dressed young man stands at his side.
The work is attributed to Jacopo de' Barbari and dates from around 1500. The friar is Luca Pacioli, the mathematician whose books spread knowledge of arithmetic and bookkeeping and who worked with Leonardo da Vinci. A glass solid hanging in the air is one of the wonders of the picture. It is in Naples. The whole work celebrates the dignity of learning.""",[
sp(.16,.25,.13,"Glass polyhedron","Half filled with water, the many sided solid hangs from a thread and catches reflections of windows. It is painted with astonishing exactness as a thing to reason about."),
sp(.5,.25,.12,"Pacioli","Hooded and serious, he looks beyond the viewer while his hands go on explaining. He is shown as a teacher caught in the middle of a demonstration."),
sp(.22,.84,.16,"Slate and diagram","With a pointer he touches a figure drawn inside a circle. The slate, chalk and compass make the act of proof the true subject."),
sp(.82,.3,.16,"Young man","Richly dressed and looking straight out, the companion has been identified in various ways. His elegance contrasts with the plain habit of the scholar.")])

A('Q931407','en:The Fairy Feller\'s Master-Stroke',"""Seen through a screen of grasses, a crowd of tiny fairy folk watches a woodman who raises his axe to split a nut.
Richard Dadd worked on this from 1855 to 1864 while confined in Bethlem hospital, where he had been sent after killing his father during a period of severe mental illness. It was made for an official of the hospital who admired his work. The detail is extraordinarily dense. It is in the Tate. The scene rewards very long and patient looking. It is a small picture.""",[
sp(.45,.62,.12,"The feller","Seen from behind with axe lifted, he is about to strike the hazelnut. Every figure seems to hold its breath and wait for the blow that never falls."),
sp(.62,.45,.13,"Patriarch","A bearded figure in a tall crowned hat sits near the centre and raises a hand, apparently giving the signal or forbidding it. His crown rises in tiers like a tower."),
sp(.5,.15,.25,"Upper company","Across the top runs a band of courtiers, dancers and odd characters, each painted with a miniaturist's care though only a few inches high."),
sp(.3,.85,.25,"Grasses","Long pale stems cross the foreground like a lattice, so that we seem to lie in the undergrowth and spy on a hidden world.")])

A('Q1061759','en:Chandos portrait',"""A man with a high bare forehead, dark hair, a short beard and a gold earring looks out from a brown oval, wearing black with a plain white collar.
Painted between about 1600 and 1610 and associated with John Taylor, this is generally thought to show William Shakespeare, although certainty is impossible. It may have served as a model for the engraving in the First Folio. It takes its name from a former owner and was the first picture acquired by the National Portrait Gallery in London.""",[
sp(.47,.27,.17,"Forehead and eyes","The broad, high brow and steady dark eyes have become part of how the playwright is imagined, and countless later images descend from this head."),
sp(.62,.36,.08,"Gold earring","A small hoop hangs from the ear, a touch of fashion that has often surprised those who expect a more sober figure. It glints against the dark hair."),
sp(.45,.6,.17,"White collar","A simple open collar with loose ties stands out against the dark doublet and directs the light back up to the face. The linen is painted thinly and quickly."),
sp(.45,.85,.25,"Black doublet","The dark costume merges with the background, plain and unshowy, so that all attention rests on the head. Its folds are only faintly suggested.")])

A('Q1092638','en:Madonna di Senigallia',"""The Virgin stands holding the Child, who raises his hand in blessing, with an angel on either side, in a quiet grey room lit from a window.
Piero della Francesca finished this small panel around 1474. It was made for private devotion. The stillness, the geometry and especially the fall of light show the painter's interest in Flemish art as well as in mathematics. It is in the National Gallery of the Marches, in the palace at Urbino. The colours are pale, clear and harmonious.""",[
sp(.5,.25,.13,"The Virgin","With lowered eyes and a clear white veil, she has a grave, sculptural calm. Her face is built of simple rounded forms under an even light."),
sp(.66,.45,.13,"The Child","Solemn and upright, he blesses with one hand and wears a necklace of red coral, long regarded as a protection for infants. His white garment is gathered in soft folds."),
sp(.15,.45,.14,"Sunlit room","Behind the angel a shaft of light falls through a window onto the wall, with dust seeming to hang in it, a passage of great delicacy."),
sp(.87,.5,.13,"Angels","The two attendants stand silent with folded hands and pearl jewels, their pale dresses framing the central group like columns. Their eyes are lowered or turned outward.")])

A('Q1675032','en:Italia und Germania',"""Two young women sit close together holding hands, one dark haired and crowned with laurel, the other fair and wreathed with flowers.
Friedrich Overbeck began this in 1811 and finished it in 1828. The women stand for Italy and Germany, and their tender closeness expresses the bond between two cultures that the painter, a German who settled in Rome, wished to unite. The landscapes behind belong to each in turn. It is in Munich. The drawing is precise and the colours are clear and bright.""",[
sp(.38,.3,.15,"Italia","Calm and classical, with smooth dark hair and a laurel crown, she bows her head to listen. Her manner recalls the Madonnas of Raphael."),
sp(.57,.32,.14,"Germania","Her plaited fair hair is bound with flowers as she leans forward eagerly, a figure inspired by the older art of her own country."),
sp(.45,.68,.14,"Joined hands","The clasped hands rest at the centre of the picture and state its meaning directly: friendship, exchange and mutual regard. Both wear rings of simple design."),
sp(.78,.22,.17,"German town","Behind the fair figure rise a church spire and steep roofs, while the other side opens onto a southern landscape. The houses crowd closely below the tower.")])

A('Q2015484','no:Et selskab af danske kunstnere i Rom',"""A group of young men in coats and hats sit and stand in a Roman room with a tall open window, talking and listening.
Constantin Hansen painted this in 1837. It shows Danish artists and architects then living in Italy, at a time when a stay in Rome was an important part of an artist's training. One wears a red fez and stretches out on the floor. The clear light is typical of Danish painting of the period. It is in Copenhagen. The mood is friendly and relaxed.""",[
sp(.24,.7,.13,"Man with the fez","Lying at ease on a rug with his red cap and long pipe, he brings a touch of the traveller's life into the gathering."),
sp(.55,.35,.14,"Balcony","Several men stand by the open doors, outlined against the pale sky and hills. The view places the company firmly in Rome. The hills beyond are hazy and pale."),
sp(.87,.75,.12,"The dog","A spotted dog sits patiently on a chair at the edge, a homely detail that makes the meeting feel unposed. It watches the company calmly."),
sp(.5,.08,.28,"Curtain","A looped pale drape frames the top of the window and gives the simple room a shape almost like a stage. Its folds are painted with great care.")])

A('Q2105277','en:Portrait of Marsilio Cassotti and His Bride Faustina',"""A young man in black places a ring on the finger of his bride in a red gown, while a winged Cupid behind lays a yoke across their shoulders.
Lorenzo Lotto painted this in 1523 at Bergamo, and signed and dated it. The couple belonged to the prosperous society of the town. The yoke is a witty emblem of the bond of marriage, and the laurel on it suggests lasting virtue. It is in the Prado. The portrait is both formal and affectionate in tone.""",[
sp(.55,.18,.13,"Cupid and the yoke","Grinning, the little god settles a wooden yoke on both their necks. It is a playful comment that marriage joins two people and also burdens them."),
sp(.6,.74,.12,"The ring","The two hands meet at the lower centre as the ring is slipped on, the solemn moment that the whole picture records. Her fingers are offered gently."),
sp(.72,.45,.14,"The bride","In crimson satin with a netted headdress, pearls and a pendant, she tilts her head gently and looks out. A heavy necklace lies on her bodice."),
sp(.22,.4,.15,"The groom","Dressed in dark fur and cloth with a patterned cap, he holds himself gravely and turns towards the viewer. His hands are painted with great care.")])

A('Q2350980','en:Santa Lucia de\' Magnoli Altarpiece',"""The Virgin sits enthroned with the Child in a court of pink and green arches, with two saints standing on each side.
Domenico Veneziano painted this around 1445 to 1447 for the high altar of a church in Florence. It is an early example of a single unified field in which saints share the Virgin's space, and the soft morning light and pale colours were new. From one side stand Francis, John the Baptist, Zenobius and Lucy. It is in the Uffizi. The colours are delicate and fresh throughout the whole panel.""",[
sp(.5,.55,.13,"Mother and Child","Raised on a marble step at the centre of the arches, they sit in clear light that falls diagonally across the space and models every form."),
sp(.24,.58,.11,"John the Baptist","Gaunt and weathered in a red cloak, he looks out at us and points to the Child, inviting the worshipper into the scene. His thin legs are bare and brown."),
sp(.86,.55,.11,"Saint Lucy","In profile she holds a dish with her eyes, the usual sign of the patron of the church and of sight. Her yellow hair is tied back."),
sp(.5,.15,.25,"Arches","Slender columns and pointed vaults in delicate colours make an airy building, constructed with careful attention to perspective. Behind them orange trees show above a wall.")])

A('Q2453980','en:Saint John the Baptist in the Wilderness (Bosch)',"""A man in a red robe lies propped on his elbow in a green meadow, pointing towards a lamb, with a strange swollen plant beside him.
Hieronymus Bosch painted this around 1489, probably as the companion to a picture of Saint John the Evangelist. John the Baptist meditates in the wilderness, yet this wilderness is rich and full of odd growths, sometimes read as the temptations of earthly pleasure. It is in the Lázaro Galdiano Museum in Madrid. The mood is dreamy, strange and quiet.""",[
sp(.65,.62,.14,"The saint","Resting his head on his hand with half closed eyes, he seems lost in thought, neither preaching nor acting but contemplating. His bare feet stick out from the robe."),
sp(.83,.88,.11,"The lamb","The small white animal lies in the lower corner. John's finger points to it, for he called Christ the Lamb of God. Its wool is painted in soft white."),
sp(.35,.5,.14,"Fantastic plant","A bulbous fruit on thorny stems, with a bird pecking at its seeds, rises before him as an image of sensual allure. Its shape is like a swollen pod."),
sp(.5,.18,.25,"Distant rocks","Peculiar stone towers and blue hills close the horizon, mixing observation of nature with the painter's invention. Small animals wander in the meadows. Trees dot the hills.")])

A('Q2566840','en:Saint Jerome at Prayer (Bosch)',"""An old man lies face down over a rock, clasping a crucifix, among decaying objects in a marshy place with a calm green landscape beyond.
Hieronymus Bosch painted this late in the fifteenth century, and its exact date has long been disputed. Saint Jerome is shown not as a scholar but as a penitent who struggles against temptation. His red cardinal's robe and hat are thrown aside. It is in the Museum of Fine Arts in Ghent. The painting is small, dense and intensely imagined.""",[
sp(.45,.66,.15,"Prostrate saint","Stretched out with eyes shut, he embraces the small crucifix in an agony of concentration, turning away from everything around him. His bare body is thin and pale."),
sp(.82,.7,.14,"Red robe","The garments of rank lie heaped to one side, painted in strong colour that stands out among browns and greens. A broad hat lies near it."),
sp(.15,.3,.14,"Dead tree and owl","A broken trunk and twisted growth rise on one side, the kind of sinister nature that the painter filled with meaning. Its roots twist into the mud."),
sp(.55,.2,.25,"Peaceful distance","Fields, water and woods stretch away under a quiet sky, in sharp contrast with the troubled ground in front. A village lies far off among trees.")])

A('Q2868852','en:Studio in the Rue de Furstenberg',"""A modest studio with red and ochre tones holds a stove, chairs, a table and many paintings hung on the walls, with no one present.
Frédéric Bazille painted this around 1865 to 1866, showing the Paris studio that he shared with his friend Claude Monet, in a building where Eugène Delacroix had also worked. Some of the canvases on the wall can be recognised as studies by the young painters. It is in the Musée Fabre in Montpellier. The mood is quiet and intimate. The light is soft.""",[
sp(.45,.25,.22,"Wall of pictures","Small landscapes and figure studies hang close together, a record of what was being made there and of the painter's circle of friends. Some are hung in gilt frames."),
sp(.13,.78,.12,"Stove","The round iron stove with its pipe is the source of warmth, an essential and unglamorous fixture of a painter's working life. Its pipe rises up the wall."),
sp(.62,.83,.13,"Paint box","An open box of colours lies on the floor with brushes, as though someone had just stepped away from work. Its lid stands open."),
sp(.75,.68,.13,"Green chair","An upholstered armchair and a draped table give the bare room a little comfort, painted with a sure and quiet touch. Its red seat stands out warmly.")])

A('Q2872711','en:Self-portrait as David (Giorgione)',"""A young man with long curling hair and armour on his shoulder turns his head to give a dark, intense look from a black background.
This portrait of around 1509 to 1510 is given to Giorgione, though not every scholar accepts it as his own work. It was once larger and showed the painter as David with the head of Goliath. The brooding expression became a model for later images of the artist as a solitary genius. It is in Brunswick. The colours are deep and subdued, with sudden gleams.""",[
sp(.55,.35,.14,"The stare","Brows drawn and lips closed, he looks sideways out of the shadow. This fierce, inward expression was quite new in the portraiture of Venice."),
sp(.35,.3,.18,"Long hair","A mass of dark curls dissolves into the background without sharp edges, an example of the soft handling for which the painter was known."),
sp(.2,.87,.16,"Armour","A glint of polished metal on the shoulder recalls the young warrior of the Bible whom the sitter impersonates. A strap crosses the chest."),
sp(.45,.62,.14,"Turned shoulder","The body faces one way and the head another, a twist that gives the small picture movement and a sense of sudden attention. The head is lit strongly from one side.")])

A('Q2873059','en:Around the Piano',"""A man plays at a piano while others stand and sit close around him, all in dark coats, attending to the music.
Henri Fantin-Latour painted this in 1885 and showed it at the Salon that year. The sitters were friends who shared a passion for music, especially that of Richard Wagner, and the composer Emmanuel Chabrier is at the keyboard. Such group portraits were a speciality of the painter. It is in the Musée d'Orsay. The mood is grave, attentive and hushed throughout. Colour is sparing.""",[
sp(.57,.75,.14,"The pianist","Seated at the keys with eyes on the score, he is the centre of the gathering, though painted as quietly as everyone else. His hands rest on the keys with ease."),
sp(.45,.6,.11,"Sheet music","The white pages open on the stand make the brightest patch in the picture and draw together the glances of the company. Light falls straight upon it."),
sp(.75,.22,.2,"Standing listeners","Bearded men lean in behind the instrument, each given a separate, thoughtful likeness without much interaction. Their faces are calm and attentive. All wear black."),
sp(.12,.25,.16,"Onlookers at the side","Further figures, one in a tall hat, stand at the edge, completing a sober frieze of dark clothes against a pale wall. Their collars make small flashes of white.")])

A('Q3212566','en:The Potato Harvest (Millet)',"""Under a heavy sky with a break of light, a man and woman work together to pour potatoes into a sack, while others dig in the brown field.
Jean-François Millet painted this in 1855. He had grown up doing hard farm work in Normandy, and he shows the peasants' labour with gravity and without sentiment. The solid figures against the wide earth give an everyday task a sense of dignity and endurance. It is in the Walters Art Museum in Baltimore. The colours are earthy and warm against the cool clouds.""",[
sp(.57,.45,.17,"The couple","Bent together over the sack, they move as one. Their faces are shadowed and hardly individual, so that they stand for all who work the land."),
sp(.18,.5,.14,"Diggers","Farther off, stooping figures turn the soil with forks, repeating the rhythm of toil across the field. Their backs are bowed low. They are small."),
sp(.4,.18,.28,"Stormy sky","Dark cloud and a shower move over the plain while a yellow light opens behind, a sign that the work must be finished quickly."),
sp(.87,.75,.13,"Filled sacks","Pale bulging sacks stand on the ground beside a cart, the measure of the day's effort and the food for the winter. They stand upright in a row.")])

A('Q3213794','en:Madonna of the Swallow',"""The Virgin and Child sit on an ornate throne between Saint Jerome in red and Saint Sebastian in armour, within a gilded frame with small scenes below.
Carlo Crivelli painted this around 1490 for a church in Matelica, in the Marches. It takes its popular name from the swallow perched near the top of the throne, a symbol of the Resurrection. The altarpiece keeps its original frame and predella. It is in the National Gallery, London. The gold and colour are exceptionally rich and well preserved.""",[
sp(.5,.37,.11,"Mother and Child","Richly dressed and set before a patterned cloth, they are painted with the fine, crisp line and ornament for which the artist is known."),
sp(.33,.5,.11,"Saint Jerome","In cardinal's red he holds a model church and book, while a small lion sits by his feet, his usual companion. He wears a broad red hat."),
sp(.67,.5,.11,"Saint Sebastian","Shown not as a bound martyr but as an elegant young soldier, he carries an arrow to recall how he suffered. His blond hair curls about his face."),
sp(.5,.85,.25,"Predella","A strip of small narrative scenes runs along the base, with tiny landscapes and buildings telling stories linked to the figures above. Each scene has its own small setting.")])

A('Q3223807','en:The Last Judgment (Fra Angelico, Florence)',"""Christ sits in glory among angels and saints, while below a row of open graves divides the joyful blessed from the damned being driven into hell.
Fra Angelico painted this around 1425 to 1431 for a Camaldolese monastery in Florence, and its unusual shape suggests that it crowned the seat of an officiating priest. The paradise garden with its ring of dancers is especially famous. It is in the Museum of San Marco. The bright colours and clear order make its meaning easy to read.""",[
sp(.45,.18,.1,"Christ the judge","Enthroned in a circle of angels, he lifts one hand and lowers the other, sending souls to one side or the other. Mary and the saints sit at his sides."),
sp(.48,.75,.09,"Empty tombs","A long line of open sepulchres recedes down the middle in bold perspective, showing that the dead have risen. Their lids lie scattered beside them."),
sp(.12,.7,.11,"The blessed","Angels in bright robes lead the saved in a dance through a flowering meadow towards a shining gate. Their wings are painted in bright colours."),
sp(.86,.65,.11,"The damned","Across the other side devils push the condemned into caverns of punishment, painted in dark and crowded compartments. Flames and serpents torment them. Some cover their faces.")])

A('Q3428040','en:Trivulzio Madonna',"""The Virgin and Child appear in an almond shaped glory of cherub heads, with four saints below and three singing angels at their feet.
Andrea Mantegna painted this in 1497 for the monastery of Santa Maria in Organo in Verona. Fruit trees frame the scene like a living arch, and the low viewpoint shows that it was meant to stand high above an altar. It is in the Castello Sforzesco in Milan. The colours are sombre and the forms strongly modelled. Fruit and leaves frame the top.""",[
sp(.5,.4,.13,"Virgin in glory","Seated on clouds among countless small winged heads, she holds the standing Child and looks down towards the worshipper. Her red dress and dark mantle stand out."),
sp(.14,.58,.13,"John the Baptist","Seen from below in a rose cloak, he turns and points upward, linking the earthly viewer with the vision. He holds a slender cross."),
sp(.83,.58,.13,"Saint Jerome","The old scholar with a long white beard holds a model of a church and stands as firm as a statue. His red robe falls in deep folds."),
sp(.5,.88,.14,"Singing angels","Only heads and shoulders of the little choir appear at the lower edge, with an organ, a play on the name of the church.")])

A('Q3558043','en:Perseus Freeing Andromeda (Piero di Cosimo)',"""A young hero stands on the back of a great sea monster and raises his sword, while crowds on the shore despair on one side and rejoice on the other.
Piero di Cosimo painted this around 1510. The story comes from Ovid: Andromeda has been chained as a sacrifice, and Perseus, flying in on winged sandals, saves her. He appears more than once, a device that tells successive moments in one view. It is in the Uffizi. The colours are bright and the story is full of fantasy.""",[
sp(.47,.45,.16,"The monster","With curling tail, tusks and scaly body, the creature is one of the most inventive beasts of the age, half comical and half terrible."),
sp(.8,.15,.12,"Perseus in flight","High in the sky the hero approaches through the air, the first moment of the tale shown before the fight itself. A red cloak flutters behind him."),
sp(.22,.4,.1,"Andromeda","Bound to a tree trunk, she shrinks away from the beast, her fate still undecided in this part of the scene. Her pale figure stands out against the rocks."),
sp(.85,.75,.16,"Celebration","On the near shore people raise their arms and make music with fanciful instruments, as fear turns to joy. Bright robes crowd together. Flags wave.")])

A('Q3656034','en:Portrait of a Young Man (Giorgione, Budapest)',"""A young man with smooth shoulder length hair lays one hand on his breast and looks past us with a pensive, distant air, behind a stone ledge.
The portrait dates from about 1508 to 1510 and is attributed to Giorgione, though some have given it to Giovanni Cariani, who worked with him. Small emblems and objects on the parapet seem to carry a private meaning that has never been fully explained. It is in Budapest. The colours are restrained and the light is very soft.""",[
sp(.47,.27,.14,"Melancholy face","Heavy lidded eyes turned aside and a closed mouth give an air of reverie, the quality most often linked with Giorgione's circle. His brown hair is parted in the middle."),
sp(.42,.57,.11,"Hand on the heart","The spread fingers against the dark coat suggest sincerity or love sickness, a gesture that asks the viewer to guess at a story. The fingers are long and delicate."),
sp(.5,.92,.2,"Emblems on the ledge","A round medallion with a head and other small things rest on the parapet, clues to the identity or thoughts of the sitter. The ledge separates him from us."),
sp(.45,.75,.22,"Black dress","The dark garment with its narrow white edge forms a broad simple shape that sets off face and hand. The sleeves fall in soft folds.")])

A('Q3698182','en:Crucifixion (Bramantino)',"""Christ hangs on a high cross between the two thieves, with an angel and a devil kneeling on clouds beside him and mourners gathered below before a city.
Bramantino painted this large canvas between about 1503 and 1511. The strict symmetry, the clear architecture and the sun and moon in the sky give the event a solemn, ritual quality quite unlike the crowded scenes of earlier painters. It is in the Brera in Milan. The colours are cool and clear, and the mood very still.""",[
sp(.5,.22,.14,"The crucified Christ","Upright and almost calm, the body is placed exactly on the central axis, around which every other part is arranged. A white cloth winds around the hips."),
sp(.29,.22,.12,"Angel","A figure in red kneels on a cloud on the side of the repentant thief, standing for salvation. He holds his hands together in prayer."),
sp(.71,.22,.12,"Devil","Opposite, a dark winged creature kneels in the same pose beside the unrepentant thief, its counterpart and opponent. His wings are dark and pointed."),
sp(.22,.75,.16,"Mourners","The Virgin swoons among women and saints in heavy robes of ochre and red, their still forms like carved figures. Their heads are bowed in sorrow.")])

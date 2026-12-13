import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q2448065','en:Christ Among the Doctors (Dürer)',"""A fair haired boy counts off points on his fingers while old scholars crowd tightly around him, holding their books and leaning close.
Albrecht Dürer painted this in 1506 during his stay in Venice, and an inscription says it was the work of five days, done while he was busy with a large altarpiece. The story comes from the Gospel of Luke: the twelve year old Jesus is found in the temple disputing with the teachers. There is no room or architecture, only heads, hands and books. It is in the Thyssen-Bornemisza Museum in Madrid.""",[
sp(.45,.25,.14,"The young Christ","With lowered eyes and a calm, smooth face framed by long hair, the boy reasons patiently. His youth and gentleness stand in the sharpest possible contrast to the faces pressing in on either side."),
sp(.47,.47,.13,"The hands","At the very centre the knotted fingers of an old man meet the slender ones of the child. This play of gestures shows the argument itself, point by point, without any need for words."),
sp(.67,.2,.14,"The grimacing scholar","A toothless profile in a white cap thrusts close to the boy. Dürer's Italian journey may have acquainted him with studies of exaggerated heads, which this figure seems to reflect."),
sp(.22,.82,.18,"Closed and open books","The scholars clutch heavy volumes or search through their pages. Their learning is shown as something held in the hand, while the child needs no book at all.")])

A('Q3402890','en:The Scapegoat (painting)',"""A shaggy white goat with a red cloth on its horns stands exhausted on a salt crusted shore, with violet mountains glowing across the water.
William Holman Hunt painted this between 1854 and 1856, beginning it beside the Dead Sea itself. The Book of Leviticus describes how, on the Day of Atonement, a goat carrying the sins of the community was driven into the wilderness. Hunt saw it as a forerunner of Christ. The landscape is painted with minute fidelity. It is in the Lady Lever Art Gallery.""",[
sp(.38,.38,.13,"The goat","With head lowered and eyes half closed, the animal seems near the end of its strength. The painter gives it such particular life that its suffering is hard to look away from."),
sp(.3,.32,.08,"Red fillet","The scarlet band around the horns marks the sins laid upon the creature. Ancient tradition held that it would turn white if the people were forgiven."),
sp(.5,.18,.25,"Mountains of Moab","The far range is lit in strong purple and rose by the low sun. Hunt painted what he saw, and the vivid colour startled those who had never been there."),
sp(.75,.82,.2,"Salt shore","Cracked mud, white deposits and bones of dead animals surround the goat. The barren ground conveys a place where nothing can live for long.")])

A('Q3228069','en:The Bolt (Fragonard)',"""In a dim bedroom a young man holds a woman close and reaches up with one hand to push home the bolt on the door.
Jean-Honoré Fragonard painted this around 1777, and it has become one of his most famous works. A shaft of light falls on the couple while the rest of the room stays in shadow. The meaning has long been argued over: some see two lovers, others a man forcing himself on a woman who resists. The canvas is in the Louvre.""",[
sp(.8,.22,.1,"The bolt","His outstretched fingers touch the metal catch at the top of the door. This single action, about to shut out the world, gives the picture its name and its tension."),
sp(.68,.5,.14,"The couple","She arches away with her face turned and one hand pushing at his chin, while his arm encircles her waist. The gestures leave the question of consent troublingly open."),
sp(.2,.25,.2,"Red curtain","A great swag of crimson drapery hangs over the bed and fills much of the canvas. Its heavy folds add a theatrical, charged atmosphere to the whole scene."),
sp(.45,.68,.2,"Disordered bed","Rumpled sheets and pillows spread across the lower part in golden light. An apple and fallen flowers have often been read as hints of temptation and lost innocence.")])

A('Q3825327',"en:Blind Man's Bluff (Goya)","""A ring of elegantly dressed young people holds hands around a blindfolded player, who reaches out with a long spoon, beside a river with blue hills.
Francisco Goya painted this in 1788 as a design for a tapestry for the royal palaces. Such cartoons showed amusements that would cheer a private room. The clear colours and simple shapes suited the weavers, and the game gave the painter a circle of figures in lively motion. It is in the Prado. The whole scene is bright, open and full of easy movement.""",[
sp(.64,.55,.11,"The blindfolded player","Crouching slightly with his eyes covered, he stretches out a wooden spoon to touch one of the dancers. The others sway away from him, laughing."),
sp(.32,.55,.16,"Fashionable dress","Some wear the smart French style and others the Spanish costume then popular among the upper classes, with sashes, hair nets and ribbons. The hats and sashes add bright accents."),
sp(.75,.62,.12,"Ducking figure","One player bends low to escape the reach of the spoon, a sudden diagonal that breaks the even ring and gives the game its sense of danger."),
sp(.5,.25,.3,"Open sky","A wide, pale sky with soft clouds fills the upper half. The light, airy background keeps the colourful figures crisp, as a tapestry design required.")])

A('Q3885854','en:The Birth of the Milky Way (Rubens)',"""A goddess leans from her golden chariot as milk spurts from her breast into the night sky, while an infant reaches from her lap and a bearded god looks on.
Peter Paul Rubens painted this between 1636 and 1638 for Philip the Fourth's hunting lodge. In the myth the infant Hercules was put to the breast of Juno so that he might share in immortality, and the spilt milk became the Milky Way. It is in the Prado. The pale bodies shine against the night.""",[
sp(.47,.3,.14,"Juno","Haloed in light and resting on clouds, the queen of the gods is painted with warm, ample flesh. Her face has been linked with the painter's young wife, Helena Fourment."),
sp(.56,.5,.12,"The stream of stars","From the breast a fine spray rises and breaks into small points of light. This is the moment of creation that the whole picture exists to explain."),
sp(.12,.42,.14,"Jupiter","Half seen beside the chariot with his eagle, the father of the gods watches the result of his scheme to make his mortal born son divine."),
sp(.65,.15,.22,"Peacocks","Two dark birds draw the chariot through the heavens. The peacock was sacred to Juno, and they identify her beyond any doubt. Their necks curve gracefully against the deep blue.")])

A('Q3898507','en:The Garden of Eden with the Fall of Man',"""A man and a woman stand by a tree in a lush paradise filled with every kind of animal and bird, as she reaches for fruit.
Two friends made this together around 1615: Peter Paul Rubens painted the figures and Jan Brueghel the Elder the plants and animals, and both signed it. It shows the moment just before Adam and Eve eat from the forbidden tree, while the creatures still live at peace. It is in the Mauritshuis in The Hague. The detail repays very long and close looking.""",[
sp(.33,.45,.13,"Eve","She takes the fruit with one hand and offers another to her companion. Above her the serpent coils in the branches, completing the chain of temptation."),
sp(.17,.6,.14,"Adam","Seated and leaning forward, he holds out his hand to receive. His ruddy, muscular body is painted in the broad manner typical of Rubens."),
sp(.82,.65,.18,"Big cats and other beasts","Lions, leopards and other animals rest or play harmlessly together. Many were studied from life in the menagerie at Brussels. Their calm together marks the harmony that is about to be lost."),
sp(.55,.2,.22,"Trees full of birds","Parrots, peacocks and many more perch among dense leaves. Brueghel's tiny, precise touch allows each species to be picked out. The canopy frames the figures and leads the eye back into depth.")])

A('Q3937568','en:Portrait of Hieronymus Holzschuher',"""An elderly man with flowing white hair and beard turns a sharp sideways gaze on the viewer, wrapped in a brown fur collar against a pale green ground.
Albrecht Dürer painted this in Nuremberg in 1526, late in his life. The inscription names the sitter, a friend of the painter and a city councillor, and gives his age as fifty seven. Every hair is drawn separately, yet the whole has great energy. It is in the Gemäldegalerie in Berlin. The effect is vivid and full of life.""",[
sp(.45,.34,.17,"Piercing eyes","He looks out from the corner of his eyes with an intense, challenging stare. Tiny reflections of a window can often be found in eyes that the painter rendered so closely."),
sp(.47,.58,.18,"White beard","Fine individual strands curl over the fur, painted with a very thin brush. This astonishing skill with hair was famous among the painter's contemporaries."),
sp(.45,.82,.22,"Fur collar","The thick brown pelt fills the lower part with a warm, soft texture, a mark of the sitter's standing among the leading citizens. The fur is painted stroke by stroke."),
sp(.2,.07,.12,"Inscription","Lettering in the upper corner records the name, the year and his age, preserving his identity alongside his likeness. The same corner bears the painter's monogram.")])

A('Q4528214','en:Study of a Nude',"""An unclothed woman sits on the edge of an unmade bed, bent over her sewing, with a mandolin hanging on the wall behind.
Paul Gauguin painted this in Paris around 1880, when he still worked in a bank and painted in his spare time, exhibiting with the Impressionists. The unflattering honesty of the body, with no story to excuse it, impressed the critic Huysmans, who praised its truth. It is in the Ny Carlsberg Glyptotek in Copenhagen. The handling is bold for its time. The room is plain.""",[
sp(.38,.22,.14,"Bent head","With dark cropped hair and eyes on her needle, she is completely absorbed. She shows no awareness of being looked at and makes no attempt to pose."),
sp(.2,.42,.12,"Sewing hands","Her fingers work a piece of white cloth, an ordinary household task that had rarely been joined with the nude in painting. The white fabric falls across her lap and the bed."),
sp(.8,.3,.12,"Mandolin","The rounded instrument hangs on the wall beside a patterned textile. These objects add shapes and colour to the plain interior. It hangs beside her as a quiet note of music."),
sp(.45,.7,.22,"The body","Folds, weight and uneven tones are recorded in small, varied strokes of green, pink and blue, without any smoothing towards an ideal. The result is honest and modern.")])

A('Q6025697','en:Boys Playing Soldiers',"""Two boys with toy muskets stand on a stone step while others crouch below them, under a tree against a bright sky.
Francisco Goya painted this in 1778 to 1779 as a design for a tapestry intended for the bedroom of the Prince and Princess of Asturias in the palace of El Pardo. Children at play were a popular subject for such decorations. The tall shape was made to fit its space on the wall. It is in the Prado. The mood is playful and sunny throughout the scene.""",[
sp(.45,.55,.14,"The little grenadier","Standing upright in a tall cap, with a gun on his shoulder, the boy takes his part with great seriousness and looks out at us."),
sp(.22,.82,.12,"Seated companion","A child below holds a small object and watches, playing a humbler role in the game, perhaps as the drummer or bell ringer. He is half hidden by the step below."),
sp(.76,.75,.11,"Boy in red cap","At the other side another youngster turns up his face towards the marching pair, completing the pyramid of figures. His face is rosy and bright in the light."),
sp(.5,.15,.25,"Tree and sky","Spreading leafy branches against pale blue fill the top of the tall format and give the game an open air setting. The clear sky makes the figures stand out crisply.")])

A('Q6106760','en:Portrait of Jorge Manuel Theotocópuli',"""A young man in black with a wide white ruff holds a brush and a palette and looks directly out from a dark background.
El Greco painted this portrait of his son around 1600 in Toledo. Jorge Manuel worked closely with his father and became his chief assistant, later carrying on the workshop. To show a painter so elegantly dressed, holding his tools, asserts that painting was a noble profession. The canvas is in the Museum of Fine Arts in Seville. The restrained colours keep attention on face and hands.""",[
sp(.5,.28,.14,"The face","Dark eyes, a trim beard and moustache and a composed expression present a cultivated young man, observed with a father's close attention. It is one of the painter's most engaging portraits."),
sp(.5,.4,.2,"White ruff","The great pleated collar is dashed in with quick, confident strokes. It forms a brilliant ring of light that separates head from body. Its folds are painted in pure white."),
sp(.22,.58,.13,"Fine brush","He holds the brush lightly between his fingers, more as a sign of his art than as if at work. The gesture is elegant and refined."),
sp(.52,.9,.18,"Palette","The wooden board with its blobs of colour and spare brushes rests against his dark sleeve, the clearest mark of his trade. The colours match those used on the face.")])

A('Q7712851','en:The Age of Innocence (painting)',"""A little girl in a pale dress sits on the ground in profile, her hands pressed to her chest and her bare feet showing, under a tree.
Joshua Reynolds painted this around 1785 to 1788. It is a study of childhood rather than a commissioned likeness, and who posed for it is not certain; a great niece of the painter is one suggestion. The image was copied countless times and became very popular. It is in the Tate. Its mood is one of calm innocence and softness.""",[
sp(.53,.32,.14,"Profile","With a ribbon in her hair and eyes fixed on something beyond the frame, the child seems lost in quiet attention, unaware of the painter."),
sp(.55,.55,.11,"Folded hands","Her small fingers are clasped against her dress in a natural gesture that gives the picture much of its gentle charm. Her shoulders are turned slightly away."),
sp(.45,.78,.22,"Cream dress","Loosely brushed folds spread around her on the grass, soft and warm against the darker ground and foliage. Her bare toes peep out below the hem."),
sp(.75,.6,.2,"Evening landscape","Low trees and a cloudy sky stretch away behind her, painted thinly and broadly so that nothing competes with the figure. Autumn colours warm the distance.")])

A('Q17466708','en:God Speed (painting)',"""On a flight of steps under a castle gateway a fair haired lady ties a red scarf round the arm of a mounted knight in armour.
Edmund Blair Leighton painted this in 1900. It shows an imagined medieval farewell: the knight is leaving for war, and the sash is her token wishing him well and hoping for his return. Such scenes of chivalry were much loved in Britain at the time. The picture is in a private collection. The colours are rich and the detail is very fine.""",[
sp(.47,.45,.14,"The lady","In a long pale gown she leans from the step, intent on fastening the knot. Her bowed head hides her feelings while showing her care."),
sp(.77,.45,.14,"The knight","Helmeted and clad in mail with a red surcoat, he looks down at her from the saddle, already on the point of riding away."),
sp(.62,.78,.14,"Stone beast","A carved creature crouches at the end of the balustrade. Such details give the imagined castle weight and age. It is weathered and finely carved."),
sp(.45,.12,.2,"Archway and banners","Beyond the gate other riders and pennants can be seen departing, so that this private moment is set within a larger setting out. Flags and lances show the company moving off.")])

A('Q18209192','en:Man Proposes, God Disposes',"""Two polar bears tear at the wreckage of an expedition among jagged blue ice, one pulling at a red flag and the other gnawing bones.
Edwin Landseer painted this in 1864. It was inspired by the loss of Sir John Franklin's Arctic expedition, which vanished after 1845, and by the searches that followed. It offered a grim view of human ambition that distressed some viewers. It is at Royal Holloway, University of London, where stories have grown up around it. The scene is bleak and violent.""",[
sp(.22,.55,.14,"Bear with the flag","The animal drags a red ensign from the debris. The national colours, so often a sign of conquest, have become mere rags. Its thick pale fur contrasts with the red cloth."),
sp(.8,.75,.13,"Bear with bones","Head raised and jaws closed on a rib, the second bear shows what has happened to the men without any need to depict them."),
sp(.57,.55,.18,"Broken mast","A splintered spar and tangled rigging lie across the centre, all that remains of the ship that set out so confidently. A telescope and other relics lie nearby."),
sp(.5,.2,.28,"Walls of ice","Sharp blue and green blocks tower behind under a cold sky, an indifferent setting that has crushed the whole enterprise. Their cold colour makes the red flag all the sharper.")])

A('Q18344787','en:Lady Agnew of Lochnaw',"""A young woman in a white dress with a lilac sash sits back in a flowered chair and looks at the viewer with a level, relaxed gaze.
John Singer Sargent painted this in 1892. The sitter was Gertrude Agnew, wife of a Scottish baronet, who commissioned the portrait. When it was shown at the Royal Academy it greatly advanced the painter's reputation in Britain. The fluid brushwork appears effortless. It belongs to the National Galleries of Scotland. The pale colours and direct pose gave it a strikingly modern air.""",[
sp(.52,.2,.14,"Her gaze","Head slightly lowered and one brow a little raised, she meets the eye with a poise that is both languid and alert. She seems wholly at ease."),
sp(.42,.62,.2,"Lilac sash","A broad band of silk at the waist, with trailing ends, supplies the main colour and is painted in long, liquid strokes. It is tied loosely and falls across her lap."),
sp(.27,.35,.17,"Flowered chair","The pale upholstery of the French armchair frames her shoulders. Its pattern is suggested with loose dabs that never distract. One arm rests lightly along its side."),
sp(.82,.35,.17,"Blue silk hanging","A Chinese textile behind her gives a cool ground that makes the whites and lilacs seem to glow. It is painted with great freedom.")])

A('Q283665','en:The Choice of Hercules (Carracci)',"""A young hero sits resting on his club between two standing women, one pointing up a rocky path and the other turning towards pleasant pastimes.
Annibale Carracci painted this in 1596 for the ceiling of a study belonging to Cardinal Odoardo Farnese in Rome. The ancient fable tells how Hercules, at the start of manhood, had to choose between Virtue, with her hard road, and Vice, with her easy delights. It is in the Capodimonte museum in Naples. The design is clear, balanced and grand in manner.""",[
sp(.5,.47,.14,"Hercules","Muscular and thoughtful, he looks out with a sidelong glance, not yet having moved. The whole drama lies in the decision he is weighing."),
sp(.25,.35,.15,"Virtue","Soberly draped in red and blue, she points firmly to the steep way that leads up to fame and a winged horse. Her drapery is rich and dignified."),
sp(.78,.45,.15,"Vice","Seen partly from behind in thin, light clothing, she gestures towards the objects of pleasure and invites him to stay. Masks and playing cards lie near her feet."),
sp(.1,.88,.14,"The poet","A crowned old man reclines at the corner with a book, ready to sing the hero's deeds if he chooses the path of effort.")])

A('Q617629','en:Doña María de Aragón Altarpiece',"""A slender, radiant Christ rises with a white banner above a tumult of soldiers who reel, fall and throw up their arms.
El Greco painted this around 1597 to 1600. It is generally linked with the altarpiece he made for the college of Doña María de Aragón in Madrid, which was later taken apart. The tomb and landscape are left out, so that bodies and light fill the tall narrow canvas. It is in the Prado. The effect is one of violent upward movement. Colour is vivid.""",[
sp(.5,.14,.12,"The risen Christ","Calm and weightless, with a red cloak streaming behind, he ascends as though lifted by his own light, in contrast with the chaos below."),
sp(.7,.1,.1,"White banner","The flag on its long staff is the traditional sign of victory over death, catching the same brilliance as the body. It flutters upward with him."),
sp(.5,.78,.18,"Fallen soldier","A man in yellow tumbles backwards with legs in the air at the very front, seeming about to fall out of the picture. Other guards sprawl and twist beside him."),
sp(.4,.5,.2,"Raised arms","Elongated figures stretch upward in awe or alarm, their limbs carrying the eye in flickering lines towards the figure above. The bodies form a twisting, flame like column.")])

A('Q926809','en:Portrait of the Marchioness of Santa Cruz',"""A young woman in a white gown reclines on a crimson couch, crowned with leaves and resting a lyre shaped guitar beside her.
Francisco Goya painted this in 1805. The sitter belonged to a cultivated family that were friends of the artist, and she is presented as a muse of lyric poetry. The painting was taken out of Spain illegally in the 1980s, and after years of effort the state recovered it. It is in the Prado. The pose is relaxed, graceful and very assured.""",[
sp(.2,.3,.11,"Garland","A wreath of vine leaves and flowers in her hair links her with the muses of antiquity and the arts of song. The leaves frame her dark curls and pale face."),
sp(.45,.55,.22,"White gown","The high waisted dress in the French neoclassical style flows along the couch, painted with shimmering, loose touches. Her small slippers peep from beneath the hem."),
sp(.57,.22,.14,"Lyre guitar","The instrument with curved arms is held upright by one hand. Its frame echoes an ancient lyre, fitting the poetic theme. She rests one arm along its curved frame."),
sp(.3,.8,.22,"Crimson velvet","Deep red cushions and drapery spread beneath her and behind, setting off the pale figure with great richness. The warm colour heightens the whiteness of her dress.")])

A('Q1091213','en:Corpse of Christ (Carracci)',"""The dead body of Christ lies on a stone slab, seen from the feet in steep foreshortening, with nails, pincers and a crown of thorns beside it.
Annibale Carracci painted this around 1583 to 1585, early in his career. It is clearly a response to the famous Dead Christ of Andrea Mantegna, but the flesh here is soft and the blood vivid, studied from nature rather than carved like stone. It is in the Staatsgalerie in Stuttgart. The sombre colours make the scene still more solemn and grave.""",[
sp(.45,.8,.18,"The soles of the feet","Thrust towards the viewer and pierced, the feet are the first thing seen. Their nearness makes the death seem physical and immediate. The blood runs in thin, dark lines across the skin."),
sp(.76,.17,.14,"The head","Tipped back with closed eyes and open mouth, the face is seen at an awkward, unidealised angle that heightens the sense of real death."),
sp(.83,.88,.12,"Crown of thorns","The woven circlet lies on the slab at the corner, taken from the head and set down as a relic of the suffering. Its spines are sharp and tangled."),
sp(.14,.88,.12,"Nails and pincers","The iron tools used to take the body from the cross are laid out plainly, like an inventory of the Passion. They lie close to the viewer at the front edge.")])

A('Q1989202','en:St. Jerome in His Study (Dürer)',"""An old man with a very long beard leans his head on his hand and points with one finger to a skull, while looking out at us.
Albrecht Dürer painted this in March 1521 during his journey to the Netherlands, using an aged local man as his model. Saint Jerome, the translator of the Bible, is usually shown reading or writing; here he has paused to meditate on death and asks the viewer to do the same. It is in the museum of ancient art in Lisbon.""",[
sp(.48,.28,.17,"Questioning face","With wrinkled brow and tired eyes he gazes straight out, his head resting on his hand in the traditional pose of melancholy thought. The red of his gown warms the face."),
sp(.5,.62,.2,"The long beard","Every lock is traced with fine, flowing lines that catch the light, a display of the painter's skill as a draughtsman. It flows down over his chest to the table."),
sp(.73,.9,.13,"Finger on the skull","His forefinger touches the bare bone, the central message of the panel: all who look will come to this. The bare bone is pale against the dark wood."),
sp(.22,.92,.14,"Open book","Pages lie open on a stand at the lower corner, a reminder of the scholar's long labour over the sacred texts. A crucifix hangs on the wall behind.")])

A('Q2273901',"en:Joseph's Tunic","""Young men hold up a stained white garment before an old man, who starts back in his chair with arms thrown wide.
Diego Velázquez painted this in 1630, during or just after his first journey to Italy. The story is from Genesis: Joseph's jealous brothers have sold him and now deceive their father Jacob by showing him the coat dipped in animal blood. The solid bodies and clear space show what the painter had studied in Rome. It is in the Escorial. The gestures tell the story clearly.""",[
sp(.82,.35,.14,"Jacob","Half rising with a cry, the father believes his favourite son has been torn apart. His gesture of grief is direct and unrestrained. His white hair and beard make him look frail."),
sp(.38,.55,.12,"The bloodied coat","The garment is held out towards the old man as false proof. It is the pivot between the liars and the one deceived. Its pale stained cloth catches the light."),
sp(.15,.45,.17,"Brothers","Bare backed and posed like studies from the studio, they act their sorrow with varying conviction, one hiding his face. The open window behind shows a cool landscape."),
sp(.72,.87,.11,"Barking dog","A small dog on the carpet yaps at the brothers, as though it alone senses that they are not telling the truth. The patterned carpet leads the eye into depth.")])

A('Q2698149','en:Belisarius Begging for Alms',"""An old blind man sits by great columns with a child who holds out a helmet, a woman drops in a coin, and a soldier throws up his hands in shock.
Jacques-Louis David painted this large canvas in 1781, soon after returning from Rome. Belisarius was the general who won great victories for the emperor Justinian; a popular legend told that he ended blind and begging. The clear gestures and severe setting announced a new style. It is in Lille. The colours are restrained and the light is clear and steady.""",[
sp(.78,.55,.12,"Belisarius","Seated with sightless eyes, he stretches out his hand. Dignity remains in his bearing, which makes the fall from greatness more affecting. His bare feet rest on the paving stones."),
sp(.62,.65,.11,"Child with the helmet","The boy holds up the general's own helmet to receive coins, a bitter use for the sign of former glory. The child looks up at the woman who gives."),
sp(.4,.55,.13,"Charitable woman","Bending forward with a veil over her head, she places money in the helmet with quiet compassion. Her long robe falls in heavy, simple folds."),
sp(.15,.45,.14,"Astonished soldier","A man who once served under him recognises his old commander and recoils, giving the viewer the measure of the shock. His red cloak and crested helmet mark him as a soldier.")])

A('Q2842584','en:Saint Peter and Saint Paul (El Greco)',"""Two apostles stand side by side, an old white haired man in ochre and a darker one in red and green holding a sword.
El Greco painted this between about 1590 and 1600. Peter and Paul were often paired as the two pillars of the Church, who by tradition differed in temperament and sometimes in opinion. Their hands cross in a silent conversation. The long fingers and restless colour are typical of the painter's mature style. It is in Barcelona. The two heads are studies in contrasting character.""",[
sp(.3,.2,.14,"Saint Peter","With white curls and beard and a mild, inclined head, he looks outward. His yellow brown cloak gives him a quiet, earthy presence. His hand is held out gently."),
sp(.66,.22,.14,"Saint Paul","Bald fronted with a dark beard and a direct gaze, he stands more upright and forceful, as befits the great preacher. His red and green robes glow against the grey sky."),
sp(.84,.42,.12,"The sword","The long blade recalls the manner of Paul's martyrdom and is the attribute by which he is most often known. He holds it upright with a firm grip."),
sp(.45,.6,.16,"Crossing hands","The fingers of the two men almost meet in the middle of the canvas, suggesting agreement reached through discussion. They meet just above the lower edge of the robes.")])

A('Q3078569','en:Dormition of the Virgin (El Greco)',"""The Virgin lies on a bier surrounded by apostles, while Christ bends over her and above her she appears again enthroned among angels.
El Greco painted this small panel on Crete before about 1567, while still trained in the tradition of icon painting. His signature on the base of the central candlestick was found only in 1983, and the discovery led to other attributions. It joins Byzantine arrangement with Italian touches. It is in a church on the island of Syros. The gold ground makes the whole scene glow.""",[
sp(.52,.68,.13,"Christ and the soul","The Son leans tenderly over his mother to receive her soul. This is the traditional centre of the Orthodox image of her falling asleep."),
sp(.5,.88,.14,"Candlesticks","Tall stands rise before the bier, and on the base of one the young painter wrote his name. The flames are painted with small bright strokes."),
sp(.53,.3,.17,"Heavenly glory","Above, in a burst of gold, the Virgin is carried up and received by angels, showing what follows her death. Around her the ranks of angels form a circle."),
sp(.15,.7,.18,"Mourning apostles","Gathered at both sides with censers, books and gestures of grief, they are painted with more movement than older icons allowed. Several bend low over the bier.")])

A('Q3210257','en:Bardi Altarpiece',"""The Virgin sits enthroned with the Child before a dense screen of leaves, with John the Baptist on one side and John the Evangelist on the other.
Sandro Botticelli painted this in the 1480s for the family chapel of Agnolo Bardi, a rich Florentine banker, in the church of Santo Spirito. Woven niches of foliage, vases of flowers and scrolls bearing biblical texts give the altarpiece a wealth of symbols. It is in the Gemäldegalerie in Berlin. Every leaf and flower is drawn with patient precision and care.""",[
sp(.5,.35,.14,"Mother and Child","Mary offers her breast or gathers her mantle with a pensive face, while the infant reaches towards her from her knee. A stone throne raises her above the saints."),
sp(.13,.55,.14,"John the Baptist","Lean, in a hair shirt and red cloak, he points towards the Child, the role he always plays as forerunner. He holds a slender cross of reeds."),
sp(.84,.5,.14,"John the Evangelist","An old man with a flowing white beard holds a book and pen, absorbed in the words he is to write. His red robe falls in deep folds to the ground."),
sp(.5,.12,.3,"Leafy niches","Palms, cypress and olive are plaited into arches behind the figures, plants with old associations with the Virgin's virtues. Vases of olive and lilies add further emblems.")])

A('Q3210835','en:The Death of Leonardo da Vinci (Ingres)',"""A king bends over a great curtained bed and supports the head of a dying old man, as courtiers look on with grief.
Jean-Auguste-Dominique Ingres painted this in 1818. It follows the story, told by Vasari but not borne out by the records, that Leonardo died in the arms of Francis the First of France on 2 May 1519. It was meant to show the honour that a great monarch paid to genius. It is in the Petit Palais in Paris. The warm reds dominate the whole room.""",[
sp(.32,.45,.14,"King and painter","Francis presses close and cradles the white bearded head, their faces almost touching, a gesture of personal affection rather than ceremony. His rich costume gleams in the warm light."),
sp(.22,.45,.1,"Leonardo","Pale against the pillows with closed eyes and long beard, the artist is given the look of a sage at his last breath. His white beard spills over the bedding."),
sp(.8,.65,.12,"Child in gold","A young member of the court in a bright costume stands near a red clad cardinal and watches the solemn scene. The bright yellow satin catches the eye."),
sp(.5,.15,.28,"Red canopy","Sweeping crimson curtains frame the bed like a stage and give the intimate death a royal magnificence. The chair and table below stand in rich detail.")])

A('Q3713947','en:Female Nude (Renoir)',"""A dark haired woman sits undressed on a heap of white cloth and looks over at the viewer, her hands round her knee.
Pierre-Auguste Renoir painted this in 1876, in the years of the first Impressionist exhibitions. The model was called Anna. The picture has also been known as After Bathing and as The Pearl, for the soft glow of the skin. The background is brushed so freely that it can hardly be identified. It is in the Pushkin Museum in Moscow. Soft edges merge figure and setting.""",[
sp(.45,.2,.14,"Her face","Large dark eyes, red lips and hair loosely pinned up give a calm, open expression. An earring adds a small point of light. Her cheeks are faintly flushed."),
sp(.55,.55,.22,"Pearly skin","Touches of pink, blue and green are blended so that the flesh seems to reflect the colours around it, the quality that suggested a pearl."),
sp(.72,.82,.18,"White drapery","Heaped linen and clothing beneath her are painted in thick, rapid strokes that contrast with the smoother figure. The brushwork here is especially free."),
sp(.15,.25,.2,"Loose background","Blue and green dabs suggest fabrics or water without defining them, letting the figure stand in an atmosphere of pure colour. The effect is fresh and luminous.")])

A('Q3825140','en:The Hippopotamus and Crocodile Hunt',"""Horsemen with spears and swords close on a roaring hippopotamus and a crocodile, while fallen men lie beneath the struggling beasts.
Peter Paul Rubens painted this around 1615 to 1616, one of four hunting scenes made to decorate the palace of Schleissheim in Bavaria. The set was carried off in the Napoleonic wars, and only this one returned to Munich. The composition spins around the central animal. It is in the Bavarian state collections. The violence and energy of the scene are overwhelming to see.""",[
sp(.48,.5,.14,"Hippopotamus","With jaws gaping, the great animal turns at bay. It is painted with a ferocity that owes more to imagination than to close knowledge."),
sp(.42,.82,.16,"Crocodile","The scaly reptile twists in the foreground beneath the hunters' feet, its tail curling and its teeth bared. It snaps at the man nearest to it."),
sp(.7,.2,.2,"Rearing horses","White and dappled mounts rear above the fray with flying manes, adding height and furious movement to the design. The riders lunge with long spears from above."),
sp(.72,.85,.18,"Fallen hunter","A man lies face down or struggles on the ground, a reminder that the outcome of the fight is by no means certain. His pale cloth and bare back catch the light.")])

A('Q3929322','en:Girl in a Wood',"""A small figure in a white dress stands among the thick trunks of a wood, on a floor of brown leaves and earth.
Vincent van Gogh painted this in August 1882, near the start of his life as a painter, while living in The Hague. He wrote to his brother about how much he enjoyed the work and about the challenge of rendering the deep tones of the ground and the light on the trunks. It is in the Kröller-Müller Museum. The colours are earthy and subdued.""",[
sp(.39,.3,.1,"The girl","Her pale dress and touch of red make the one bright accent. She rests a hand near a trunk, very small among the trees."),
sp(.72,.35,.18,"Old trunks","Massive beeches or oaks with spreading roots are built up in vigorous strokes, their bark catching a dim light. Their trunks rise out of sight."),
sp(.3,.8,.25,"Forest floor","Reddish brown leaves and dark soil are laid on thickly, often with marks that follow the slope of the ground. A few green plants push through the leaves."),
sp(.12,.2,.15,"Shadowed wood","Behind the foreground the trees merge into deep browns and greens, giving an enclosed and autumnal feeling. Little sky can be seen above. It is very still.")])

A('Q3947309','en:Saint Jerome in the Wilderness (Dürer)',"""A half naked old man kneels in a rocky landscape, holding a book and a stone, with a lion lying behind him.
Albrecht Dürer painted this very small panel around 1496, after his first visit to Italy. Saint Jerome withdrew to the desert to do penance, striking his breast with a stone; the lion became his companion after he drew a thorn from its paw. The back of the panel shows a fiery heavenly body. It is in the National Gallery, London. It is painted with the delicacy of a miniature.""",[
sp(.47,.45,.14,"The penitent","With eyes raised and beard flowing, the saint prepares to beat his chest. His lean body is drawn with a sharp attention to sinew and skin."),
sp(.8,.62,.14,"The lion","The tawny animal rests quietly at his back. Its somewhat fanciful features suggest that the painter had seen few real ones. Its mane is painted with fine strokes."),
sp(.2,.88,.14,"Cardinal's robe","The red garment and broad hat are cast aside on the ground, signs of rank that he has given up. The hat lies flat with its cords around it."),
sp(.5,.15,.28,"Dramatic sky","Banks of blue and golden cloud over jagged rocks show an early and vivid interest in landscape and weather. The clouds are lit from below.")])

A('Q4445300','en:The Judgement of Cambyses (David)',"""In two panels a corrupt judge is seized in his seat before a king, and then stretched on a table and flayed while officials watch.
Gerard David finished this in 1498 for the town hall of Bruges. The story from Herodotus tells how the Persian king Cambyses punished the judge Sisamnes for taking a bribe. It was meant as a stern warning to the city's own magistrates. The calm manner makes the horror harder to bear. It is in the Groeningemuseum. Rich robes and marble details fill both scenes.""",[
sp(.3,.45,.11,"The arrest","Seated under a canopy, the judge turns pale as he is taken by the arm, while the king counts off his offences on his fingers."),
sp(.73,.62,.16,"The punishment","Bound to a table, the condemned man suffers as executioners work with knives. The painter records it with unflinching, clinical care. The skin of one leg is being drawn away."),
sp(.83,.35,.14,"Witnesses","Magistrates and onlookers stand round with grave, composed faces, inviting the real officials who saw the work to imagine themselves there. Some turn to talk quietly among themselves."),
sp(.18,.88,.1,"Dog","A white animal sits or scratches on the tiled floor, an everyday detail that contrasts oddly with the solemn business above. It lies close to the king's feet.")])

A('Q4531523','en:Sunset (Friedrich)',"""Two men in dark cloaks and caps stand on a low rise and look out at a glowing evening sky over water and distant land.
Caspar David Friedrich painted this small canvas in the early 1830s; it is also called Brothers. Figures seen from behind are a hallmark of his work, inviting the viewer to share their contemplation. The old fashioned dress they wear had political associations in Germany at that time. It is in the Hermitage in Saint Petersburg. The mood is still and thoughtful.""",[
sp(.43,.57,.1,"The two men","Standing close together in silhouette, they seem united by what they see. We cannot read their faces and can only look where they look."),
sp(.5,.38,.18,"Afterglow","A band of orange light lies along the horizon and fades upward into brown and violet, painted with very delicate transitions. A few thin clouds stretch across it."),
sp(.75,.58,.18,"Distant shore","Low headlands and still water dissolve in the haze, offering a vast space that suggests thoughts of eternity. The water catches a little of the light."),
sp(.3,.85,.22,"Dark foreground","The bare ground where they stand is almost black, a threshold between the everyday world and the luminous distance. Faint ridges lead the eye into the distance.")])

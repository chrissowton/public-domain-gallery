import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q2338417','en:The Martyrdom of Saint Matthew (Caravaggio)',"""In a dark church interior a nearly naked swordsman stands over the fallen Matthew, while bystanders recoil and an angel leans down from a cloud with a palm.
Caravaggio painted this in 1599 and 1600 for the Contarelli Chapel in San Luigi dei Francesi, the church of the French community in Rome. It was the first of his three canvases to be installed there and faces his Calling of Saint Matthew. It was his first large public commission, and its violent light and crowded, unposed action made his name across the city.""",[
sp(.38,.45,.14,"The swordsman","Lit more strongly than anyone else, the young man seizes the apostle's wrist and prepares to strike. His bare body forms the centre around which the whole crowd seems to spin outward."),
sp(.45,.75,.16,"Fallen Matthew","The old saint lies on the steps in his vestments, one arm stretched out. His open hand reaches towards the palm, so that the moment of death is also the moment of reward."),
sp(.75,.2,.16,"Angel with a palm","Balanced on a bank of cloud, the angel leans far down to offer the branch of martyrdom. Its pale flesh and curling pose bring heaven right into the violence below."),
sp(.82,.48,.11,"Fleeing boy","An altar boy twists away with his mouth open in a cry. His alarm, directed out of the picture, carries the shock of the attack towards anyone standing in the chapel."),
sp(.15,.35,.15,"Startled onlookers","Young men in feathered hats and contemporary dress rise from their places. By clothing them like Romans of his own day, the painter made an ancient story feel immediate.")])

A('Q2610936','en:Boy with a Basket of Fruit',"""A young man with dark curls and a bare shoulder holds a heaped basket of fruit and leaves, looking out with parted lips against a plain wall.
Caravaggio painted this around 1593, soon after arriving in Rome from Milan, when he was struggling to make his way. The sitter was probably his friend the Sicilian painter Mario Minniti. The picture passed from the workshop of the Cavalier d'Arpino into the hands of Cardinal Scipione Borghese in 1607, and it remains in the Galleria Borghese. The effect is direct and intimate.""",[
sp(.5,.3,.16,"The face","Head tilted and mouth slightly open, the model meets the viewer with a languid look. The soft light models cheek and throat with a freshness that already sets the young painter apart."),
sp(.55,.72,.2,"The basket","Peaches, grapes, figs, apples and pears are painted with close attention to each skin and bloom. Specialists in botany have been able to name the varieties shown, down to their blemishes."),
sp(.75,.62,.14,"Fading leaves","One large leaf has turned yellow and another is spotted and curling. Such signs of decay, set beside ripe fruit and youth, suggest that neither freshness lasts for long."),
sp(.3,.45,.14,"Bare shoulder","The white shirt slips down to show a smooth shoulder, a bold passage of light and shade that leads the eye from the face down to the offering in his arms.")])

A('Q745098','en:Rest on the Flight into Egypt (Caravaggio)',"""An angel with dark wings stands with its back to us, playing a viol, while old Joseph holds the music and Mary sleeps with the infant.
Caravaggio painted this around 1597, early in his Roman years. The subject comes from legends that grew up around the Gospel account of the family's escape from Herod. An angel making music for them is an unusual idea, and the open landscape is rare in the painter's work. The canvas is in the Doria Pamphilj Gallery in Rome. The mood is one of quiet rest.""",[
sp(.45,.42,.2,"The angel","Seen from behind, with a swirl of white drapery, the young musician divides the picture in two. To one side is the hard stony ground, to the other the green and sheltering landscape."),
sp(.18,.38,.14,"Joseph and the music","The old man holds up the open book and rubs one bare foot over the other. The notes are painted clearly enough to be identified as a motet on words from the Song of Songs."),
sp(.78,.55,.17,"Mother and child","Mary bends her head over the sleeping infant in complete exhaustion. The curve of her body and her auburn hair form one of the most tender passages in the artist's early work."),
sp(.3,.3,.09,"The donkey","A large dark eye looks out just beside the musician's viol, as if the animal too were listening. It reminds us that this is a pause in the middle of a hard journey.")])

A('Q2337873','en:The Inspiration of Saint Matthew',"""The evangelist, in a flowing orange and red robe, half kneels on a stool at his desk and turns upward to an angel who counts off points on its fingers.
Caravaggio painted this in 1602 for the altar of the Contarelli Chapel in San Luigi dei Francesi, Rome, between his two earlier scenes from the saint's life. The chapel had been endowed by the French cardinal Matthieu Cointerel. A first version of the subject, later destroyed in Berlin in 1945, was rejected, and this more dignified design took its place.""",[
sp(.55,.14,.17,"The angel","Swooping down in a whirl of white cloth, the messenger ticks off items on its fingers, as though dictating. The gesture may suggest the list of ancestors with which Matthew's Gospel opens."),
sp(.48,.4,.13,"Matthew's face","Balding and grey bearded, with a fine halo, he looks up with startled attention. He is shown as a thinking man, caught between his own page and the voice from above."),
sp(.28,.65,.14,"The writing desk","The book and pen rest on a plain wooden table that juts towards the viewer. These ordinary objects make the act of writing scripture seem as practical as any other labour."),
sp(.5,.9,.14,"Tipping stool","One leg of the bench hangs over the edge of the ledge, about to fall into the chapel. This small trick of balance adds urgency and draws the saint into our space.")])

A('Q585437','en:Boy Bitten by a Lizard',"""A youth with a flower behind his ear jerks back with a grimace as a small lizard clings to his finger among fruit and a glass vase.
Caravaggio painted this around 1594 to 1596, when he was young and working for the open market in Rome. Two versions are accepted as his, one in the Longhi Foundation in Florence and this one in the National Gallery in London. The picture seizes a split second of surprise and has often been read as a warning about the hidden stings of pleasure.""",[
sp(.45,.3,.17,"Startled face","Brows knit and lips parted, the young man reacts before he has understood what happened. Painting such a fleeting expression was a challenge that few artists of the time attempted."),
sp(.52,.68,.13,"The bite","A tiny reptile fastens on the middle finger of one hand. It is easy to miss at first, yet it explains the whole violent movement of shoulder, head and arm."),
sp(.78,.78,.14,"Glass vase","The rounded vessel holds a rose and sprigs of green and reflects the light of a window. It shows the painter's skill at still life, a field in which he first made his mark."),
sp(.25,.42,.18,"Bare shoulder","The white drapery slides away from one shoulder, catching a strong light against the dim wall. The sharp contrast anticipates the dramatic manner of the painter's mature religious work.")])

A('Q1213151','en:The Entombment of Christ (Caravaggio)',"""Two men lower the heavy body of Christ onto a stone slab, while three women grieve behind them, one flinging up her arms.
Caravaggio painted this around 1603 to 1604 for a chapel in Santa Maria in Vallicella, the church of the Oratory of Saint Philip Neri in Rome. A copy now hangs there and the original is in the Vatican Pinacoteca. Admired even by critics who disliked the painter, it was copied by many later artists, among them Rubens, Fragonard, Géricault and Cézanne. Its power has rarely been doubted.""",[
sp(.3,.55,.18,"The dead Christ","The pale body sags with real weight, one arm trailing down until the fingers brush the stone. The light falls on it more fully than on anything else in the picture."),
sp(.72,.6,.17,"The bearer","A bent, bearded man in brown grips the legs and looks out towards us. His bare feet and lined face are those of a labourer, and he seems to invite our help."),
sp(.6,.13,.17,"Raised arms","At the top of the group a woman throws her hands wide in despair. Her gesture completes a falling diagonal that runs from her fingertips down to the trailing shroud."),
sp(.4,.9,.2,"The stone slab","The corner of the block juts sharply forward. Seen above an altar, it would have seemed that the body was being lowered towards the priest celebrating the Mass beneath.")])

A('Q2732274','en:Penitent Magdalene (Caravaggio)',"""A young woman sits low on a chair in a bare room, head bowed, hands folded in her lap, with jewellery and a jar of ointment on the floor beside her.
Caravaggio painted this around 1594 to 1595. It was unusual for its plain realism: instead of a half naked saint in a wilderness, he showed a girl of his own time in a fine embroidered dress, quietly overcome. The broken string of pearls and discarded trinkets stand for the life she is leaving. It is in the Doria Pamphilj Gallery in Rome.""",[
sp(.5,.3,.16,"Bowed head","Her eyes are closed and a single tear has been noticed beside her nose. The painter relies on the tilt of the head rather than any dramatic gesture to express remorse."),
sp(.18,.9,.14,"Discarded jewels","Earrings, a chain and a string of pearls lie scattered on the tiles. Cast off and broken, they tell the story of her change of heart without any need for words."),
sp(.48,.72,.2,"Patterned skirt","The rich brocade falls in heavy folds across her lap. Such careful painting of fabric keeps the figure firmly of this world, a real person in real clothes."),
sp(.75,.12,.16,"Shaft of light","A wedge of brightness crosses the upper wall of the empty room. It is the only sign of anything beyond her and may be read as the arrival of grace.")])

A('Q2273517','en:Conversion on the Way to Damascus',"""A young soldier lies on his back with arms raised and eyes closed, beneath the belly of a great horse, while an old groom holds the bridle.
Caravaggio painted this in 1601 for the Cerasi Chapel in Santa Maria del Popolo, Rome, where it faces his Crucifixion of Saint Peter. It shows the moment when Saul, a persecutor of Christians, was struck down by a heavenly light and became the apostle Paul. There is no vision of Christ in the sky: the whole event seems to happen within the fallen man.""",[
sp(.55,.8,.2,"Fallen Saul","Stretched towards the viewer in steep foreshortening, he opens his arms to the light. His red cloak spreads beneath him, and his sword and helmet have dropped away unused."),
sp(.45,.3,.25,"The horse","The broad flank of a piebald animal fills most of the canvas. It lifts one hoof carefully to avoid stepping on its rider, a calm presence in the middle of a crisis."),
sp(.78,.18,.14,"The groom","An elderly man with furrowed brow attends only to the horse. He sees and hears nothing unusual, which underlines that the revelation is meant for one person alone."),
sp(.6,.65,.14,"Open hands","The raised fingers seem to feel for something in the dazzling light. Blinded according to the story, Saul receives with his hands and his whole body what he cannot see.")])

A('Q63692','en:The Procuress (Vermeer)',"""A woman in a yellow jacket receives a coin from a man in red who lays his hand on her, while two figures in black look on across a table draped in a rich carpet.
Johannes Vermeer signed and dated this in 1656, when he was twenty four. It is his first scene of everyday life, apparently set in a brothel, and a change from his earlier biblical and mythological pictures. It is one of only three paintings that he dated. It hangs in the Old Masters Picture Gallery in Dresden.""",[
sp(.73,.4,.14,"The young woman","Flushed and smiling slightly, she holds a wine glass in one hand and opens the other for payment. Her yellow jacket and white cap make her the brightest figure in the picture."),
sp(.6,.28,.16,"Man in red","Under a broad feathered hat he leans close behind her, holding out the coin. His hand on her bodice makes plain the nature of the bargain being struck."),
sp(.14,.25,.14,"Grinning musician","The figure with a glass and the neck of an instrument smiles out at the viewer. Some have suggested that this is the painter himself, though nothing proves it."),
sp(.55,.8,.25,"Table carpet","A heavy Oriental rug and a dark fur cloak fill the foreground. They form a barrier between us and the company, painted with a delight in texture that would mark all his work."),
sp(.87,.42,.1,"Blue and white jug","The ceramic vessel stands at the edge of the table and catches a clear point of light. It is an early example of the quiet still life details for which he became famous.")])

A('Q972196','en:Saint Jerome in the Wilderness (Leonardo)',"""A gaunt old man kneels among rocks, one arm flung out and the other drawing back to beat his breast, with a lion lying before him.
Leonardo da Vinci began this panel around 1480 and left it unfinished, so that much of it is still a drawing in brown tones on the pale ground. It shows Saint Jerome doing penance in the desert. At some time after the artist's death the panel was cut into pieces and later put back together. It is in the Vatican Pinacoteca.""",[
sp(.57,.32,.14,"The saint's head","Hollow eyes are turned upward and the lips are parted. The skull and the cords of the neck show how closely the artist was already studying the structure of the body."),
sp(.3,.37,.18,"Outstretched arm","The long arm reaches across the panel, holding in its fist the stone with which he strikes himself. It carries the eye and gives the still figure violent energy."),
sp(.4,.87,.22,"The lion","Only outlined, the animal curls its tail in a great curve along the foot of the picture. Jerome was said to have drawn a thorn from its paw and won its loyalty."),
sp(.22,.2,.18,"Distant landscape","A glimpse of rocks and water in blue green tones opens at the upper corner. It hints at the atmospheric backgrounds that the painter would develop in later works.")])

A('Q430069','en:Ecce Homo (Bosch, Frankfurt)',"""Pilate and his officials present the scourged Christ on a raised platform to a jeering crowd below, with a wide city square behind.
Hieronymus Bosch painted this in the late fifteenth century. The Latin title means Behold the Man, the words spoken by the Roman governor. Lettering that once floated in the picture gave the cries of the crowd and of the donors, whose figures were later painted out and have partly reappeared. The work is in the Städel Museum in Frankfurt. The contrast of calm and fury is stark.""",[
sp(.3,.35,.11,"Christ","Bowed, bleeding and nearly naked, he stands with bound hands. His stillness and thin body form a quiet point amid the sharp faces and bright costumes pressing around him."),
sp(.45,.28,.11,"Pilate","The governor, in a tall head covering and long robe, gestures towards the prisoner. He leaves the judgement to the people, whose answer the painter makes plain in their faces."),
sp(.72,.72,.22,"The mob","Hooked noses, open mouths and strange headgear crowd the lower part. Bosch used caricature to show hatred, and the weapons and torches add to the sense of danger."),
sp(.82,.22,.18,"City square","Behind the drama lies a calm northern town with bridges, towers and tiny passers by. Ordinary life goes on, unaware or uncaring, a contrast typical of the painter's irony."),
sp(.1,.25,.11,"Soldiers","Armed men with a shield and pikes stand close behind the platform. A toad on one shield has been read as a mark of the evil at work.")])

A('Q2270768','en:Cutting the Stone',"""Inside a round frame set within golden lettering, a man wearing a funnel as a hat operates on the head of a seated patient, watched by a friar and a woman.
Hieronymus Bosch painted this around 1494 or later. It mocks a saying that foolish people had a stone in the head which could be cut out. The inscription asks the master to remove the stone quickly and gives the patient's name as Lubbert Das, a byword for a dupe. It is in the Prado.""",[
sp(.3,.55,.12,"The false surgeon","His upturned funnel, a sign of folly or deceit, shows that he is no real doctor. He probes the patient's scalp with serious attention while cheating him of his money."),
sp(.39,.6,.11,"The patient","The stout man in red stockings sits tied to his chair and looks out at us. What emerges from his head is not a stone but a flower like the one on the table."),
sp(.75,.55,.14,"Woman with a book","She rests her chin on her hand and balances a closed volume on her head. The unused book suggests learning that does nobody any good, neither her nor the others."),
sp(.5,.12,.22,"Gilded lettering","Elaborate flourishes surround the scene like a page from a book of heraldry. The mock grandeur of the writing makes the foolish story seem even more absurd."),
sp(.5,.35,.2,"Open country","A broad, peaceful landscape with churches and fields stretches behind the group. Its fresh, clear painting gives the scene of trickery a calm and ordinary setting.")])

A('Q1387483','en:The Last Judgment (Bosch, Vienna)',"""Across three panels, paradise gives way to a dark world of torment, with Christ enthroned small in the sky above swarming demons and punished souls.
Hieronymus Bosch painted this triptych after 1482. The left wing shows Eden, from the creation of Eve to the expulsion, while the centre and right wing are given over to punishment. Only a very few of the saved rise to heaven. The outer shutters carry saints in grey tones. It belongs to the Academy of Fine Arts in Vienna. It is a vision of warning.""",[
sp(.12,.62,.13,"Garden of Eden","The green left wing tells the story of Adam and Eve in stages. Here sin begins, and the fall of the rebel angels in the sky above brings evil into the world."),
sp(.52,.13,.13,"Christ in judgement","Seated on a rainbow with apostles around him, he is remote and very small. Unlike many other versions of the subject, heaven offers little comfort to those below."),
sp(.5,.68,.22,"Torments","Hybrid creatures roast, skewer and grind their victims, often in ways linked to particular sins. The crowded invention is what has made the painter's name so famous."),
sp(.87,.55,.13,"Hell","The right wing sinks into blackness lit by distant fires. A monstrous prince of darkness receives new arrivals, while strange buildings burn above them against the night.")])

A('Q16965482','en:In a Roman Osteria',"""Three young people sit at a table in an Italian inn: two women smile towards us while their male companion turns a suspicious stare on the viewer.
The Danish painter Carl Bloch made this in 1866 for his friend and patron, the merchant Moritz Melchior, who appears among the guests at the back. It draws on the artist's years in Rome. The viewer is cast as an intruder whose glance has been noticed, and the picture became one of Bloch's best liked scenes. It is in the National Gallery of Denmark.""",[
sp(.72,.35,.12,"The jealous man","In white shirtsleeves and a dark hat, he fixes us with a hard sideways look. A knife lies near on the table, and his expression warns against taking too much interest."),
sp(.4,.42,.13,"Smiling woman","Wearing a white folded headdress and coral beads, she returns our gaze with open amusement. Her friendliness is exactly what seems to have annoyed her companion."),
sp(.45,.72,.22,"The table","Glasses, a carafe, bread and vegetables are set out on a white cloth. The painter renders each object precisely, giving the meal the clarity of a still life."),
sp(.12,.65,.11,"The cat","A tabby sits at the end of the table and watches as intently as anyone. It adds a touch of humour to the little drama of glances taking place."),
sp(.14,.4,.13,"Men at the back","Other drinkers talk at a further table, among them the patron who ordered the picture. Their presence sets the encounter in a busy, everyday public room.")])

A('Q247282','en:Apollo in the Forge of Vulcan',"""A radiant young god enters a smithy and speaks, and the half naked workers stop to stare at him in astonishment.
Velázquez painted this in 1630, during his first visit to Italy, apparently without a royal commission, though it soon entered the king's collection. Apollo has come to tell Vulcan, god of fire and metalwork, that his wife Venus has been unfaithful with Mars. The study of the nude and the unified space show what the painter had learned in Rome. It is in the Prado.""",[
sp(.18,.42,.15,"Apollo","Crowned with laurel, surrounded by a glow and wrapped in orange cloth, the sun god raises a finger as he delivers his news. He is the only idealised figure present."),
sp(.4,.42,.13,"Vulcan","The smith turns with a twisted body and a look of shock, hammer still in hand. His face registers the blow before any word of answer can come."),
sp(.62,.5,.18,"The workmen","Muscular assistants halt in mid task, one with his mouth open. They are ordinary men of Velázquez's Spain or Italy rather than the one eyed giants of myth."),
sp(.82,.78,.15,"Armour and tools","A breastplate, hammers and tongs lie about the floor. The armour being made may well be meant for Mars himself, which would sharpen the sting of the story.")])

A('Q123935','en:The Triumph of Bacchus',"""The young god of wine, half draped and crowned with leaves, places a wreath on a kneeling soldier, surrounded by weathered men enjoying a drink.
Velázquez painted this around 1628 for Philip the Fourth, who paid him a hundred ducats, shortly before the artist left for Italy. It is popularly called The Drinkers. A figure from classical myth sits among Spanish labourers and soldiers as naturally as one of their own, mixing high subject and common life. It is in the Prado. The mood is warm and frank.""",[
sp(.38,.45,.15,"Bacchus","Pale and smooth against the brown company, he looks aside with a calm, slightly absent air. Wine, his gift, offers these men a short rest from the hardship of their lives."),
sp(.57,.55,.14,"Kneeling soldier","In a tawny leather jerkin with a sword, he bends to receive the crown of ivy. The mock solemnity of the ceremony recalls an initiation into a brotherhood of drinkers."),
sp(.65,.35,.13,"Grinning drinker","A man in a broad hat holds a bowl of wine and laughs straight out at us. His lined, sunburnt face is one of the most vivid portraits the painter made."),
sp(.45,.9,.16,"Jug and glass","An earthenware pitcher and a glass stand on the ground in the foreground. Painted with the care of the artist's early kitchen scenes, they anchor the gathering.")])

A('Q698254','en:The Return of the Herd',"""Drovers in a cold autumn landscape drive cattle back down towards the village, with a river valley, bare trees and dark clouds beyond.
Pieter Bruegel the Elder painted this in 1565 as part of a series on the seasons of the year, made for an Antwerp patron, of which one panel is lost. It seems to stand for October and November, when herds were brought down from summer pasture. The painting is now in the Kunsthistorisches Museum in Vienna with others from the set. The colours are those of late autumn.""",[
sp(.3,.77,.2,"The cattle","Broad backs in white, brown and black move in a slow procession. Their rounded shapes are painted thinly and surely, and they set the pace for the whole composition."),
sp(.72,.78,.14,"Herdsmen","Men on foot and on horseback urge the animals along with long poles. Hunched against the weather, they are seen as part of the yearly round rather than as individuals."),
sp(.6,.45,.2,"River valley","A winding river, fields and distant crags spread out below. The high viewpoint lets the eye travel for miles, a gift that few painters of the time could match."),
sp(.8,.15,.2,"Gathering storm","Heavy dark cloud advances over one side of the sky while light still lingers on the other. The changing weather announces the approach of winter."),
sp(.1,.3,.14,"Bare trees","Thin leafless trunks frame the edge of the picture, with birds perched among them. Their sharp lines stand out against the pale air and tell the season at once.")])

A('Q2528177','en:Diana and Actaeon',"""A young hunter draws back a red curtain and comes upon the goddess Diana bathing with her nymphs among ruined arches.
Titian painted this between 1556 and 1559 as one of a series of mythological poems, drawn from Ovid, for Philip the Second of Spain. Actaeon's mistake will cost him his life: the angry goddess turns him into a stag and his own hounds tear him apart. The canvas is jointly owned by the national galleries in London and Edinburgh. It is among his greatest achievements.""",[
sp(.12,.55,.18,"Actaeon","Raising a hand in surprise and dropping his bow, the intruder steps into the grotto. His dog at his feet will soon fail to recognise its own master."),
sp(.82,.62,.17,"Diana","Wearing a small crescent moon in her hair, the goddess shrinks behind a veil and throws him a furious sideways look. That glance seals the young man's fate."),
sp(.52,.62,.2,"The nymphs","Her companions turn, hide or cover themselves in a variety of poses. Titian displays the female body from many angles with loose, warm brushwork."),
sp(.6,.22,.12,"Stag skull","On the stone pillar hangs the head of a stag, a trophy of the huntress and a grim hint of what the hunter is about to become."),
sp(.22,.2,.17,"Red curtain","A great swag of crimson cloth is pulled aside like the curtain of a stage. It marks the exact instant of discovery and frames the newcomer.")])

A('Q2344396','en:Young Woman with Unicorn',"""A fair young woman sits in a loggia before a blue landscape, holding a tiny unicorn in her lap.
Raphael painted this around 1505 to 1506, in his Florentine years, taking the pose and setting from Leonardo's Mona Lisa. The unicorn was a symbol of chastity, which suggests a portrait made in connection with a marriage. The figure had at one time been repainted as Saint Catherine with her wheel, and cleaning in the twentieth century revealed the animal. It is in the Galleria Borghese.""",[
sp(.46,.27,.15,"Direct gaze","Clear pale eyes look out steadily from a smooth oval face. Her calm and reserve give the young sitter a dignity that no inscription or name is needed to support."),
sp(.3,.86,.14,"The unicorn","No larger than a lap dog, the white creature with its single horn rests in her hands. Legend held that only a maiden could tame it."),
sp(.5,.6,.11,"Pendant jewel","A gold setting with a red stone and a hanging pearl rests on her chest. Such gifts were often given at betrothal, and the pearl stood for purity."),
sp(.75,.7,.18,"Full sleeve","The broad crimson velvet sleeve and golden silk bodice are painted with rich, firm volume. They show the young painter's ease in giving weight to a figure."),
sp(.85,.45,.14,"Column and hills","Stone columns at either side frame a soft distance of water and hills. The arrangement follows Leonardo's example while keeping the clear light of Umbria.")])

A('Q2500226','en:The Deposition (Raphael)',"""Two young men strain to carry the dead Christ towards his tomb, while the Magdalene takes his hand and women support the fainting Virgin.
Raphael signed and dated this in 1507. Atalanta Baglioni of Perugia commissioned it in memory of her son Grifonetto, killed in the violent feuds of that city. It was the centre of a larger altarpiece and marks the young artist's study of Michelangelo and of ancient reliefs of bodies being carried. It is now in the Galleria Borghese in Rome. The colours are clear and bright.""",[
sp(.28,.55,.16,"Body of Christ","The pale body hangs limp in a sling of cloth, one arm dropping in a line that artists had seen on ancient sarcophagi and in Michelangelo's Pietà."),
sp(.62,.62,.16,"The young bearer","Leaning back with braced legs, he takes the weight with visible effort. It has been suggested that his features recall the dead Grifonetto, though this is not certain."),
sp(.43,.38,.11,"Mary Magdalene","She hurries alongside and lifts Christ's hand, looking into his face. Her movement and anxious profile carry the feeling of a last farewell. Her hair and dress stream behind."),
sp(.83,.48,.16,"The fainting Virgin","Set apart from the bearers, Mary collapses into the arms of her companions. Her grief forms a second group that echoes the lifeless body."),
sp(.83,.14,.14,"Calvary","On a distant hill the empty crosses and ladders stand against the sky. They place the scene in time, just after the body has been taken down.")])

A('Q80869','en:Dulle Griet',"""A giant woman in armour strides with a sword and baskets of loot past the gaping mouth of hell, while a world of burning ruins and monsters rages around her.
Pieter Bruegel the Elder painted this in 1563. Dulle Griet, or Mad Meg, was a figure of Flemish folklore, a fierce scold who leads an army of women to plunder hell itself. The style owes much to Hieronymus Bosch. The panel belongs to the Mayer van den Bergh Museum in Antwerp. The scene teems with strange detail.""",[
sp(.38,.6,.16,"Mad Meg","Tall, gaunt and open mouthed, she marches forward in breastplate and helmet, carrying pots and a sword. She seems to see nothing of the dangers on every side."),
sp(.13,.5,.15,"Mouth of hell","A vast face with staring eye and gaping jaws forms the entrance to the underworld. Its features are built from walls, plants and stones."),
sp(.62,.66,.18,"Fighting women","A crowd of women in white head cloths pours over a bridge, beating and tying up devils. The proverb that such women could bind the devil himself lies behind them."),
sp(.72,.15,.22,"Burning sky","Red flames and black smoke cover the horizon above ruined towers. The fiery colour unites the chaotic details and gives the picture its sense of catastrophe."),
sp(.57,.45,.12,"Man with a ladle","A strange figure sits on a roof and scoops coins from his own body to the women below, one of the painter's many comments on greed.")])

A('Q602813','en:Solly Madonna',"""The Virgin, wrapped in a blue mantle, reads a small book while the Child on her lap holds a goldfinch, with a soft landscape behind.
Raphael painted this small panel between about 1500 and 1504, when he was barely out of his teens and still close to the manner of his teacher Perugino. Both the reading mother and the little bird return in later Madonnas of his. The picture takes its name from the English collector Edward Solly and is in the Gemäldegalerie in Berlin.""",[
sp(.45,.22,.18,"The Virgin's face","A smooth oval, lowered eyes and a small mouth show the gentle type learned from Perugino. The thin gold halo and transparent veil are painted with great delicacy."),
sp(.12,.55,.11,"Small book","She holds the open volume to one side, between finger and thumb. Reading marked her as devout and wise, and the pages were understood to foretell her son's fate."),
sp(.57,.68,.09,"Goldfinch","The little bird perches in the infant's hand. Because it was said to feed among thorns and bears a red patch, it came to stand for the Passion to come."),
sp(.45,.73,.2,"The Child","Plump and seated on a cushion, the baby looks up towards the book. His rounded limbs already show the painter's feeling for soft, natural forms."),
sp(.85,.45,.14,"Umbrian distance","Pale hills and slender trees recede into a clear blue light. The simple landscape gives calm and space around the close pair in the foreground.")])

A('Q1134250','en:Massacre of the Innocents (Bruegel)',"""Armoured horsemen and soldiers overrun a snowbound Flemish village, breaking down doors while the villagers plead and flee.
Pieter Bruegel the Elder painted this around 1565 to 1567. It sets the Gospel story of Herod's order to kill the infants of Bethlehem in his own country and time, on the eve of the Dutch revolt against Spain. An early owner had many of the children painted over as animals and bundles. This version is in the British Royal Collection. The effect is chilling in its calm detail.""",[
sp(.53,.52,.14,"The troop of horsemen","A tight block of armoured riders with raised lances waits in the middle of the street. Their disciplined dark mass is the most threatening thing in the scene."),
sp(.22,.72,.18,"Pleading villagers","Men and women kneel, wring their hands and argue with the soldiers. Where children were once visible, later overpainting shows bundles, birds and other objects."),
sp(.82,.7,.18,"Breaking in","Soldiers batter doors and climb through windows of the red brick houses. The methodical search of each home gives the violence a chilling, official air."),
sp(.45,.2,.22,"Snowbound village","Steep white roofs, bare trees and a church tower are drawn crisply against a cold sky. The bright winter day makes the cruelty below all the harsher.")])

A('Q1213437','en:The Hay Harvest',"""Peasants rake, load and carry under a mild summer sky, with women walking to work in the foreground and a wide valley stretching to a river.
Pieter Bruegel the Elder painted this in 1565 for the Antwerp merchant Niclaes Jongelink as one of a series following the seasons, probably standing for June and July. In 1594 the city gave the series to Archduke Ernst, governor of the Netherlands. This panel belongs to the Lobkowicz family collections in the Czech Republic. The mood is calm and generous.""",[
sp(.45,.8,.11,"Women with rakes","Three women walk across the foreground with tools on their shoulders. One looks out at us, a rare direct glance that draws the viewer into the working day."),
sp(.8,.78,.15,"Fruit baskets","Figures carry wide baskets of produce on their heads, so that only the fruit and their legs are clearly seen. It is a playful sign of the season's plenty."),
sp(.35,.52,.16,"Haymaking","Small figures heap the cut grass and load it on a cart in the meadow. Their steady, shared labour is shown as a natural part of the landscape."),
sp(.3,.25,.18,"Rocky height","A tall crag rises above the village, unlike anything in the flat Low Countries. The painter had crossed the Alps and often placed such memories in his views."),
sp(.78,.33,.18,"Blue distance","The valley opens to water and far hills that fade into pale blue. This gentle recession gives the whole panel its sense of warmth and space.")])

A('Q1220030','en:The Elder Sister',"""A barefoot girl sits on a rock in open country, holding a sleeping baby across her lap and looking directly out.
The French academic painter William Bouguereau made this in 1869. He was admired for a highly finished manner and painted many idealised country children, for which his own family sometimes served as models. The smooth surface and careful drawing hide almost every trace of the brush. The painting has been in the Museum of Fine Arts in Houston since 1992. The mood is tender and still.""",[
sp(.52,.28,.13,"The girl's gaze","Large calm eyes and long loose hair give her a serious, grown up air. She accepts the duty of minding the baby with patience and quiet self possession."),
sp(.67,.46,.12,"Sleeping infant","Mouth slightly open and cheeks warm, the baby lies completely relaxed in her arms. The red cap makes a small bright accent against the cloudy sky."),
sp(.55,.82,.13,"Bare feet","The feet dangle over the rock, clean and carefully drawn. Such details show the idealised vision of rural poverty that collectors of the time found appealing."),
sp(.82,.3,.2,"Sky and country","Soft clouds and a low horizon set off the pyramid formed by the two children. The broad, hazy distance is painted more loosely than the figures.")])

A('Q5121363','en:Circe Invidiosa',"""A tall dark haired woman in green stands on the surface of a pool and pours a vivid green liquid from a bowl into the water.
John William Waterhouse painted this in 1892, returning to the enchantress Circe a year after first showing her. The story comes from Ovid: rejected by the sea god Glaucus, who loved Scylla, Circe poisoned the water where her rival bathed and turned her into a monster. The tall narrow canvas is in the Art Gallery of South Australia in Adelaide.""",[
sp(.47,.17,.13,"Intent face","With lowered head and dark fixed eyes she watches the poison fall. The painter shows jealousy not as frenzy but as cold and deliberate concentration."),
sp(.57,.24,.14,"The bowl","She tilts a wide glass dish from which the brilliant liquid streams. Its unnatural colour is the clearest sign that powerful magic is at work."),
sp(.45,.55,.2,"Peacock blue gown","The long dark robe in green and blue falls in a single column to her feet, blending with the water so that woman and pool seem one."),
sp(.55,.88,.18,"The pool","Below her feet a shadowy creature stirs in the deep green water. It hints at the fate that now awaits the unsuspecting Scylla. The water seems to swirl.")])

A('Q4478998','fr:Le Matin de l\'exécution des streltsy',"""In Red Square at dawn, condemned soldiers with candles sit in carts among weeping families, while the young Tsar Peter watches from horseback.
Vasily Surikov painted this large canvas in 1881. It shows the aftermath of the revolt of the streltsy, the old regiments of musketeers, whom Peter the Great put to death in 1698. Surikov does not show the executions themselves but the waiting before them, setting old Russia against the new order. It is in the Tretyakov Gallery in Moscow. The tension is quiet and heavy.""",[
sp(.17,.55,.14,"Defiant prisoner","A red bearded man clutches his burning candle and glares across the square. His stare meets that of the Tsar and sums up the hatred between the two sides."),
sp(.87,.45,.11,"Tsar Peter","Upright on his horse near the Kremlin wall, the young ruler looks back without pity. Small in the crowd, he is still its firmest and most determined figure."),
sp(.55,.6,.14,"Farewell","A bareheaded man is led away as his wife and kin cry after him. Their gestures bring the political struggle down to the loss felt by each family."),
sp(.45,.18,.2,"Saint Basil's","The many domed cathedral rises in the misty morning, its tops cut off by the frame. It stands for the old Moscow to which the rebels belonged."),
sp(.38,.85,.14,"Child and mother","In the muddy foreground women and children sit or cry among the wheels. Their helpless grief gives the history painting its strongest emotion. Their faces show fear.")])

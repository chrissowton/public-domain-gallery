import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q18756478','en:Candaules, King of Lydia, Shews his Wife by Stealth to Gyges',"""In a curtained bedchamber a woman stands unrobing with her back to us, while one man reclines on the bed and another watches from the shadows.
William Etty first showed this small canvas at the Royal Academy in 1830. The story comes from Herodotus: the king of Lydia, proud of his wife's beauty, made his bodyguard Gyges hide and see her undress. She noticed him, and later gave him the choice of dying or killing her husband. The painting caused unease for its subject. It is in the National Gallery.""",[
sp(.45,.4,.2,"The queen","Arms raised to lift away her clothing, she is seen entirely from behind, unaware as yet of the hidden watcher. Etty was known above all for painting the nude from life."),
sp(.85,.55,.15,"Gyges","The bodyguard crouches in the dim corner, turning to slip away. His tense pose and darkened face convey both fascination and the knowledge that he is in danger."),
sp(.18,.55,.16,"The king","Candaules lies back on the couch and looks across at his accomplice, pleased with his scheme. His foolish confidence will soon cost him his throne and his life."),
sp(.55,.85,.18,"Rich furnishings","Gilded woodwork, crimson cloth, a discarded sandal and a smoking burner are brushed with warm colour that recalls the Venetian painters Etty admired. They frame the scene.")])

A('Q20087512','en:The Sirens and Ulysses',"""Three naked women sing and stretch their arms on a shore strewn with bones, while a ship passes with a man straining against the mast.
William Etty exhibited this very large canvas in 1837. It shows the episode from the Odyssey in which Ulysses has himself bound and stops the ears of his crew so that he may hear the sirens and survive. Instead of the usual bird women, Etty painted them entirely human. The picture is now in Manchester Art Gallery. The canvas is crowded and highly coloured.""",[
sp(.4,.55,.17,"The sirens","Posed in three different attitudes, the singers reach towards the passing boat with lyre, pipes and voice. Their lit bodies form a bright pyramid at the front of the scene."),
sp(.68,.45,.14,"Bound Ulysses","On the crowded vessel the hero struggles to break free while his men rope him fast. He alone is allowed to hear the song that would draw any sailor to destruction."),
sp(.75,.82,.18,"Remains of victims","Skulls, ribs and decaying bodies lie heaped beside the singers. This grim evidence of what happens to those who land shocked some viewers when the work was first shown."),
sp(.3,.15,.2,"Storm and sea","Dark clouds pile up over the coast and the water breaks in green waves. The threatening weather matches the peril hidden behind the music.")])

A('Q32234','en:Diana and her Companions',"""The goddess of the hunt sits on a rock in a dusky glade while a companion bathes her feet and others wait around her.
This is one of the earliest works of Johannes Vermeer, painted in the early to middle 1650s, before he turned to the domestic scenes for which he is known. Unlike most painters of the subject, he shows no bow, no quiver and no intruding hunter, only a quiet and solemn moment among women. It is in the Mauritshuis in The Hague.""",[
sp(.38,.38,.13,"Diana","A small crescent moon on her band is nearly the only sign of who she is. Lost in thought, she sits in a golden dress with her eyes lowered."),
sp(.7,.82,.14,"Washing the feet","A woman kneels and takes the goddess's foot in her hands above a basin. The humble act recalls scenes of devotion in religious art and gives the picture its gravity."),
sp(.25,.25,.13,"Woman seen from behind","Her bare back and orange drapery catch a warm light at the edge of the group. She turns away, adding to the sense that each is absorbed in herself."),
sp(.1,.85,.13,"The dog","A spaniel sits by a thistle and watches the washing. The faithful animal is one of the few reminders that these are huntresses at rest."),
sp(.65,.45,.13,"Companion in red","Seated close beside Diana, she bends to look at her own foot. Her crimson bodice and blue skirt supply the strongest colour in the shadowed scene.")])

A('Q500936','en:The Dog (Goya)',"""A small dog's head peers up from behind a dark slope, against a vast empty field of ochre and brown.
Francisco Goya painted this around 1820 to 1823 directly on the wall of his house outside Madrid, as one of the series now called the Black Paintings. They were never meant for exhibition and were moved to canvas decades later. Nothing explains whether the animal is sinking, hiding or waiting, and that uncertainty has fascinated modern artists. It is in the Prado. Its simplicity is startling.""",[
sp(.4,.8,.12,"The dog's head","Ears laid back and eye turned upwards, the animal is painted with just a few strokes. Small as it is, it holds all the feeling in the picture."),
sp(.5,.9,.22,"Dark slope","A rising mass of brown hides the body completely. It may be earth, sand or water, and the viewer is left to decide how great the danger is."),
sp(.5,.35,.35,"Empty space","Most of the surface is a mottled golden void. So bold a use of emptiness was far ahead of its time and feels close to much later abstract painting."),
sp(.82,.3,.16,"Shadowy marks","Darker patches in the upper part suggest shapes that cannot be made out. Time and the removal from the wall have added to their mystery.")])

A('Q536024','en:Nana (painting)',"""A young woman in a corset and petticoat stands before a mirror powdering herself, and looks out, while a man in evening dress sits waiting at the edge.
Édouard Manet completed this in 1877. The Salon refused it that year, so he displayed it in a shop window on a Paris boulevard, where it drew crowds. The sitter was the actress Henriette Hauser. The name is that of a courtesan in the novels of Émile Zola. The painting is in the Kunsthalle in Hamburg. The colours are light and fresh.""",[
sp(.53,.2,.14,"Her glance","She turns from her own reflection to meet our eyes with a slight, knowing smile. The viewer is made a witness in the room, perhaps even an interruption."),
sp(.52,.5,.14,"Blue satin corset","The pale blue bodice and white frills are painted with quick, glittering strokes. To show a woman in her underclothes in a modern setting was thought improper."),
sp(.93,.45,.11,"The waiting man","Cut in half by the frame, a gentleman in a top hat sits with his cane. His presence makes clear the nature of her profession without comment."),
sp(.15,.3,.15,"Mirror and candle","A small standing glass and an unlit candlestick belong to the business of dressing. They recall older pictures of beauty and vanity, here brought up to date."),
sp(.62,.78,.14,"Stockings and shoes","Embroidered blue stockings and black heeled shoes are set sharply against the white petticoat, fashionable details that Manet observed with obvious pleasure. They add a note of elegance.")])

A('Q556553','en:The Land of Cockaigne (Bruegel)',"""Three men lie sprawled and full beneath a tree that carries a table of food, in a land where meals come ready to eat.
Pieter Bruegel the Elder painted this in 1567. Cockaigne was an imaginary country of plenty familiar in medieval story, where no one need work. Bruegel does not make it enticing: his sleepers, who seem to stand for different ranks of society, have been made helpless by their own greed. The panel is in the Bavarian state collections in Munich. The comedy carries a clear warning.""",[
sp(.68,.68,.16,"The sleeping scholar","Flat on his back with ink and papers at his belt, the man of learning stares upward. Even education is no defence against gluttony and sloth."),
sp(.2,.66,.16,"Peasant and flail","A countryman lies on the tool he should be using to thresh grain. In this country nobody needs to harvest, so the implement has become a pillow."),
sp(.57,.12,.2,"Table round the tree","Pies, jugs and dishes are laid on a circular board fixed to the trunk, within easy reach. Some have already begun to slide off."),
sp(.5,.82,.09,"Walking egg","A half eaten boiled egg runs about on little legs with a spoon inside. Such jokes show food delivering itself to whoever is too idle to fetch it."),
sp(.1,.12,.14,"Roof of pies","A lean-to is tiled with tarts, and a waiting figure sits beneath with open mouth. Even the buildings in this land can be eaten.")])

A('Q594406','en:The Fall of the Rebel Angels (Bruegel)',"""The archangel Michael in golden armour swings his sword amid a torrent of creatures, half angel and half fish, insect or reptile, pouring down from a bright sky.
Pieter Bruegel the Elder painted this in 1562. It shows the rebellion of Lucifer and his expulsion from heaven. The fantastic hybrids owe much to Hieronymus Bosch, but they are also assembled from shells, animals and objects that collectors of the time prized. It is in the Royal Museums of Fine Arts in Brussels. The canvas teems with movement.""",[
sp(.52,.46,.11,"Michael","Slender and calm in gilded armour, with green wings and a red cross on his shield, he stands out as the one ordered figure in the middle of the turmoil."),
sp(.5,.1,.2,"Opening of heaven","A pale circle of light at the top holds good angels blowing trumpets and driving the rebels out. The fall begins there and spreads downwards."),
sp(.22,.7,.2,"Hybrid demons","Bloated bellies, claws, fins and moth wings are combined in endless ways. As they descend, the fallen lose their heavenly form and become monsters."),
sp(.75,.3,.17,"White robed angels","Loyal angels in long pale garments strike downward with swords. Their clean shapes and colours contrast with the dense brown mass below. They move as one."),
sp(.78,.75,.18,"Objects and creatures","A sundial, shells, pots and exotic animals can be picked out among the bodies, reflecting the curiosity cabinets and voyages of the age. They reward a close look.")])

A('Q686107','en:The Procession to Calvary (Bruegel)',"""Hundreds of people stream across a wide landscape towards a place of execution, with Christ a small figure stumbling under the cross in the middle.
Pieter Bruegel the Elder painted this in 1564; it is the second largest of his known pictures and belonged to the Antwerp collector Nicolaes Jonghelinck. The soldiers in red tunics wear the dress of his own day. Most of the crowd treats the occasion as an outing. It is in the Kunsthistorisches Museum in Vienna. The wide view rewards patient looking.""",[
sp(.5,.5,.09,"Christ","Fallen under the weight of the cross, he is easy to overlook among so many. The painter forces the viewer to search for the event that matters."),
sp(.78,.82,.14,"The mourners","On a rocky ledge in the foreground Mary sinks in grief, supported by John and the women. They are painted in an older, more solemn manner than the crowd."),
sp(.36,.18,.13,"Windmill on the crag","A mill is perched on an impossibly tall pillar of rock. It has been read in many ways, perhaps as a sign of the turning of fate."),
sp(.88,.3,.14,"Wheel on a pole","A tall stake bearing a wheel, used to display the executed, rises at the edge, with ravens nearby. It was a familiar sight in the painter's time."),
sp(.62,.55,.18,"Soldiers in red","Mounted men in scarlet coats make a broken line that leads the eye through the multitude towards the distant circle where the crosses will stand.")])

A('Q2426058','en:Pallas and the Centaur',"""A tall woman wreathed in olive branches grasps a centaur by the hair, and he bows his head in submission beside a ruined rock.
Sandro Botticelli painted this around 1482, in tempera on canvas, probably for the Medici family, and it has been proposed as a companion to his Primavera. The figure is usually identified as Pallas Athena, though the huntress Camilla has also been suggested. It is widely read as wisdom or restraint overcoming brute passion. It is in the Uffizi. The design is clear and graceful.""",[
sp(.62,.3,.14,"The goddess","With a gentle, grave face and flowing hair, she controls the creature by a light touch rather than force. The calm of the gesture is the point."),
sp(.25,.35,.15,"The centaur","Half man and half horse, he holds a bow and turns a pained, mild face towards her. His wild nature seems already to have yielded."),
sp(.75,.2,.14,"Halberd","She leans a tall ornate weapon against her shoulder. It marks her as a guardian, although she makes no move to use it on her captive."),
sp(.65,.6,.15,"Rings on the dress","Her thin white robe is scattered with interlaced diamond rings, a device of the Medici, which links the picture with that family. The motif is easy to miss at first."),
sp(.18,.1,.16,"Broken rocks","Stepped and crumbling stone rises behind the centaur, a rough setting that belongs to him, in contrast with the fenced and open land beyond her.")])

A('Q18002417','en:The Rape of Europa (Titian)',"""A young woman is carried off across the sea on the back of a white bull, sprawling and clutching its horn, while cupids follow and her friends call from the shore.
Titian painted this around 1560 to 1562 as the last of his mythological poems for Philip the Second of Spain, drawn from Ovid. The bull is the god Jupiter in disguise. The loose, flickering brushwork is typical of the painter's late style. Isabella Stewart Gardner's museum in Boston now owns it. The colour is rich and atmospheric.""",[
sp(.65,.55,.2,"Europa","Thrown off balance, with legs in the air and a red veil streaming, she looks back and up. The pose conveys terror and helplessness as the shore recedes."),
sp(.83,.68,.13,"The bull","Garlanded and mild looking, the animal turns an eye towards us as it swims. The disguise that tempted her to climb on has done its work."),
sp(.35,.1,.2,"Cupids in the sky","Two winged infants with bows wheel overhead, a third following on a fish below. They show that love is the force behind the abduction."),
sp(.18,.55,.15,"Distant companions","Tiny figures wave from the far beach under hazy blue mountains. Their smallness measures how far Europa has already been taken. The sea lies wide between them."),
sp(.8,.3,.12,"Flying veil","The crimson cloth billows against the sky, a burst of colour that carries the movement of the whole canvas. It echoes her red clothing.")])

A('Q537640','en:Angelus Novus',"""A strange winged figure with a large head, curling locks and staring eyes hovers with raised arms on a stained sheet of paper.
Paul Klee made this in 1920 using a method he invented, tracing through a layer of oil paint to transfer a line, and then adding washes of watercolour. The critic Walter Benjamin bought it in 1921 and famously described it as the angel of history, driven backwards into the future by a storm. It is in the Israel Museum in Jerusalem. It is small but very well known.""",[
sp(.5,.35,.17,"The face","Wide eyes looking aside, an open mouth with small teeth and a long nose give the creature an expression that is at once comic and troubled."),
sp(.5,.22,.15,"Curled hair","Locks like rolled scrolls stand out around the head. Their mechanical repetition makes the figure seem assembled from paper and wire rather than flesh."),
sp(.37,.57,.14,"Wing hands","The raised arms end in feathered shapes that serve as both wings and fingers, spread as though in surprise, blessing or an attempt to stay aloft."),
sp(.5,.8,.14,"Bird feet","The body narrows to thin, clawed feet that touch nothing. Without ground or setting, the angel floats in an indefinite space. Their shape recalls claws."),
sp(.82,.15,.16,"Stained paper","Brown blotches and soft washes darken the edges of the sheet. The transfer process left smudges that the artist kept as part of the work.")])

A('Q1224572','en:Bonaparte Crossing the Alps (Delaroche)',"""A tired man in a grey coat rides a mule along a snowy mountain path, led by a guide, with soldiers trudging behind.
Paul Delaroche painted this around 1848 to 1850. It shows Napoleon crossing the Alps in the spring of 1800 to surprise the Austrian army in Italy. It is a deliberate answer to David's famous picture of the same event, with its rearing horse and heroic gesture: Delaroche gives a cold, practical journey instead. This version is in the Louvre. The mood is sober and cold.""",[
sp(.42,.2,.13,"Napoleon","Huddled in his greatcoat, one hand inside it, he looks ahead with a set and thoughtful face. He is a commander under strain rather than a legend in the making."),
sp(.45,.65,.22,"The mule","A sturdy, plodding animal with a red saddle cloth picks its way through the snow. Accounts said that it was on a mule, not a charger, that he crossed."),
sp(.82,.55,.14,"The guide","A local man with a long staff walks beside the animal's head, attending to the path. The leader's safety depends entirely on this unnamed person."),
sp(.82,.15,.18,"Ice and peaks","Jagged white slopes press close against a dull sky. The narrow setting stresses the hardship of the pass and the danger of the season.")])

A('Q1993685','en:The Rooks Have Returned',"""Black birds crowd the nests in a stand of thin birches, above melting snow, with a church tower and flat fields beyond.
Alexei Savrasov painted this in 1871, and it is by far his best known picture. The return of the rooks was taken as the first sign of spring in Russia. There is no grand scenery, only a village edge on a grey day, yet the painting was seen as an important step in Russian landscape art. It is in the Tretyakov Gallery. The mood is quiet and hopeful.""",[
sp(.6,.18,.2,"Rooks and nests","Dark shapes perch, flap and carry twigs among the upper branches. Their noisy activity is the one lively thing in the quiet countryside and announces the change of season."),
sp(.4,.6,.15,"Church and belfry","An old tower with a pointed roof rises behind a wooden fence. It gives the scene a sense of a settled place where this return is watched every year."),
sp(.55,.85,.22,"Thawing snow","Dirty white drifts, puddles and bare earth show winter breaking up. The painter observes the grey and brown of the thaw with great care."),
sp(.35,.55,.12,"Crooked birches","Twisted pale trunks lean in the foreground, far from any ideal tree. Their bent forms add to the honesty and tenderness of the view.")])

A('Q2786992','en:View of the Village',"""A young woman in a white dress sits under a pine and looks towards us, with a sunlit village and river valley spread out behind her.
Frédéric Bazille painted this in 1868 near Montpellier; the village is Castelnau-le-Lez. It develops the idea of his earlier picture of a girl in a pink dress, using dark foliage to frame the view and focus the eye. Bazille, a friend of Monet and Renoir, was killed in the war of 1870. The canvas is in the Musée Fabre.""",[
sp(.52,.55,.12,"The sitter","Turning from the view with a serious, direct look, she holds herself quite still. Her dark hair and red ribbon are crisply set against the bright distance."),
sp(.42,.75,.18,"White dress","The full skirt with its fine red stripes is painted in clear outdoor light and coloured shadow, a problem that interested the young painters of his circle."),
sp(.35,.18,.2,"The village","Pale houses and tiled roofs climb the opposite slope under a blue sky. Broad, simple touches give the heat and clarity of the south of France."),
sp(.75,.3,.16,"Pine trunk","The slender tree divides the composition and casts shade over the foreground, separating the cool place where she sits from the glare beyond. Its needles make a dark fringe.")])

A('Q2701637','en:Scene at the Signing of the Constitution of the United States',"""Delegates fill a hall with tall windows and a chandelier, and face a platform where George Washington stands beneath a group of flags.
Howard Chandler Christy completed this very large canvas in 1940. It imagines the signing in Philadelphia on 17 September 1787, and the painter based many likenesses on earlier portraits. It hangs in the United States Capitol in Washington and has become one of the most familiar images of the founding of the country. The scene is bright, formal and crowded with portraits.""",[
sp(.76,.35,.1,"Washington","Tall in a dark suit, he stands above the others, calm and upright. The whole crowd of heads and gestures is arranged to lead the eye towards him."),
sp(.45,.65,.16,"Signing table","Men gather around the documents, some writing and others waiting their turn. The act of putting names to paper is the centre of the story."),
sp(.83,.14,.13,"Flags","A cluster of banners rises behind the platform. Their red, white and blue give a patriotic flourish that the sober room itself would not supply."),
sp(.22,.14,.14,"Chandelier","The glittering fitting hangs before the tall curtains, catching the light. It helps to set the gathering in an elegant public room of the period."),
sp(.22,.6,.2,"Delegates","Rows of seated and standing men in powdered hair talk, listen or turn towards the viewer, each given an individual face. The result is a lively group portrait.")])

A('Q3211036','en:The Birth of Venus (Gérôme)',"""A nude young woman stands on a crest of white foam above the sea, lifting her long auburn hair, under a pale sky filled with birds and little winged figures.
Jean-Léon Gérôme painted this in 1890, when academic painters still returned often to the birth of the goddess of love. The smooth finish and sculptural pose reflect his interest in carved figures, for he worked as a sculptor too. It was sold at auction in 1991 and is in private hands. The colour is cool and pale.""",[
sp(.53,.33,.14,"Venus","Weight on one leg and head inclined, the goddess takes the curving pose of an antique statue. Her skin is painted with a marble like smoothness."),
sp(.68,.3,.13,"Flowing hair","A heavy mass of reddish hair falls down one side to her hips. She raises it with one hand, a gesture long associated with Venus rising from the water."),
sp(.5,.88,.18,"Sea foam","She seems to stand on the breaking wave itself. Ancient accounts told that the goddess was born from the foam of the sea. The waves spread around her."),
sp(.2,.35,.18,"Winged attendants","Small cupids and white doves swirl faintly in the sky, scattering gifts. Painted almost as part of the clouds, they celebrate her arrival. Their forms are very soft.")])

A('Q4179284','en:The Pearl and the Wave',"""A nude woman lies stretched along a rocky shore, looking back over her shoulder, while breakers roll in behind her.
Paul Baudry painted this in 1862, and it attracted much curiosity and argument. The title compares the pale body to a pearl cast up by the sea, a subject that lets the painter present a nude as part of nature and myth. It appeared in the same period as other celebrated academic Venuses. The canvas is now in the Prado in Madrid. Its finish is extremely smooth.""",[
sp(.12,.35,.13,"Backward glance","With one arm raised over her head, she peeps out at the viewer with half closed eyes. This knowing look was a large part of the picture's notoriety."),
sp(.55,.6,.25,"Reclining figure","The long body forms an unbroken curve from one end of the wide canvas to the other, smooth and luminous against the dark, wet stones."),
sp(.78,.2,.18,"The breaking wave","Churning blue water and white spray rise behind her. Their rough texture is the opposite of the polished flesh and makes it appear all the more delicate."),
sp(.3,.85,.2,"Rocks and shells","The foreground is painted with close attention to pebbles and weed, giving a solid and believable ground to an imaginary scene. They lie close to the viewer.")])

A('Q7733565','en:The Favourites of the Emperor Honorius',"""A young ruler sits on a throne feeding pigeons on a rich carpet, while a group of officials bow and wait at a distance.
John William Waterhouse painted this around 1883. Honorius ruled the western Roman empire at a time of crisis, and an old story told that he cared more for his birds than for the fate of Rome. The empty floor between him and his councillors sets out that neglect at a glance. It is in the Art Gallery of South Australia. The quiet scene carries a sharp judgement.""",[
sp(.22,.55,.14,"Honorius","Wrapped in dark embroidered robes, the emperor leans down towards his birds with complete attention. He does not spare a glance for those who need his decision."),
sp(.5,.82,.2,"The pigeons","Plump birds strut and peck across the patterned rug and perch on the furniture. They, not the statesmen, are the favourites of the title."),
sp(.75,.5,.18,"Waiting officials","Men in pale robes stoop and murmur together, unwilling to interrupt. Their bowed backs express both ceremony and helplessness. They seem to have waited long."),
sp(.53,.35,.11,"Attendant","A young figure in light clothing raises an arm, standing between the throne and the petitioners, apparently holding them back or announcing them. The figure stands very upright."),
sp(.12,.2,.13,"Gilded bird house","An elaborate cage like a small temple stands behind the throne, a costly home for creatures that absorb the ruler's care. Birds perch around it.")])

A('Q17300273','en:Lady Godiva (John Collier)',"""A young woman rides naked through an old town on a white horse draped in red, her head bowed and long hair falling about her.
John Collier painted this around 1897. According to a legend with no firm historical basis, Godiva rode through Coventry so that her husband would lift a heavy tax from the people, who kept indoors so as not to see her. The painting was left to a public body and came to the Herbert Art Gallery in Coventry. The mood is hushed and grave.""",[
sp(.68,.25,.14,"Godiva","With lowered eyes she shows modesty and resolve. The painter presents her ordeal as solemn and private, not as a display for the viewer."),
sp(.25,.25,.17,"White horse","The pale animal steps forward with arched neck, adorned with a studded red bridle. Its bulk and whiteness balance the slender rider. Its mane is carefully brushed."),
sp(.55,.75,.22,"Red caparison","A sweeping cloth embroidered with golden lions covers the horse almost to the ground. It supplies the great blaze of colour in the picture."),
sp(.9,.2,.16,"Empty street","Stone arches and timbered houses stand silent with no face at any window. The deserted town keeps to the story of the people's respect.")])

A('Q23922','en:Woman with a Mirror',"""A young woman combs out a long tress of golden hair while a man behind her holds two mirrors, one before her and one at her back.
Titian painted this around 1515. It passed from the Gonzaga collection at Mantua to Charles the First of England and then to Louis the Fourteenth of France. Whether it shows a particular couple has been much discussed; it is above all a study of beauty, soft light and reflection. The canvas is in the Louvre. The mood is calm and intimate.""",[
sp(.5,.3,.14,"Her face","Turning her eyes towards the glass, she regards herself with calm interest. The warm, blended modelling of skin is a mark of the painter's early manner."),
sp(.34,.55,.14,"Golden tress","She holds a loose lock of hair between her fingers. The shimmering strands were especially admired in Venetian painting of the period. It falls in soft waves."),
sp(.77,.25,.17,"Round mirror","A large convex glass behind her reflects her back and the dim room. It lets the painter suggest more than one view of the figure at once."),
sp(.12,.25,.14,"Bearded man","Half hidden in shadow, he bends to angle the mirrors for her. His dark, attentive presence sets off the brightness of her shoulders and blouse."),
sp(.82,.9,.13,"Ointment jar","Her hand rests on a small pot on the ledge, one of the items of her dressing table that hint at thoughts of passing beauty.")])

A('Q32496','en:Bathsheba at Her Bath',"""A nude woman sits on a draped couch holding a letter, lost in thought, while an old servant dries her foot.
Rembrandt finished this life size canvas in 1654. The story is from the second book of Samuel: King David saw Bathsheba bathing and sent for her, and afterwards had her husband killed. Rembrandt shows neither king nor palace but the woman's troubled reflection. The model is often thought to be Hendrickje Stoffels, the painter's companion. It is in the Louvre. The mood is quiet and troubled.""",[
sp(.63,.25,.12,"Downcast face","Her head tilts and her eyes look at nothing. The quiet, melancholy expression suggests that she is weighing a summons she can hardly refuse."),
sp(.63,.43,.1,"The letter","The folded paper in her hand stands for the king's message. The Bible does not mention it, but it lets one object carry the whole dilemma."),
sp(.2,.75,.16,"Old servant","Crouched in shadow, a woman attends to Bathsheba's foot. Her everyday task continues while a decision of great consequence hangs overhead. Her own face is lined and patient."),
sp(.6,.6,.2,"The body","Painted without idealisation, with weight and warmth, the figure has been praised for being sensual and deeply sympathetic at the same time. The light falls fully upon it."),
sp(.3,.55,.18,"Golden cloth","A heavy brocade robe lies behind her, built up in thick paint. It hints at royal luxury in the dark surrounding space. Its texture is rich and deep.")])

A('Q325267','en:Moses Breaking the Tablets of the Law',"""A bearded prophet raises two dark stone tablets high above his head, filling the canvas against a rocky brown ground.
Rembrandt painted this in 1659. In the book of Exodus, Moses comes down from the mountain with the commandments, finds the people worshipping a golden calf and breaks the stones in anger. His face here has also been read as grave and sorrowful, and some think he is presenting the second tablets. The work is in Berlin. The colour is deep, warm and restrained. The focus is on one man.""",[
sp(.5,.17,.2,"The tablets","The upper stone bears Hebrew letters in gold, painted clearly enough to be read. The dark slabs form a solid block above everything else."),
sp(.5,.55,.14,"The face","Furrowed and weary, with eyes looking down, the prophet shows more grief than fury. This inwardness is characteristic of the painter's later figures. The beard is broadly painted."),
sp(.65,.38,.13,"Raised arms","The sleeves and hands lift the heavy load in a gesture frozen just before action, which leaves the outcome hanging in the balance. His grip is firm."),
sp(.5,.85,.22,"Broad brushwork","The robe and rocks are laid in with thick, rough strokes in tones of brown and gold, so that figure and mountain seem made of one substance.")])

A('Q598913','en:Mond Crucifixion',"""Christ hangs on a tall cross while two angels catch his blood in chalices, and Mary, John, Jerome and the Magdalene stand or kneel below.
Raphael painted this around 1502 to 1503 for a chapel in a church at Città di Castello, when he was about twenty. The calm symmetry and graceful figures are so close to his teacher Perugino that it might pass for that master's work, but the young painter signed it. It is in the National Gallery, London. The colours are clear and bright.""",[
sp(.48,.28,.14,"Christ","The body is painted without violent suffering, the head gently inclined. The image was meant to invite steady prayer and to recall the bread and wine of the Mass."),
sp(.24,.38,.15,"Angels with chalices","Balanced on small clouds, with fluttering ribbons, they collect the blood from hands and side. Their poses mirror one another like dancers. They seem weightless in the air."),
sp(.3,.8,.14,"Saint Jerome","Kneeling with a stone in his hand, the hermit looks up. The altarpiece was made for a chapel dedicated to him, which explains his place here."),
sp(.68,.8,.14,"Mary Magdalene","On her knees in rich dress, she raises her face to the cross, a figure of devotion offered to the worshipper as an example."),
sp(.5,.08,.16,"Sun and moon","Both appear together in the sky beside the inscription, a traditional sign of the darkness and cosmic importance of the hour. They flank the top of the cross.")])

A('Q2059447','en:The Misanthrope (Bruegel)',"""A hooded old man in a long dark cloak walks with clasped hands, while a small figure inside a glass globe cuts the cord of his purse.
Pieter Bruegel the Elder painted this in 1568, in tempera on canvas, in a circle within a square. The words below say that because the world is so faithless, he goes into mourning. Yet by turning his back on it he does not escape it: it follows and robs him. The work is at Capodimonte in Naples. The colours are pale and restrained.""",[
sp(.38,.35,.17,"The mourner","With lowered eyes and a sour mouth, he wraps himself in his own gloom. He does not see what is happening behind or what lies ahead."),
sp(.66,.62,.15,"The world as thief","A barefoot man in a sphere topped by a cross reaches forward with a knife. This orb was a common emblem of the world."),
sp(.3,.8,.14,"Thorns underfoot","Sharp spikes are strewn on the path just ahead of the walker. Absorbed in his thoughts, he is about to step on them. The risk adds a note of irony."),
sp(.78,.35,.17,"Shepherd and mill","In the distance a shepherd tends his flock near a windmill, quietly doing his work, an example set against the man who withdraws. The land around is flat and bare."),
sp(.5,.92,.2,"Inscription","Lines in Flemish at the bottom explain the figure's grief and give the image the directness of a printed proverb. The lettering is Gothic.")])

A('Q2528477',"en:Witches' Sabbath (The Great He-Goat)","""A great black goat in a cloak sits before a huddle of figures with staring eyes and gaping mouths, most of them old women.
Francisco Goya painted this between about 1820 and 1823 on a wall of his house near Madrid, one of the Black Paintings made when he was in his seventies, deaf and unwell. It was later moved to canvas, losing part of its width. It has been read as an attack on superstition and on the power that feeds on it. It is in the Prado.""",[
sp(.21,.45,.13,"The goat","Seen as a dark silhouette with horns and beard, the devil presides in profile. His featureless shape is more menacing than any detailed monster."),
sp(.48,.6,.14,"Huddled crowd","Faces are pushed together, rolling their eyes in fear or rapture. Brushed with violent speed, they lose their individuality and become a single mass."),
sp(.47,.75,.1,"Woman in white","A figure in a pale hood sits with her back partly to us close to the goat. Her light garment catches the eye among the browns and blacks."),
sp(.9,.6,.12,"Seated young woman","Apart at one end, with a muff and veil, she sits upright and watches. She may be a newcomer awaiting admission to the company.")])

A('Q2528741','en:Christ Crucified (Velázquez)',"""A pale body hangs on a wooden cross against a plain dark green ground, head bowed and half hidden by falling hair.
Velázquez painted this around 1632 for the nuns of the convent of San Plácido in Madrid. There are no mourners, soldiers or landscape, only the figure, drawn with calm anatomical truth. Each foot has its own nail, following a type recommended by his teacher and father in law Pacheco. It has become the most famous religious image in Spain and is in the Prado.""",[
sp(.5,.18,.14,"Bowed head","The hair falls forward over half the face, so that one eye and cheek are lost in shadow. This simple device gives the image its intense privacy."),
sp(.5,.45,.15,"Serene body","Smooth and quietly lit, the torso shows very little blood or strain. The dignity of the figure encourages contemplation rather than horror. The pose is calm and upright."),
sp(.5,.07,.13,"Inscription board","At the top of the cross a tablet bears the title given to Jesus in three ancient languages, as described in the Gospel of John."),
sp(.5,.85,.12,"Two nails","The feet rest side by side on a small support, each pierced separately. This gives the body a balanced, restful stance. The wood grain is plainly shown.")])

A('Q2915406','en:Broadway Boogie Woogie',"""A white square is crossed by yellow lines that are broken into small blocks of red, blue and grey, with larger rectangles set between them.
Piet Mondrian painted this in 1942 and 1943 in New York, where he had moved in 1940. He abandoned the black lines of his earlier grids and let colour itself move. The pattern echoes the streets of Manhattan and the lively rhythm of boogie woogie music, which he loved. It belongs to the Museum of Modern Art. The result is lively and ordered at once.""",[
sp(.42,.42,.18,"Pulsing lines","Little squares of different colours follow one another along the yellow bands. The eye jumps from one to the next, much as the ear follows a repeating beat."),
sp(.7,.25,.14,"Stacked blocks","A larger shape in red, blue and yellow interrupts the network like a building or a loud chord, with smaller rectangles nested inside it."),
sp(.6,.75,.2,"White fields","Broad areas of white give room between the busy strips. Their varied proportions keep the design in balance without any exact symmetry. They vary in size."),
sp(.15,.6,.16,"Flat colour","Only primary colours, with grey and white, are used, laid on without modelling or depth, following principles the artist had held for many years.")])

A('Q2665840','en:Pietà (Titian)',"""Before a stone niche the Virgin holds her dead son, while Mary Magdalene cries out on one side and an old man kneels on the other.
This is Titian's last painting, begun around 1575 for the church where he hoped to be buried. It was unfinished at his death in 1576, during an outbreak of plague, and Palma Giovane completed it. The colours are subdued and the paint rough and flickering. It is in the Accademia in Venice. The mood is solemn and deeply personal.""",[
sp(.48,.72,.15,"Mother and son","Mary bends over the pale body in her lap with quiet sorrow. The group is small beneath the great architecture, which makes it seem all the more alone."),
sp(.24,.58,.14,"Mary Magdalene","Striding forward with an arm flung out and mouth open, she is the one violent movement, calling the viewer to share her grief. Her hair streams behind her."),
sp(.68,.77,.13,"Kneeling old man","Nearly bare and bowed close to Christ's hand, he is often thought to be a self portrait of the aged painter seeking mercy. His bald head catches the light."),
sp(.45,.25,.17,"Stone niche","A heavy arch with a glowing half dome frames the scene like a chapel. Its rugged blocks are painted in broken, shimmering touches. Its interior glows like mosaic."),
sp(.86,.45,.13,"Statue and cross","A carved figure holding a large cross stands on a lion headed base, matched by a prophet on the other side. Another lion head sits opposite.")])

A('Q429753','en:The 1821 Derby at Epsom',"""Four racehorses with jockeys fly across a green down, legs stretched fore and aft, under a heavy, dark sky.
Théodore Géricault painted this in 1821 while visiting England. Horses fascinated him all his life. The flying gallop shown here, with all four legs extended, does not occur in nature, as photography later proved, but it conveys speed with great force and was a familiar convention of sporting prints. The canvas is in the Louvre. The colours are fresh, strong and clear, and the composition is very simple.""",[
sp(.3,.55,.16,"Leading horse","Neck thrust out and legs spread wide, the chestnut seems to skim above the turf. Its stretched outline sets the rhythm for the others."),
sp(.45,.47,.12,"Jockeys","The riders crouch in bright silks, holding reins and whips. Their small, tense figures give scale and colour to the rush of the animals."),
sp(.5,.18,.28,"Storm sky","Masses of blue grey cloud fill the upper half. The threatening weather adds drama and makes the lit horses and grass stand out. They loom above."),
sp(.92,.42,.1,"Finishing post","A thin pole rises at the edge of the course. It gives the gallop a goal and tells us that the outcome is about to be decided. It stands against the dark cloud.")])

A('Q871812','en:The Lament for Icarus',"""A young man lies dead across a rock, still strapped to enormous brown wings, while sea nymphs gather about him in the evening light.
Herbert Draper painted this in 1898. In the Greek story Icarus flew too near the sun on wings of feathers and wax and fell into the sea. The nymphs are the painter's addition. The wings are modelled on the plumage of birds of paradise. The work won a gold medal in Paris and is in the Tate. The colour is warm and glowing.""",[
sp(.38,.45,.15,"Icarus","His head has fallen back and his bronzed body lies limp. The darkened skin suggests the heat of the sun that destroyed him. His eyes are closed."),
sp(.3,.2,.2,"The great wings","Long feathers spread behind and above him in warm golden browns. They dominate the canvas and recall the ambition that carried him too high."),
sp(.6,.38,.14,"Mourning nymph","A pale figure leans over him holding a lyre and gazes down. Her tenderness turns the warning of the myth into an elegy. Another companion gazes beside her."),
sp(.62,.82,.13,"Nymph in the water","Half risen from the sea, another reaches towards the rock. Her wet, pale back catches the light at the foot of the picture. Ripples spread around her."),
sp(.82,.15,.15,"Evening cliffs","Sunlit rock glows across the water as the day ends, a quiet backdrop that deepens the mood of loss. The water lies still below them.")])

A('Q924655',"en:Saint Mark's Body Brought to Venice","""Men carry a heavy corpse across a paved square beneath a dark red sky, while figures flee into the arcades.
Tintoretto painted this between 1562 and 1566 for the great hall of the Scuola Grande di San Marco, a Venetian charitable brotherhood. It shows Christians rescuing the body of their patron saint from Alexandria, where a sudden storm scatters those who meant to burn it. The relics were later taken to Venice. The canvas is in the Accademia. The effect is dramatic and very strange.""",[
sp(.75,.65,.17,"The bearers","Straining under the weight, they hold the saint's foreshortened body towards us. Their solid forms stand firmly in the foreground while all else dissolves."),
sp(.22,.5,.16,"Ghostly fugitives","Thin, pale figures run for shelter under the arches, painted with a few rapid strokes. They seem blown away by the storm. They look almost transparent."),
sp(.5,.15,.2,"Lurid sky","Clouds of deep red and black hang over the square, lit by flashes. The weather is presented as the miracle that saves the body."),
sp(.5,.4,.14,"Deep perspective","The lines of pavement and colonnade race back to a distant building. This steep space draws the viewer in and heightens the sense of haste."),
sp(.68,.41,.12,"The camel","An animal's head appears behind the group, a touch that places the event in Egypt and helps to load the precious burden. Its rider or keeper is nearly hidden.")])

A('Q1000128','en:The Bohemian (Bouguereau)',"""A barefoot young woman sits on a stone bench by the Seine, a violin on her lap and hands clasped, with Notre Dame faint in the haze behind.
William Bouguereau painted this in 1890. The subject of a wandering musician lets him set his polished, idealised manner against a real Paris view. She meets the viewer quietly, and the instrument goes unplayed. The canvas is now in the Minneapolis Institute of Art. The colouring is soft and hazy, and the finish is smooth and precise throughout the picture.""",[
sp(.5,.25,.16,"Direct gaze","Dark eyes under loose black hair look steadily out. The face is finished with porcelain smoothness and gives the sitter a grave, reserved dignity."),
sp(.45,.58,.13,"Clasped hands","She presses one hand on her knee and rests the arm across her thigh, keeping the violin steady without holding it to play. Her arm looks relaxed."),
sp(.5,.45,.15,"Shawl and dress","A worn reddish shawl and a plain grey skirt fall in carefully drawn folds. Their muted colours mark her poverty while remaining harmonious. A thin bow lies nearby."),
sp(.8,.18,.17,"Notre Dame","The cathedral appears across the river as a soft violet shape. It fixes the place and gives a sense of the great city around her."),
sp(.45,.92,.14,"Bare feet","Resting on the stone, they are painted with the same precision as the face, a favourite sign of rustic or wandering life in his work.")])

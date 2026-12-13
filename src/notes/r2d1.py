import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q9402747','en:The Adoration of the Shepherds (La Tour)',"""Five adults gather around a swaddled infant lying in straw, their faces lit by a candle that one of them shields with his hand.
Georges de La Tour painted the canvas around 1644. The Gospel of Luke tells how shepherds came to see the newborn Jesus, but the painter leaves out stable, star and angels. Only the hushed attention of the company and the glow on their faces mark the event as sacred. The plain, solid figures are like villagers of his native Lorraine. The Louvre bought the picture in 1926.""",[
sp(.53,.76,.13,"The sleeping child","Tightly wrapped in white bands, the baby lies on straw and reflects the light back more brightly than anything else. A lamb beside the crib noses gently toward him."),
sp(.18,.45,.17,"Mary at prayer","Dressed in a broad red gown, the young mother joins her hands and looks down. The simple mass of colour sets her apart from the earth tones around."),
sp(.67,.48,.11,"Shielded candle","The old man at the side holds a candle and screens it with his hand. His fingers show dark against the flame, while its light spills onto the child and the faces."),
sp(.62,.3,.13,"Woman with a bowl","A visitor in a white headdress carries an earthenware dish of food. Such a homely gift keeps the scene close to the customs of country people.")])

A('Q14940739','en:Saint Sebastian Tended by Saint Irene (La Tour)',"""Four women surround the fallen Sebastian at night: one holds a torch and takes his wrist, another weeps, a third clasps her hands.
Georges de La Tour painted this about 1649. It is one of his largest known pictures and his most ambitious composition. According to legend the saint, shot with arrows on the emperor's order, was found still alive and nursed by Irene. He was invoked against plague. The canvas came to light in 1945 in the parish church of Bois-Anzeray and was acquired for the Louvre.""",[
sp(.27,.82,.22,"The wounded saint","Sebastian lies flat across the foreground with a single arrow in his body. The wound is shown without blood or struggle, in complete stillness."),
sp(.18,.2,.1,"Torch","The tall flame is the only source of light. It picks out faces and hands and leaves the rest of the large canvas in deep shadow."),
sp(.35,.47,.12,"Irene","Holding the torch, she bends and feels for a pulse at the young man's wrist. Her calm concentration turns grief into practical care. The torchlight falls warmly across her face."),
sp(.8,.14,.12,"Weeping woman","At the back a figure presses a cloth to her face. Each of the women responds differently, from sorrow to prayer to action. Her face is almost entirely hidden from view.")])

A('Q14940735','en:Job Mocked by his Wife',"""A tall woman in a red dress and white apron bends over a nearly naked old man who sits on a low seat and looks up at her by candlelight.
La Tour painted the canvas at some time between 1620 and 1650. In the Book of Job, a man who has lost children, wealth and health is urged by his wife to curse God and die, but he keeps his faith. The work was once thought to be Italian; it was returned to La Tour in 1922, and cleaning in 1972 revealed his signature. It belongs to the museum at Épinal.""",[
sp(.3,.4,.11,"The candle","Held in the woman's hand, the flame lights the space between the two. Its steady glow gives the confrontation an intimate, almost quiet tone."),
sp(.62,.55,.18,"Job","His thin body is folded on the seat, hands clasped. He lifts his face with an expression of patience or weary questioning. His beard and bare skin catch the warm light."),
sp(.3,.2,.2,"The towering wife","Bent to fit within the frame, she fills the height of the picture. Her size expresses the pressure that her words put upon him."),
sp(.6,.8,.18,"Poverty","Bare legs and feet on a plain floor tell of the loss of everything. The painter needs very few objects to show ruin. Red and brown shades unite the whole scene.")])

A('Q14940736','en:The Hurdy-Gurdy Player',"""An old blind beggar sits singing with a hurdy-gurdy on his lap, his mouth open and his legs crossed, a red hat lying at his feet.
La Tour neither signed nor dated this canvas, which belongs to the first part of his career, probably between 1620 and 1625. The hurdy-gurdy, sounded by a wheel turned by hand against its strings, was the instrument of street singers. The painter records the man's worn face and clothes with a realism meant to stir compassion. It is one of the chief works of the museum in Nantes.""",[
sp(.45,.18,.13,"Singing face","Closed, sightless eyes and an open mouth show the man in mid song. The wrinkled skin and thin hair are described without any softening."),
sp(.57,.42,.14,"The instrument","Keys, crank and painted wooden case are rendered in close detail. The hand on the handle keeps the wheel and the tune going. Its worn wood gleams softly."),
sp(.57,.93,.14,"Red hat","Laid on the ground, probably to receive coins, it gives a flash of colour among greys and browns. Its curling ribbon or strap shows up sharply against the dull floor."),
sp(.35,.72,.15,"Worn clothes","Loose breeches, white stockings and scuffed shoes are painted with care. The crossed legs give a jaunty touch to a hard life. Stones and a plain wall make up his bare surroundings.")])

A('Q18564687','fr:La Madeleine à la flamme filante',"""A young woman sits in profile with her chin on her hand, gazing at the flame of an oil lamp, a skull resting on her knees.
La Tour painted this Penitent Magdalen around 1638. The lamp is a simple glass of water and oil with a floating wick. Books, a cross and a knotted cord of penance lie on the table. Mary Magdalen, who was believed to have turned from worldly pleasure to a life of repentance, was a favourite subject in Catholic Europe at the time. The canvas is in the Los Angeles County Museum of Art.""",[
sp(.66,.31,.13,"Smoking flame","The long, wavering tongue of fire rises from the glass. It burns itself away as it gives light, an image of a passing life."),
sp(.53,.57,.12,"Skull on her knees","Her fingers rest lightly on the bone as though it were a familiar companion. It keeps the thought of death close. The curve of the bone is softly lit from above."),
sp(.4,.25,.14,"Lost in thought","The long dark hair falls down her back while her eyes stay fixed on the light. Nothing disturbs her reflection. Her white blouse slips from her shoulder into the warm glow."),
sp(.8,.38,.14,"Books and cross","The volumes and the simple wooden cross stand for reading and prayer, the tools of her new way of living. A red cloth skirt beneath them glows faintly in the lamplight.")])

A('Q107445209','fr:Les Mangeurs de pois',"""An old man and an old woman stand side by side, each eating peas from a bowl, against a plain grey background.
La Tour painted this double portrait around 1622 to 1625. Their patched clothes and the fact that they eat on their feet, without setting down their things, have suggested that the food was given as alms. The painter observes poverty closely and without mockery or pity. The strong, clear light belongs to his early daytime pictures. The Gemäldegalerie in Berlin bought the canvas in 1976.""",[
sp(.34,.3,.14,"The old woman","She lifts a few peas to her mouth and looks out warily. The white cloth on her head is painted with crisp folds. Her other hand holds the bowl close against her body."),
sp(.67,.3,.16,"The old man","His head is bent over the bowl and his eyes are lowered. The bald brow and grey beard are lit with great precision. His beard reaches his chest."),
sp(.38,.68,.12,"Bowls of peas","The small yellow grains are picked out one by one. This humble meal is the whole subject and receives full attention. The hands that hold them are rough and work worn."),
sp(.8,.45,.16,"Cloak and satchel","A white cloth over the shoulder and a red coat suggest a traveller who carries what he owns with him. A staff or strap adds to the sense of life on the road.")])

A('Q5701552','en:Apollo and Marsyas (Ribera)',"""The god Apollo, wrapped in a billowing pink cloak, kneels over the satyr Marsyas, who lies bound on his back and cries out.
Ribera painted this version in 1637; others are in Naples. In the myth, Marsyas challenged Apollo to a contest of music, lost, and was flayed as punishment. The painter stresses the contrast between the god's calm, smooth beauty and the victim's anguish, using the strong light and shadow that he took from Caravaggio. The canvas belongs to the Royal Museums of Fine Arts in Brussels.""",[
sp(.37,.25,.15,"Calm Apollo","Crowned with laurel, the god bends to his task with an untroubled face. His composure makes the punishment all the more disturbing. He seems to work without any anger at all."),
sp(.3,.75,.17,"Cry of Marsyas","The satyr's head is thrown back toward the viewer, upside down, with open mouth. It is the most direct expression of pain. The bound limbs stretch across the ground behind him."),
sp(.3,.1,.2,"Billowing cloak","The rose-coloured drapery sweeps upward like a sail. It gives movement and splendour to the figure of the god. Its vivid colour stands out against the dark tree and sky."),
sp(.87,.55,.14,"Terrified satyrs","At the side, companions of Marsyas watch in horror. Their reaction guides our own feelings about what is happening. One clutches at his head as if unable to bear the sight.")])

A('Q6118296','fr:Saint André (Ribera)',"""An old man, bare to the waist, stands against a dark ground beside a wooden cross, with a fishing hook and fish in his hand.
Ribera painted Saint Andrew around 1631. The apostle was a fisherman before he followed Christ, and tradition holds that he died on a cross. The painter gives him the body of an elderly model, with sunken chest, loose skin and white beard, described with unsparing honesty. Light from one side raises the figure out of shadow. The canvas is in the Prado.""",[
sp(.5,.22,.14,"Weathered face","The furrowed brow and grey beard are built up with textured paint. The saint looks out with a tired, searching gaze. Light catches the bridge of the nose and the forehead."),
sp(.45,.52,.2,"Aged body","Ribs and wrinkles are shown frankly. The painter finds dignity in the flesh of an old working man. The white cloth at his waist is the brightest patch below."),
sp(.85,.3,.2,"The cross","The rough timber rises at the side and recalls the manner of his death. It is his usual emblem. His hand rests against it with quiet familiarity."),
sp(.1,.93,.12,"Hook and catch","A fish on a line refers to his first trade and to the call to become a fisher of men. The small detail is easy to miss in the shadow.")])

A('Q17652393','en:Drunken Silenus (Ribera)',"""The fat, naked Silenus reclines on a cloth and raises his cup to be refilled, among satyrs, the god Pan and a braying ass.
Ribera painted this large canvas in 1626 in Naples; he signed it on a paper at the lower edge. In classical myth, Silenus was the old companion and teacher of Bacchus, god of wine. Instead of an ideal nude, the painter shows a heavy, sagging body in harsh light, a challenge to polite taste. The work hangs in the Capodimonte museum.""",[
sp(.6,.66,.18,"Silenus","Stretched at full length with his great belly in the light, he grins toward the viewer. The realism is bold, comic and a little unsettling."),
sp(.48,.26,.12,"Wine pouring","A figure behind tips a wineskin over the raised cup. The action keeps the revel going without pause. Another companion leans in close to watch the cup fill."),
sp(.82,.18,.12,"Pan and the ass","Horned faces and the head of a donkey crowd the upper side. The animal's bray seems to add noise to the party. Grinning satyrs press round from behind."),
sp(.12,.93,.13,"Snake and signature","A serpent bites at a paper bearing the painter's name. The detail may allude to envy attacking his art. The artist thus signs his work inside the story itself.")])

A('Q15906986','en:Isaac and Jacob',"""The blind Isaac sits up in bed and feels the arm of his son Jacob, while Rebekah stands behind the young man.
Ribera painted the wide canvas in 1637. Genesis tells how Jacob, urged on by his mother, covered his arm with a sheepskin to pass for his hairy brother Esau and so obtain their father's blessing. The painter shows the tense instant of the test. The picture was in the royal palace in Madrid by 1734, survived the fire of that year and has been in the Prado since the nineteenth century.""",[
sp(.64,.55,.11,"The touch","The old man's fingers probe the covered forearm. Everything depends on whether his hands will be deceived. The woolly skin tied there is meant to feel like Esau's arm."),
sp(.7,.25,.15,"Blind Isaac","His closed, sightless face turns forward as he concentrates on what he feels. The white beard stands out against red. Heavy red curtains hang behind the bed and frame him."),
sp(.45,.42,.13,"Jacob","The young man in blue leans in and looks out anxiously, sharing his secret with the viewer. His bright tunic sets him apart from the older figures."),
sp(.2,.25,.12,"Rebekah","The mother who planned the trick watches from behind, one hand near her son. Her presence urges him on. Her plain dress and headcloth sink back into the shadowed wall.")])

A('Q3947170','fr:Saint Janvier sortant indemne de la fournaise',"""Saint Januarius walks unharmed out of a furnace in his bishop's robes, looking up to cherubs, while soldiers and bystanders reel back in terror.
Ribera painted this altarpiece in oil on copper, dated 1646, for the Royal Chapel of the Treasure of San Gennaro in Naples cathedral. Januarius, a bishop martyred in the persecutions of the early fourth century, is the patron of the city, and the legend says that fire could not hurt him. The bright sky and pale colour show the painter's later, lighter manner.""",[
sp(.66,.5,.13,"The bishop","With mitre and golden cope, the saint advances calmly, hands bound and eyes raised. He is untouched by smoke or flame. His tall figure rises clearly above the heads around him."),
sp(.67,.14,.18,"Cherubs","A cluster of small angels tumbles from the upper corner. Their presence explains the miracle as help from heaven. They hover in pale light, twisting and turning in the air."),
sp(.22,.72,.2,"Panic","Figures fall, twist and throw up their arms in every direction. The turmoil sets off the saint's composure. Weapons and staves cross at sharp angles in the confusion."),
sp(.35,.35,.2,"Open sky","A wide blue space with light clouds fills much of the upper part, rare in the painter's earlier, darker work. The blue makes the figures below stand out all the more.")])

A('Q3937595','en:Portrait of Lorenzo Cybo',"""A richly dressed man with a red feathered hat stands holding a great sword, while a young page looks up beside him.
Parmigianino painted the portrait in 1524 during his stay in Rome, and it is among the works that Vasari recorded from that time. Lorenzo Cybo was a captain of the papal guard and brother of a cardinal. An inscription added later gives his titles and age. The green foliage, the weapons and the costly clothes present him as soldier and lord. It is in the Danish National Gallery.""",[
sp(.6,.22,.14,"Feathered hat","The broad red cap with its plume frames a bearded face. The sitter looks out with reserve and authority. His red plume is one of the brightest touches in a dark picture."),
sp(.12,.38,.14,"The sword","The large weapon rests in his hand and against his shoulder. It announces his military office. Its long hilt and blade cut diagonally across one side of the composition."),
sp(.12,.77,.14,"Young page","The boy gazes upward with an open, lively face. His small figure makes the master seem all the grander. His striped sleeves add a lively pattern at the lower corner."),
sp(.62,.55,.2,"Fur and silk","A dark cloak with a fur collar opens on a deep red doublet. The textures are painted with refined skill. A belt and pale cuffs break up the broad dark shapes.")])

A('Q3937542','en:Portrait of Galeazzo Sanvitale',"""A bearded nobleman in a red cap sits facing the viewer, holding up a medal, with polished armour behind him.
Parmigianino painted the portrait in 1524, the date written on its back, while working for the Sanvitale family at their castle of Fontanellato, before he left for Rome. Galeazzo Sanvitale was a commander of soldiers, and the artist also decorated a small room there for his wife, Paola Gonzaga. The picture later passed to the Farnese collections. It is now in the Capodimonte museum. The sitter is shown with striking confidence.""",[
sp(.57,.32,.15,"Level gaze","The sitter looks straight out with cool intelligence. The long beard and red cap make a strong, memorable shape. Green leaves behind him set off the warm skin and cap."),
sp(.2,.3,.18,"Armour","The gleaming helmet and plates refer to his life as a soldier. Their reflections show the painter's delight in shining surfaces. The metal pieces are stacked like a trophy at his side."),
sp(.46,.77,.09,"The medal","In his gloved hand he holds a small disc marked with a sign whose meaning has been much discussed. It invites the viewer to puzzle it out."),
sp(.62,.85,.13,"Ringed hand","A bare hand with a ring rests over the carved rail of the chair, close to the surface of the picture, as if almost within our reach.")])

A('Q3689725','en:The Conversion of Saint Paul (Parmigianino)',"""A white horse rears high above a bearded man who has been thrown to the ground and lifts his face toward a burst of light.
Parmigianino painted the canvas in 1527. The Acts of the Apostles tell how Saul, a persecutor of Christians, was struck down on the road to Damascus and became Paul. The painter makes the event into an elegant display of twisting forms, with a horse of fantastic grace. The work was in Parma, then Spain, and reached Vienna in the eighteenth century.""",[
sp(.5,.22,.2,"Rearing horse","The pale animal with its long curved neck and decorated coat fills the upper half. It is as much ornament as beast. Its mane and tail stream as though blown by a sudden wind."),
sp(.32,.65,.15,"Saul","Half lying, he turns and raises his hand toward the sky. His gesture records astonishment and the first moment of change. His bright tunic and bare legs sprawl across the foreground."),
sp(.18,.12,.18,"Light from heaven","Rays break through the dark clouds. They stand for the voice that addresses the fallen man. The brightness seems to strike the horse and rider with great sudden force."),
sp(.75,.58,.18,"Blue mountains","A wide river landscape opens calmly behind the drama, painted in soft cool tones. This quiet distance contrasts strongly with the violent movement of the foreground.")])

A('Q368788','en:Pietà (Perugino)',"""Mary holds the body of Christ across her knees under a vaulted portico, with John, Mary Magdalene and two older disciples beside them.
Perugino painted this altarpiece between about 1483 and 1493 for the church of the convent of San Giusto alle Mura outside Florence, along with an Agony in the Garden and a Crucifixion. The figures are arranged with strict balance, and the arches open onto a pale sky. Grief is expressed quietly, in bowed heads and still hands. The panel is in the Uffizi.""",[
sp(.52,.42,.13,"The Virgin","Seated at the centre, Mary looks ahead with a grave, composed face. Her dark mantle forms a pyramid that holds the group. She supports her son's shoulders and legs with the help of those beside her."),
sp(.45,.68,.2,"Body of Christ","The pale body lies stiffly across the composition. Its long horizontal line answers the upright columns. A young disciple holds the head while another figure supports the feet."),
sp(.5,.15,.2,"Arcade","Receding vaults create a clear, deep space. The architecture gives the mourning a solemn, timeless setting. The clear view through the arches gives air and calm to the group."),
sp(.8,.73,.13,"Mary Magdalene","At the feet she sits with clasped hands and lowered eyes, absorbed in private sorrow. Her red and green robes add warm colour at one end of the row.")])

A('Q3201606','en:Agony in the Garden (Perugino)',"""Christ kneels in prayer on a rocky mound as an angel offers a chalice, while three apostles sleep below and soldiers approach in the distance.
Perugino painted the altarpiece between about 1483 and 1493 for the convent church of San Giusto alle Mura near Florence, together with a Pietà and a Crucifixion. The Gospels tell how Jesus prayed in the garden of Gethsemane before his arrest. The calm symmetry and airy landscape are typical of the leading painter of Umbria. It is in the Uffizi.""",[
sp(.5,.33,.13,"Christ at prayer","Raised above everyone on the rock, he joins his hands and looks toward the messenger. He is alone in his trial. His red robe and blue mantle make him the strongest colour in the landscape."),
sp(.3,.1,.14,"Angel with chalice","The flying figure holds out the cup, the image Jesus used for the suffering he was to accept. Its wings and fluttering drapery stand out against the pale sky above."),
sp(.4,.8,.22,"Sleeping apostles","Peter, James and John have dozed off in relaxed poses. Their rest contrasts with the watchfulness above. Their heavy folds of cloth and slumped heads are closely observed from life."),
sp(.82,.45,.15,"Approaching soldiers","Small armed groups advance from the sides. They warn that the arrest is near. Beyond them a town, water and soft hills stretch into the blue distance.")])

A('Q3221619','en:The Battle Between Love and Chastity',"""Across a wide green meadow, women in flowing dresses fight off little cupids and lustful creatures with bows, spears and torches.
Perugino painted the work around 1503 to 1505 for the private study of Isabella d'Este, Marchesa of Mantua, where it joined pictures by Mantegna. The theme came from her court poet, and the contract set it out in detail, even with a drawing to follow. It is an allegory of the struggle between desire and virtue. The canvas is in the Louvre. Crowded as it is, every group has its part.""",[
sp(.45,.72,.2,"Central combat","Minerva and Diana, with their companions, confront Venus and Cupid. The crowded knot of figures carries the moral of the story. Bows, arrows and torches are raised on every side of them."),
sp(.12,.7,.14,"Swarming cupids","Small winged boys shoot, run and tumble along the edges. They are the foot soldiers of love. Some climb or fly among the trees while others are caught and beaten."),
sp(.2,.25,.16,"Slender trees","Thin trunks rise against the sky, among them a tree associated with wisdom and marked with an owl. Their delicate leaves let the hills and pale sky show through."),
sp(.83,.45,.18,"Distant episodes","Further back, tiny figures act out other myths of love and pursuit, filling out the learned programme. They are easy to miss beside the lively battle in the foreground.")])

A('Q11129389','en:The Vision of Saint Bernard (Perugino)',"""Saint Bernard looks up from his reading desk to find the Virgin standing before him, with angels and saints at either side, under open arches.
Perugino painted the altarpiece for the church of Santa Maria Maddalena dei Pazzi in Florence in the late fifteenth century. King Ludwig of Bavaria acquired it from the Capponi family around 1830. The vision takes place in broad daylight, with the Virgin as solid as any visitor, and the composition is balanced with rare ease. It is in the Alte Pinakothek.""",[
sp(.33,.45,.13,"The Virgin","She stands quietly and extends her hand toward the saint. No clouds or glory separate her from the everyday world. Two angels attend behind her, adding their quiet presence to the meeting."),
sp(.73,.62,.15,"Saint Bernard","In the white habit of his order, the abbot raises his hands in gentle surprise, his studies interrupted. The soft folds of the pale robe are modelled with great care."),
sp(.52,.66,.1,"Reading desk","The book and its carved stand mark the middle of the picture, between the earthly scholar and his heavenly guest. Its decorated base is painted with patient attention to inlay and carving."),
sp(.5,.3,.2,"View through the arch","A pale landscape and sky open behind the figures. This space lets the whole scene breathe. Slender trees and distant hills are typical of the painter's native Umbria.")])

A('Q3698180','en:Calvary (Antonello da Messina)',"""Christ hangs on a tall cross between two thieves bound to bare trees, while Mary and John sit below above a wide, sunlit landscape.
Antonello signed and dated this small panel in 1475; few of his works carry both. It joins influences from southern Italy, Flanders and Venice. The skulls on the ground mark Golgotha, the place of the skull, and the scene is a meditation on death and redemption. It is the only painting by the artist in Belgium, held in the museum at Antwerp.""",[
sp(.5,.18,.15,"Christ","Raised high against a clear sky, the crucified figure is still and serene. He forms the central axis of the whole picture. His pale loincloth flutters slightly against the open air above the horizon."),
sp(.15,.2,.14,"The thieves","Their bodies writhe on twisted trunks, in sharp contrast to the calm at the centre. One hangs arched backwards while the other bends forward, both in evident torment."),
sp(.22,.77,.12,"Mary","Seated on the ground in blue, she folds her hands and bows her head in quiet grief. Across from her, John kneels in red and looks up toward the cross."),
sp(.5,.55,.18,"Sea and town","Fields, buildings and a distant shore are painted in minute detail, a lesson learned from Netherlandish art. The painter gives the distant view as much care as the figures.")])

A('Q1252102','en:Ecce Homo (Antonello da Messina)',"""Christ, crowned with thorns and with a rope around his neck, looks out from behind a ledge with tears on his face.
Antonello painted this subject several times between about 1470 and 1475; this version belongs to the Collegio Alberoni in Piacenza. The words of the title, behold the man, are those with which Pilate showed the scourged Jesus to the crowd. By removing the story and bringing the figure close, the painter turns it into an image for private devotion. The plain dark setting keeps every distraction away.""",[
sp(.52,.33,.18,"Sorrowful face","The turned-down mouth and direct, wet eyes make an intensely human appeal. The viewer stands where the crowd once stood. The reddened eyes and furrowed brow show exhaustion as much as pain."),
sp(.52,.18,.18,"Crown of thorns","The twisted branch circles the long hair. Drops on the brow are painted with close exactness. The dark wooden ground behind makes the pale face stand out sharply."),
sp(.55,.68,.18,"The rope","A knotted cord hangs over the bare chest. It recalls that he has been led out as a prisoner. Its twisted strands fall in a loop down the middle of the body."),
sp(.5,.93,.17,"Painted ledge","A small paper is fixed to the parapet in the Netherlandish fashion, seeming to stick out into our space. Such illusions were meant to bring the sacred figure closer to the worshipper.")])

A('Q3618172','en:Annunciation (Antonello da Messina)',"""In a timbered room divided by a column, the angel approaches Mary, who stands with crossed hands before her reading desk. Large areas of the paint are lost.
Antonello signed a contract for the work in August 1474 with a priest of Palazzolo Acreide. It was then forgotten until its rediscovery in 1897, and a document of 1902 confirmed his authorship. Badly damaged, it was restored in 2006. The careful perspective and view through the windows remain impressive. It is in the Palazzo Bellomo in Syracuse.""",[
sp(.71,.55,.16,"The Virgin","In her blue mantle, Mary receives the message with lowered eyes and hands folded over her breast. A golden halo marks her out against the dark interior behind her."),
sp(.25,.57,.15,"The angel","The messenger, in a rich brocade, raises a hand in greeting. Much of the figure has flaked away. What survives shows gold, red and fine detail in the wings and garments."),
sp(.43,.3,.14,"Column","The slender pillar in the foreground separates heaven's envoy from the woman and measures the depth of the room. Its carved capital reaches up to the painted beams of the ceiling."),
sp(.24,.34,.13,"Window view","Through the opening appears a landscape, a sign of the painter's interest in Netherlandish detail. The view draws the eye out of the room into the open countryside beyond.")])

A('Q3630715','fr:Autoportrait (Sarto)',"""A man in a soft dark cap turns his head over his shoulder and fixes the viewer with a steady look.
Andrea del Sarto painted this self-portrait in 1528 to 1529, near the end of his life. It is a fresco on a terracotta tile, a quick and unusual technique. Vasari recalled that the painter made it with materials left from another work, and he based on it the portrait of Andrea printed in his book. It hangs among the Uffizi's collection of artists' self-portraits.""",[
sp(.5,.38,.18,"The painter's eyes","The sideways glance is that of someone studying himself in a mirror. It is searching and a little weary. The furrow between the brows gives the face a serious, concentrated air."),
sp(.45,.14,.2,"Cap","The broad soft hat of an artist is laid in with free, confident strokes around the head. Its grey and dark tones frame the warmer colour of the face."),
sp(.45,.77,.2,"Brown cloak","The clothing is only sketched, leaving the attention on the face. The speed of fresco shows here. A thin line of white at the neck is the only sharp accent."),
sp(.85,.5,.16,"Bare ground","The plain, roughly brushed background reveals the surface of the tile and gives the work its direct character. It was never meant to look as polished as a finished panel.")])

A('Q18686599','en:The Baptism of Christ (Patinir)',"""John pours water over Christ, who stands in the Jordan, while God appears in the clouds above a landscape of towering rocks and winding river.
Patinir painted the panel around 1515. The Gospel of Matthew tells how Jesus asked to be baptised, the heavens opened and the Spirit descended like a dove. The painter places the sacred figures in the foreground and lets the scenery stretch for miles behind them. He was among the first to give landscape such a leading part. It is in Vienna.""",[
sp(.5,.7,.15,"Christ in the river","With hands joined he stands quietly in the clear water. His pale body is the calm centre of the composition. A white cloth is knotted at his waist and trails toward the water."),
sp(.4,.43,.12,"John the Baptist","Kneeling on the bank in a camel-hair garment, he reaches out to pour the water. His raised arm links the two men and leads the eye across the scene."),
sp(.5,.06,.13,"Opening heavens","A figure of God appears in a bright cloud, and the dove descends below toward Christ. Light breaks around it and falls on the strange blue rocks below."),
sp(.2,.45,.14,"Preaching in the wild","A smaller scene shows John addressing a crowd, an earlier moment set into the same landscape. The listeners sit and stand among the trees, painted on a tiny scale.")])

A('Q20098714','en:Rest on the Flight into Egypt (Patinir)',"""Mary sits in the foreground nursing her child, with a basket and bundle beside her, before a vast land of rocks, villages and water.
Patinir painted the figures and the foreground still life around 1515; the unusual colours of the distant landscape suggest that other hands contributed to it. The resting Holy Family had become a favourite way to join devotion with scenery. Small incidents from the legends of the journey are scattered through the background. The panel is in Berlin. The calm of the foreground contrasts with the busy world behind.""",[
sp(.52,.68,.14,"Mother and child","Seated on the grass in a blue dress and red cloak, Mary bends tenderly over the infant at her breast. The bright garments stand out clearly against the dark greens around them."),
sp(.27,.87,.14,"Traveller's baggage","A wicker basket, white sack and staff lie near at hand, the small still life of a family on the road. These humble things are painted with as much care as the figures."),
sp(.45,.2,.18,"Great rock","A craggy peak rises behind the Virgin and leads the eye upward. Paths and buildings cling to its sides. Its fantastic shape owes more to imagination than to any real mountain."),
sp(.22,.55,.16,"Village","Roofs and tiny figures show daily life going on, within which episodes of the flight can be found. Fields and roads wind between the houses toward a river in the distance.")])

A('Q15934829','en:Lamentation of Christ (Bouts)',"""Mary supports the rigid body of her son at the foot of the empty cross, between the weeping Magdalene and the apostle John.
Dieric Bouts painted the panel around 1455 to 1460. The subject had arisen in Byzantine art and was meant for quiet contemplation. It was bequeathed to the Louvre in 1871 as a work of Rogier van der Weyden, whose influence is strong in it, before being recognised as by Bouts. The thin figures and restrained tears are characteristic of him. A high horizon sets the figures against the land.""",[
sp(.45,.75,.2,"Stiff body","Christ's limbs keep the rigidity of death. The angular form cuts diagonally across the mother's dark robe. The wounds are marked plainly but without any excess of blood or gore."),
sp(.52,.47,.13,"The mother","Mary bends her face close to his, her hands around him. Her grief is intense but silent. Her white headdress frames a pale face beneath the deep blue of her mantle."),
sp(.22,.42,.14,"Mary Magdalene","Kneeling in a white headdress and red skirt, she presses her hands together in sorrow. A small jar or her red dress helps the viewer to recognise her."),
sp(.45,.06,.25,"Empty cross","The beam at the top recalls what has just taken place and frames the landscape beyond. Behind it a calm countryside with trees and buildings stretches to the horizon.")])

A('Q48448404','en:The Victory of Charlemagne over the Avars near Regensburg',"""Thousands of tiny soldiers clash across a plain before a walled city, while an armed angel swoops down from the sky bearing a cross.
Altdorfer painted this panel in 1518. It shows a legendary battle near Regensburg that was said to have lasted three days and nights, in which Charlemagne overcame the pagan Avars with heavenly help. The high viewpoint and countless figures anticipate the painter's later and more famous Battle of Alexander. It is in the Germanisches Nationalmuseum in Nuremberg. The crowded surface rewards slow and close looking.""",[
sp(.5,.12,.13,"Avenging angel","The winged figure with sword and red cross dives through beams of light to aid the Christian army. Shafts of light open the clouds around him as though heaven had parted."),
sp(.55,.78,.14,"Golden rider","A horseman in shining armour stands out from the mass. Such bright accents guide the eye through the fighting. Around him fallen men and horses are tangled across the lower edge."),
sp(.3,.57,.2,"Forest of lances","Ranks of spears and banners advance in dense lines. The repetition gives a sense of overwhelming numbers. Coloured banners help to tell one host from the other in the crush."),
sp(.3,.3,.18,"Besieged city","Walls and towers stand in the middle distance, set in a broad river landscape. The painter records roofs and gates with the eye of a miniaturist.")])

A('Q3686814','en:Saint Florian Taking Leave of the Monastery',"""A young man with a pilgrim's staff bids farewell to clergy at a gate, under dark trees and a glowing moon or sun.
Altdorfer painted this panel around 1518 to 1520 as part of a series of at least seven on the life of Saint Florian, a Roman officer and Christian martyr. The panels are now divided between Florence, Nuremberg, Prague and a private collection. The rich robes and strange sky show the inventiveness of the Danube School. This scene is in the Uffizi. It opens the story of his journey to martyrdom.""",[
sp(.57,.55,.14,"Saint Florian","In a gold mantle and holding his staff, he turns to speak as he sets out on the road. His bright cloak and calm bearing set him apart from those around him."),
sp(.22,.65,.15,"Clergy","Figures in white and red vestments gather to see him off, one carrying a vessel. Their pale vestments form a column of light against the dark building behind."),
sp(.78,.2,.1,"Glowing disc","The golden orb in a dark green sky lends the departure an air of foreboding. It casts an unearthly glow that makes the evening sky look strange and charged."),
sp(.68,.3,.17,"Drooping fir","The tall tree with hanging, feathery branches is a signature of the painter's forests. Its drooping boughs hang like fringes and echo the folds of the robes.")])

A('Q20428378','en:A Seascape. The Coast of the Island of Rügen in Evening Light',"""A small sailing ship pitches on a dark, restless sea beneath a wide evening sky streaked with orange, with a low coast on the horizon.
Dahl painted this in 1818. It was his first marine picture and the first work he made in Dresden. It grew from his eight-day journey from Denmark to Germany, when a sudden storm blew until he reached Rügen and left him, as his diary records, badly seasick. The Danish National Gallery bought it in 1975. The low horizon gives most of the canvas to the sky.""",[
sp(.65,.65,.14,"The ship","With sails partly set, the vessel leans in the swell. It is the only sign of human presence on the water. Its tall mast and pale canvas stand out against the glowing band of sky."),
sp(.5,.3,.25,"Evening sky","Bands of cloud catch the last warm light. The calm colour above contrasts with the unsettled sea. Birds skim in a loose flock across the upper part of the view."),
sp(.3,.86,.25,"Heavy swell","Dark waves with small crests show the aftermath of the storm. Their rhythm is closely observed. The painter's own rough crossing lies behind this careful record of the water."),
sp(.15,.71,.14,"Coast of Rügen","A faint line of land with towers marks the island and the promise of shelter. It is painted very thinly, almost lost between the sea and the sky.")])

A('Q12142550','fr:Portrait de Savva Mamontov',"""An elderly man in evening dress sits stiffly upright in an armchair, gripping its arms, with a sculpted figure looming behind him.
Mikhail Vrubel painted Savva Mamontov in 1897. A wealthy Moscow industrialist, Mamontov was among the most important patrons of Russian art and opera, and a loyal supporter of the painter. Vrubel builds the figure from broad, faceted strokes, with the white shirt front blazing among dark tones. The unfinished, restless handling gives the sitter great energy. It is in the Tretyakov Gallery. The pose is formal, yet full of tension.""",[
sp(.55,.24,.12,"The patron's head","The bald brow and pointed beard are modelled in sharp planes. His look is intent and commanding. His face is painted more fully than the sketchier setting that surrounds him."),
sp(.52,.4,.13,"White shirt front","A large, brilliant patch at the centre draws the eye and sets off the black suit. Its sharp white edges cut into the darkness like the facets of a crystal."),
sp(.33,.14,.14,"Sculpture","The statue above his shoulder reflects the collector's love of art and adds a strange, dramatic presence. Its pale, broken forms seem almost to move in the shadow behind the chair."),
sp(.3,.52,.12,"Gripping hand","The hand clenched on the chair suggests nervous strength, as if he might rise at any moment. The angular strokes of the fingers are typical of the artist's faceted manner.")])

A('Q4110560','ro:Vedere a Turnului lui Leandru din Constantinopol',"""A slender tower on a rocky islet rises from calm water against a golden sky, with the domes and minarets of Istanbul faint beyond.
Ivan Aivazovsky painted this view in 1848, after a voyage of 1845 along the coasts of Asia Minor and the Greek islands. The landmark, known as Leander's Tower or the Maiden's Tower, stands at the entrance to the Bosphorus. A Russian painter of Armenian origin, Aivazovsky was famous for seascapes, thousands of them, and for effects of light. It is in the Tretyakov Gallery.""",[
sp(.32,.62,.17,"The tower","Dark against the glow, the lighthouse and its walls make a crisp silhouette that anchors the composition. Small windows and a slender top are picked out against the luminous evening air."),
sp(.75,.67,.17,"Low sun","The hazy disc fills the air with warm light and spreads a shining path on the sea. The whole sky is graded from warm yellow below to cooler green above."),
sp(.55,.86,.17,"Boat","A long, narrow craft with rowers glides across the foreground, giving scale to the tower. Its dark shape and the ripples around it break up the gleaming surface."),
sp(.82,.78,.15,"City in haze","Masts, domes and roofs dissolve in the distance, suggested with very thin paint. The faint skyline lets the single tower stand out with greater force and clarity.")])

A('Q6677931','ru:Феодосия. Лунная ночь',"""A golden moon hangs low over a bay, casting a shimmering path across the water, while ships ride at anchor and a jetty stands in shadow.
Aivazovsky painted this scene in 1852. He was born in Feodosia in Crimea and painted the town and its bay again and again, often repeating successful compositions. Moonlit water was one of his great specialities: warm, thin layers of paint give the light its glow against the cool dark of the night. The result is calm, still and full of atmosphere.""",[
sp(.27,.6,.09,"The moon","A small bright disc, ringed with orange, is the source of all the colour in the picture. Around it the sky fades from fiery orange into deep violet and black."),
sp(.28,.8,.14,"Path of light","Broken strokes of yellow descend across the ripples, painted with the ease of long practice. The reflection leads the eye from the near shore straight to the horizon."),
sp(.2,.66,.16,"Ships at anchor","Masts and rigging show as delicate lines against the glowing sky. Their tall dark shapes stand quietly on the calm water, waiting for morning."),
sp(.68,.68,.2,"Jetty","The dark pier and buildings form a solid mass that sets off the brightness of the bay. A small figure or two on the beach gives a human scale to the night.")])

A('Q4318013','fr:Chagrin inconsolable',"""A woman in a long black dress stands alone in a furnished room, holding a handkerchief to her mouth, beside flowers and wreaths.
Ivan Kramskoi painted this in 1884, after four years of work and several earlier versions. It arose from his family's grief at the death of their young son Mark, and the mourner's features resemble those of the painter's wife, Sofia. Instead of loud lamentation he shows a loss held inwardly. The flowers suggest that a funeral is near. It is in the Tretyakov Gallery.""",[
sp(.51,.25,.1,"Hand to her mouth","Reddened eyes stare ahead as she presses the cloth to her lips. She seems unaware of anything around her. The painter shows no sobbing, only this fixed and exhausted stillness of expression."),
sp(.45,.65,.22,"Black dress","The long, unbroken shape of mourning stands upright in the middle of the room, heavy and still. Its hem spreads across the patterned carpet and anchors her to the spot."),
sp(.8,.57,.15,"Flowers","Wreaths and potted blooms are gathered nearby. Their freshness is painfully at odds with her state. Bright pink, white and green gather in the corner beside the dark figure."),
sp(.82,.14,.16,"Pictures on the wall","Framed paintings show an ordinary comfortable home, which now offers no consolation. A heavy curtain and a table with books complete the quiet, well furnished room.")])

A('Q16672456','fr:Nuit au clair de lune',"""A woman in a white dress sits on a garden bench in the moonlight, among old poplars, beside a pond with water lilies.
Kramskoi painted the picture in 1879 to 1880 and first called it simply Night; he also used the titles Old Poplars and Magic Night. It was shown at the exhibition of the Wanderers in Saint Petersburg in 1880, and Sergei Tretyakov bought it from him. Better known for portraits and social subjects, the painter here gives himself to poetry and mood. The mood is dreamlike rather than narrative.""",[
sp(.6,.58,.15,"Woman in white","The pale figure seems to gather all the moonlight. She sits motionless, lost in her own thoughts. Her long pale skirt spills over the bench and onto the path below it."),
sp(.47,.22,.2,"Old poplars","Great trunks rise into darkness, touched here and there with silver. They give the garden its hush. Their bark and leaves are only half visible, so that the eye must search."),
sp(.3,.89,.16,"Pond","Lily flowers float on black water, small points of white that answer the dress. Reeds and dark reflections along the edge deepen the sense of quiet and mystery."),
sp(.85,.5,.14,"Flowering bush","Blossoms glimmer beside the bench and soften the transition from figure to shadow. Its many tiny white flowers echo the colour of her dress in the dusk.")])

A('Q61744001','ru:Дубовая роща (картина Шишкина)',"""Massive old oaks stand in a sunny clearing, their rough trunks and spreading crowns casting patches of shade across the grass.
Ivan Shishkin painted this large canvas in 1887. The idea of a picture of ancient oaks had occurred to him in the late 1850s, when he was still a student at the Imperial Academy of Arts, and for nearly thirty years he studied the structure of the tree in sketches from nature. The result is one of his grandest forest scenes. It is in the picture gallery in Kyiv.""",[
sp(.33,.5,.16,"Leaning oak","The thick, twisted trunk is described ridge by ridge. It has the presence of a portrait. It leans as it rises, while its neighbours stand straighter and further back."),
sp(.45,.14,.22,"Canopy","Dense leaves let through scattered light. Each clump keeps the character of oak foliage. Patches of blue sky show through here and there between the crowns of the trees."),
sp(.8,.8,.16,"Stump and bank","A broken stump and sandy earth in the foreground speak of the long life and decay of the wood. Low plants and flowers in front are painted with the accuracy of a naturalist."),
sp(.75,.55,.17,"Sunlit glade","Beyond the trunks the ground brightens, drawing the eye deep into the grove. Shadows of the trunks lie across the grass and mark the height of the sun.")])

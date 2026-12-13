import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q18203233','it:San Pietro penitente (Ribera)',"""An old man with a white beard, wrapped in a golden yellow cloak, clasps his hands tightly and turns his eyes upward against a dark ground.
Ribera painted this penitent Saint Peter in the 1630s. The apostle had denied knowing Christ three times, and his remorse became a favourite theme of Catholic art in the seventeenth century, when the sacrament of penance was strongly encouraged. The deep shadow and hard light show the tenebrist manner that the painter drew from Caravaggio and others. It is in the Museo Soumaya in Mexico City.""",[
sp(.45,.25,.17,"Upturned eyes","The head turns over the shoulder and the eyes look to heaven, moist and pleading. The whole force of the picture is gathered into this one anxious, hopeful glance."),
sp(.17,.77,.17,"Clasped hands","The fingers are knotted together with real strength, the knuckles and wrinkles sharply lit. The gesture makes prayer a physical effort and shows how deeply the old man feels."),
sp(.75,.65,.22,"Yellow cloak","A broad mass of warm gold wraps the back and shoulder. Yellow is the colour traditionally given to Peter, and here it glows brightly out of the surrounding darkness."),
sp(.45,.42,.14,"White beard","Soft, curling strands are painted with a dry, textured brush. They frame the weathered face and catch the same light that falls across the forehead and hands.")])

A('Q922185','en:Albani Torlonia Altarpiece',"""A many part altarpiece shows the Nativity beneath three arches, with saints at either side and a Crucifixion and Annunciation above.
Perugino painted it in 1491 for Cardinal Giuliano della Rovere, who later became Pope Julius II. The lower panels set the Holy Family between saints, among them Michael, John the Baptist, Jerome and George, before one continuous background. Above, a semicircular Crucifixion is flanked by the angel and the Virgin of the Annunciation under matching porticoes. The work belongs to the Torlonia collection in Rome.""",[
sp(.5,.82,.13,"The Nativity","The infant lies on the ground while Mary and Joseph kneel on either side with small angels. The quiet ring of worshippers gives the central scene its calm, devotional mood."),
sp(.5,.16,.14,"Crucifixion above","In the rounded top, Christ on the cross rises before a wide landscape, with mourners below. Placing it over the birth links the beginning of the story with its end."),
sp(.5,.45,.22,"Receding arches","Slender pillars and vaults open one behind another towards distant hills. This measured architecture binds the separate panels into a single space that the viewer can seem to enter."),
sp(.87,.8,.13,"Armoured saint","A young soldier in dark armour kneels at one side, a companion figure to the saints opposite. His bright metal and red cloak add a sharp accent to the gentle colours.")])

A('Q3213761','en:Madonna of Loreto (Perugino)',"""The Virgin stands on a low pedestal holding the Child, with Saint Jerome and Saint Francis at her sides and two angels holding a crown overhead.
Perugino painted the panel around 1507 for a chapel in the church of Santa Maria dei Servi in Perugia, commissioned by Giovanni di Matteo Schiavone, who died that year. It reuses elements from an earlier work and probably involved studio assistants. It once had small scenes beneath. The National Gallery in London bought it in 1879. The design is calm and strictly symmetrical.""",[
sp(.5,.35,.14,"Mother and Child","Mary stands rather than sits, turning the infant towards the viewer. Her simple upright form, in red and dark blue, is the calm centre around which the others are arranged."),
sp(.5,.1,.22,"Crown bearers","Two angels swoop in from the sides with fluttering drapery and hold a golden crown above her. Their mirrored poses give the top of the picture a graceful, symmetrical finish."),
sp(.17,.5,.17,"Saint Jerome","The white bearded scholar in red holds a book and looks across at the holy pair. He stands for learning and penitence, two qualities for which he was long honoured."),
sp(.82,.55,.17,"Saint Francis","In the plain brown habit of his order, the founder holds a book and lowers his head. His quiet pose balances Jerome and gives a note of humility.")])

A('Q3213771','en:Madonna in Glory with Saints (Perugino)',"""The Virgin and Child sit in an almond shaped glory in the sky, attended by angels, above four saints standing in a hilly landscape.
Perugino painted this around 1500 to 1501 for the Scarani chapel in the church of San Giovanni in Monte in Bologna. It follows a two level scheme that he used in several mature works, based on a lost fresco for the Sistine Chapel. The saints below include the Archangel Michael. It is now in the Pinacoteca of Bologna. The mood is serene throughout.""",[
sp(.5,.22,.18,"The glory","An oval of light encloses Mary and the infant, seated on clouds. The shape separates heaven from earth and draws the eye upward from the figures standing below."),
sp(.12,.62,.14,"Archangel Michael","In armour and bright colours, the warrior angel stands at one end of the row. He is the leader of the heavenly host and a protector against evil."),
sp(.62,.68,.2,"Standing saints","The figures pause in relaxed, swaying poses, some looking up and others out. Their calm variety is typical of the painter and lets each be seen clearly."),
sp(.5,.55,.18,"Wide landscape","Low hills and a pale horizon stretch behind their heads. The open distance gives the composition air and makes the floating vision above appear all the more weightless.")])

A('Q3213774','fr:La Vierge et l\'Enfant entourés de deux anges (Pérugin)',"""Within a round frame, the Virgin sits enthroned with the Child, between two female saints and two angels, against a deep blue sky.
Perugino painted this tondo around 1490 to 1492, with the collaboration of Andrea Aloigi. The saints are usually identified as Rose and Catherine. The painting belonged to King William II of the Netherlands and came to the Louvre at the sale of that collection in 1850. The circular shape was much loved in Florence for images meant to be seen in private houses or halls.""",[
sp(.5,.45,.15,"The Virgin","Seated on a raised base, Mary holds the infant and inclines her head. Her blue mantle spreads into a broad triangle that steadies the whole group within the circle."),
sp(.22,.45,.15,"Saint with flowers","One saint stands in rose and green at the side, her head tilted towards the centre. Her graceful curve follows the line of the round frame and leads inward."),
sp(.77,.45,.15,"Saint with palm","Opposite, another figure in red holds the slender emblem of martyrdom. The pair mirror each other closely, a balance that gives the picture its sense of quiet order."),
sp(.5,.14,.22,"Attendant angels","Two small angels stand behind the throne against the sky. Their folded hands and soft faces continue the gentle mood and fill the upper curve of the tondo.")])

A('Q3213779','fr:La Vierge à l\'Enfant (Pérugin, Washington)',"""The Virgin, seen to the knees, looks down at the naked Child on her lap, with blue hills behind.
Perugino painted this small panel on oak around 1501. It takes up one of the most frequent subjects of Christian painting and treats it with great economy: the strong red and blue of the mother's dress set off the pale body of the infant, who twists his neck to look to one side. The painting came to the National Gallery of Art in Washington with the Kress collection.""",[
sp(.45,.22,.17,"Lowered gaze","Her eyelids are lowered and the head bends softly to one side, a ribbon trailing from the hair. The expression is tender yet thoughtful, as if she foresaw what is to come."),
sp(.22,.6,.2,"The Child","Seated upright, the infant turns his head and raises a small hand. The lively twist of the body contrasts with the stillness of his mother and keeps the group alive."),
sp(.5,.6,.17,"Red bodice","A broad area of clear red fills the centre between the two faces. Red and blue were the traditional colours of the Virgin, painted here with a smooth, even finish."),
sp(.86,.42,.15,"Distant hills","Pale mountains and sky fade into a cool blue behind her shoulder. This gentle landscape, a speciality of the painter, gives depth without drawing attention from the figures.")])

A('Q3213787','en:Madonna and Child with St John the Baptist and St Catherine of Alexandria',"""The Virgin holds the Child at the centre, with Saint John the Baptist and Saint Catherine close behind her against a dark ground.
Perugino painted this around 1495. It was produced from the same cartoon, or full size drawing, as two other versions now in Vienna and Frankfurt, with very little variation between the three. The face of the Madonna is based on the painter's wife, Chiara Fancelli. Workshops often reused successful designs in this way to meet demand. The panel is in the Louvre.""",[
sp(.5,.22,.15,"The Madonna","The smooth oval face looks calmly out, framed by neatly parted hair. It reflects the features of the artist's wife and became one of his most admired and repeated types."),
sp(.55,.62,.18,"The Child","Held securely in both her hands, the infant sits upright and raises his fingers. His pale, rounded body forms the brightest area against the dark dresses and background."),
sp(.13,.32,.15,"John the Baptist","Bearded and thoughtful, he stands a little behind with lowered eyes. As the herald of Christ he is a natural companion for the Child in devotional pictures."),
sp(.87,.25,.14,"Saint Catherine","The young martyr of Alexandria inclines her head, her fair hair catching the light. She balances John on the other side and completes a close, intimate group.")])

A('Q3292105','en:Mary Magdalene (Perugino)',"""A young woman with long hair looks out from a black ground, her hands folded, her name lettered across the neckline of her dress.
Perugino painted this around 1500. The model is thought to be the painter's wife, Chiara Fancelli, who also sat for several of his Madonnas. It has been in the Florentine collections since at least 1641, when it was not yet given to him; in 1691 it was listed as a work of Raphael. It is now in the Palazzo Pitti. The effect is intimate and still.""",[
sp(.5,.22,.2,"Calm face","The smooth features emerge from the darkness with a steady, gentle look. No tears or signs of penance appear, so that the saint seems a quiet and dignified young woman."),
sp(.5,.73,.2,"Lettered bodice","Her name is written along the band of the dress. Without this inscription the picture could easily be taken for a portrait of a lady of the painter's own time."),
sp(.45,.93,.18,"Folded hands","The hands rest one over the other at the lower edge, softly modelled. They give the figure a base and add to the impression of stillness and modesty."),
sp(.82,.45,.16,"Dark background","A plain black field replaces the usual landscape. It sets off the pale skin and auburn hair and concentrates all attention on the presence of the sitter.")])

A('Q3464081','en:Saint Sebastian (Perugino, Louvre)',"""A slender youth pierced by two arrows stands bound to a column on a tiled floor, under arches that open onto a landscape.
Perugino painted this around 1495. The saint rests his weight on one leg in a pose drawn from the ancient statue of the spear bearer by Polykleitos, and the symmetrical design develops earlier works by the painter. It is probably the picture listed in the Barberini collection in Rome in the seventeenth century. The Louvre bought it in 1896. The clear light gives the whole scene great calm.""",[
sp(.45,.17,.18,"Upward look","The saint tilts his head back and gazes to heaven with a serene expression. The painter shows faith and calm rather than suffering, so that the beauty of the figure remains untroubled."),
sp(.48,.5,.2,"Classical pose","One hip is raised and one knee relaxed, giving the body a gentle curve. This balanced stance comes from Greek sculpture and was studied closely by Renaissance artists."),
sp(.55,.85,.18,"Tiled terrace","The squares of the pavement run back in careful perspective. They place the figure firmly in space, like a statue set up in an open loggia."),
sp(.15,.6,.14,"Decorated pillar","Delicate painted ornament climbs the supports of the arch. Such grotesque decoration was inspired by ancient Roman painting, then newly fashionable among artists in Italy.")])

A('Q3539570','en:Galitzin Triptych',"""Christ hangs on a tall cross between Mary and John, with Saint Jerome and Mary Magdalene in the side panels, all within one landscape.
Perugino painted this triptych around 1485, probably for Bartolommeo Bartoli, bishop of Cagli, and it hung in a Dominican church at San Gimignano. Taken by French troops, it was sold as a work of Raphael to the Russian ambassador Prince Galitzin, passed to the Hermitage, and was sold by the Soviet state in 1931. It is in Washington. The mood is quiet rather than dramatic.""",[
sp(.5,.35,.13,"The Crucifixion","The body hangs quietly against a clear sky, with little blood or distortion. The height of the cross lifts it above everything and makes it the calm axis of the whole work."),
sp(.5,.65,.16,"Mary and John","The mother and the young disciple stand on either side, absorbed in grief. Their restrained gestures suit a picture designed for long and quiet meditation."),
sp(.22,.65,.13,"Saint Jerome","In the left wing the penitent hermit appears in the wilderness, a lion often accompanying him. Rocks and trees link his panel to the central scene."),
sp(.5,.12,.3,"Painted landscape","One continuous view of hills, cliffs and thin trees runs behind all three panels. It unites the saints in a single place, though the frame divides them.")])

A('Q3207989','en:Crucifixion (Perugino, Uffizi)',"""Christ on the cross is surrounded by saints who gather below, while Mary Magdalene kneels and embraces the foot of the cross.
The painting is usually given to Perugino, though its date and authorship are debated: some see a pupil at work, others help from Luca Signorelli, whose strong light and shade it recalls. The deep view of hills and mountains is typical of Perugino. Proposed dates range from the 1470s to the 1480s. The panel is in the Uffizi in Florence. The crowded foot of the cross invites close looking.""",[
sp(.5,.3,.2,"Christ on the cross","The modelling of the chest and limbs is firm and sculptural, with deep shadows. This vigorous treatment of the body is one reason why other hands have been suggested."),
sp(.62,.75,.17,"Mary Magdalene","Kneeling close, she clasps the wood and looks up. Her red and green drapery and flowing hair make the liveliest movement among a group of mostly still figures."),
sp(.12,.55,.17,"Saint Jerome","The old penitent stands at the side with bared shoulder and grizzled head. A red cardinal's hat often lies near him as the sign of his high office."),
sp(.87,.55,.16,"John the Baptist","Wrapped in a red mantle over his rough garment, he gestures towards Christ. His role in art is to point others towards the sacrifice now being made.")])

A('Q743787','en:Chigi Altarpiece',"""Above, Christ hangs on the cross among angels; below, eight saints kneel and stand in grief before a wide landscape.
Perugino painted this around 1506 to 1507 for Agostino Chigi, a wealthy banker from Siena, to adorn the family chapel in the church of Sant'Agostino there, where it still hangs. Like many of his altarpieces it is divided into a heavenly and an earthly register. It once had a predella of small scenes, now separated, part of which is in New York. The design is ordered and symmetrical.""",[
sp(.5,.3,.14,"Cross and cherubim","The crucified figure is surrounded by angels and winged heads arranged in careful symmetry. Above, the sun and moon recall the darkening of the sky at his death."),
sp(.27,.42,.13,"Angels","Two flying angels catch the blood from the wounds in cups, their ribbons curling in the air. Their graceful movement relieves the stillness of the figures beneath."),
sp(.22,.75,.15,"Mourners","Saints in dark robes turn their faces upward or bow their heads. Each was chosen for a link with the patron, the church or the chapel."),
sp(.5,.62,.2,"Distant valley","Behind the cross a soft landscape of hills and trees opens far into the distance. Its clear light gives the solemn scene a feeling of peace.")])

A('Q3201480','en:Adoration of the Magi (Perugino)',"""The three kings and their long train approach the Virgin and Child, seated before a wooden shed, with hills and tall trees behind.
This is one of Perugino's earliest important commissions, dated by some to about 1472, around the end of his training in Florence, and by others to the later 1470s. It was painted for Santa Maria dei Servi in Perugia, a church linked to the powerful Baglioni family, and moved in 1543. It is in the National Gallery of Umbria. The crowd gives it a festive air.""",[
sp(.68,.68,.12,"Virgin and Child","Mary sits by the stable with the infant on her knee, receiving the visitors. Her blue mantle and quiet bearing mark the goal towards which the procession moves."),
sp(.4,.78,.13,"Kneeling king","The eldest visitor kneels low in rich red, bringing his gift. His humble pose sets the example for the others who wait behind him in line."),
sp(.18,.62,.18,"Richly dressed train","Young men in bright costumes and caps crowd forward. Their varied faces may include portraits, and they show the artist's delight in fashionable detail."),
sp(.65,.2,.2,"Shed and trees","The timber roof of the stable and a slender tree frame the upper part. Beyond them a broad landscape already shows the painter's gift for airy distance.")])

A('Q3202430','de:Himmelfahrt Christi (Perugino)',"""Christ rises in glory amid angels playing instruments, while the Virgin and apostles stand below and gaze upward.
Perugino and his workshop painted this between 1496 and 1499 as the main panel of a great altarpiece for the church of San Pietro in Perugia. The altarpiece was later taken apart, and French troops removed this panel and its crowning lunette in 1797. It is now in the fine arts museum in Lyon and ranks among the painter's most ambitious designs. The figures are arranged with strict symmetry.""",[
sp(.5,.15,.15,"Ascending Christ","Wrapped in red, he stands calmly on a small cloud and raises his hand in blessing. The oval of light around him is the focus of every upward glance below."),
sp(.83,.1,.16,"Angel musicians","Angels with lutes and other instruments stand on clouds at either side. Their music and flowing ribbons turn the departure into a solemn celebration of heaven."),
sp(.5,.65,.12,"The Virgin","Mary stands at the middle of the lower row with joined hands, directly under her son. Her still figure links the company on earth with the vision above."),
sp(.2,.72,.2,"Apostles","The men tilt their heads and shade their eyes in varied, rhythmical poses. Behind them a low landscape and pale horizon separate the two halves of the picture.")])

A('Q3213753','en:Madonna del Sacco (Perugino)',"""The Virgin stands with joined hands above the Child, who sits on a white bag held by an angel, while the infant John kneels opposite.
Perugino painted this around 1495 to 1500. It takes its nickname, the Madonna of the bag, from the large white travelling sack on which the Child rests, perhaps recalling the flight into Egypt. The model for Mary is the painter's wife, Chiara Fancelli. Gentle hills bathed in golden light stretch far behind. It is in the Palazzo Pitti in Florence.""",[
sp(.45,.25,.17,"Adoring mother","Mary bends her head and presses her hands together, looking down at her son. Her tall figure in red and deep blue forms the steady central column of the design."),
sp(.13,.9,.13,"The white bag","The plump sack catches the light at the lower corner. This homely object is unusual in such pictures and has given the work the name by which it is known."),
sp(.18,.58,.17,"Angel and Child","The kneeling angel supports the infant and looks up towards Mary. The child raises a finger to his mouth in a natural, babyish gesture."),
sp(.82,.67,.13,"Young Saint John","The little Baptist kneels with folded hands, placed to balance the angel. His devotion foreshadows the part he will later play in announcing Christ.")])

A('Q3399473','en:Portrait of a Boy (Perugino)',"""A boy with shoulder length hair and a soft cap looks steadily out from a dark ground.
Perugino painted this small portrait around 1495. Over the years it was given to Lorenzo di Credi, Raphael and others, until the critic Giovanni Morelli's attribution to Perugino won general acceptance. The plain dark background is unusual for him, though the handling is typical of his portraits. The sitter was long thought to be Alessandro Braccesi, but is now considered unknown. It is in the Uffizi. The effect is direct and quiet.""",[
sp(.45,.32,.18,"Steady eyes","Large dark eyes meet the viewer with a serious, slightly wary look. The quiet directness makes this small panel feel like a real encounter with a young person."),
sp(.5,.6,.15,"Soft modelling","The lips, nose and cheek are shaped by very gradual shading. This delicacy explains why the portrait was once thought good enough to be by Raphael."),
sp(.3,.25,.2,"Hair and cap","The smooth brown hair falls straight beside the face, painted with fine strokes. Its simple outline frames the pale skin against the darkness behind."),
sp(.45,.85,.2,"Sober clothing","A plain dark garment with broad, simple folds keeps the lower part calm. Nothing is allowed to distract from the face and its expression.")])

A('Q3428036','en:Tezi Altarpiece',"""The Virgin and Child sit on a cloud between Saint Nicholas of Tolentino and Saint Bernardino, above two penitent saints in a wooded landscape.
Perugino painted this around 1500 for the Tezi family chapel in the church of Sant'Agostino in Perugia. A small panel of the Last Supper, now in Berlin, was once linked to it. When the religious house was suppressed under Napoleonic rule, the altarpiece passed to the gallery that is now the National Gallery of Umbria. The composition is clear, calm and evenly balanced.""",[
sp(.52,.23,.15,"Enthroned on clouds","Mary sits in the sky with the infant on her knee, supported by small winged heads. The floating throne turns an ordinary gathering of saints into a vision."),
sp(.18,.25,.15,"Saint Nicholas","The friar in a black habit holds a lily and a book. He belonged to the Augustinian order, whose church in Perugia the altarpiece was made to adorn."),
sp(.18,.78,.16,"Saint Jerome","Kneeling low with a long beard and bared chest, the old hermit looks upward. His penitence is matched by the figure who kneels on the opposite side."),
sp(.82,.78,.16,"Young penitent","A youth wrapped in red joins his hands in prayer. His smooth skin and calm face show the painter's gentle way of expressing devotion.")])

A('Q3428043','en:Fano Altarpiece (Perugino)',"""The Virgin sits on a high throne beneath an arcade, with three saints standing on each side and a hilly landscape behind.
Perugino painted this in 1497 for the church of Santa Maria Nuova in Fano, where it remains, together with a Pietà above and small narrative scenes below. He had already supplied an Annunciation for the same church. On the pedestal in front of the throne he placed his signature and the date. Some scholars believe the young Raphael helped with the predella. The symmetry is calm and exact.""",[
sp(.52,.45,.14,"Virgin on her throne","Mary holds the Child on her knee, raised above the company. The same arrangement of mother and infant reappears in another altarpiece he painted for Perugia."),
sp(.13,.6,.14,"John the Baptist","The lean figure in red stands at one end with his slender cross, turning towards the centre. He introduces the worshipper to the holy pair."),
sp(.87,.62,.14,"Holy woman","At the other end a saint in red and dark green inclines her head. Her quiet profile balances the Baptist and closes the row of figures."),
sp(.5,.18,.22,"Vaulted arcade","Slender piers and round arches recede in exact perspective, open to the sky. The architecture frames each group and gives the gathering a dignified, spacious home.")])

A('Q3428044','en:Monteripido Altarpiece',"""Christ hangs on a large cross while angels catch his blood, and Mary, John, the Magdalene and Saint Francis surround him.
Perugino completed this double sided altarpiece in 1502 for the church of San Francesco al Monte at Monteripido, near Perugia, where a Franciscan house stood. This face was made as the setting for an older wooden crucifix, which remains in the church. The painter reused drawings he had already made, including figures from an earlier Crucifixion in Florence. It is in Perugia. The tone is restrained and devout.""",[
sp(.5,.25,.2,"The crucified Christ","The figure on the cross dominates the altarpiece, its arms reaching across almost the full width. The mourners and angels were composed to surround this central image with prayer."),
sp(.25,.35,.14,"Angels with chalices","One on each side, they hover and collect the blood in cups, a reference to the sacrament of the altar over which such a picture would stand."),
sp(.12,.62,.15,"The Virgin","Mary stands with bowed head, wrapped in a pale veil and mantle. Her self contained grief contrasts with the fluttering figures in the air above."),
sp(.62,.82,.14,"Saint Francis","Kneeling in his brown habit, the founder of the order looks up at the cross. His presence reflects the friars for whom the work was made.")])

A('Q3428061','en:Decemviri Altarpiece',"""The Virgin and Child sit on a tall decorated throne under an arcade, flanked by four saints connected with Perugia.
Perugino painted this in 1495 to 1496 for the chapel of the town hall of Perugia, on the order of the board of ten magistrates who gave it its name. The saints are Lawrence, Louis of Toulouse, Herculanus and Constantius. A Pietà originally surmounted it and is now kept in Perugia, while the main panel is in the Vatican picture gallery. The whole design is measured and dignified.""",[
sp(.52,.3,.15,"Throne and Child","Mary sits high on a richly worked throne, the infant standing lightly on her knee. The elaborate seat honours her as queen and protector of the city."),
sp(.13,.55,.15,"Bishop saints","Figures in mitres and copes stand at the outer edges, among them the early protectors of Perugia. Their presence placed the government of the town under their care."),
sp(.82,.65,.14,"Saint Lawrence","The young deacon in a splendid red vestment reads from a book. His lively colour and absorbed look make him one of the most attractive figures."),
sp(.5,.82,.16,"Carved steps","The stepped base is drawn with crisp edges and ornament. It gives solid depth to the foreground and lifts the throne above the standing saints.")])

A('Q3464082','en:Saint Sebastian (Perugino, Stockholm)',"""A youth is bound to a tree with his arms raised above his head, pierced by arrows, against a pale sky and distant land.
Perugino painted this around 1490 and signed it. It is one of his earliest panels of Saint Sebastian and shows him as an adolescent, unlike later versions based on the pose of an ancient statue. The painter had first treated the saint in a fresco at Cerqueto, near Perugia. The panel has been in the Nationalmuseum in Stockholm since 1928. The mood is gentle.""",[
sp(.5,.22,.2,"Lifted face","The boy raises his eyes with parted lips, seeming to look beyond his pain. The soft features give the martyr an air of innocence and trust."),
sp(.5,.08,.22,"Bound wrists","The hands are tied high to the branches, drawing the body upward. This stretched pose lets the painter show the whole length of the figure in a gentle curve."),
sp(.5,.55,.2,"Arrows and loincloth","The thin shafts enter with little bleeding, and a pale cloth is knotted at the hips. The restraint keeps attention on grace rather than cruelty."),
sp(.8,.72,.18,"Low landscape","Water and hills lie far below the horizon line. The wide, calm view makes the lone figure stand out clearly against the open sky.")])

A('Q592551','en:God the Father with Two Saints',"""God the Father blesses from the sky above Saint Romanus and Saint Roch, with the town of Deruta spread out at their feet.
Perugino painted this fresco in 1477 to 1478 for the church of San Francesco in Deruta. An inscription records a public decree, showing that it was a town's thank offering at the end of the plague of 1476, and both saints were invoked against disease. It belongs to the painter's first years back in Umbria after training with Verrocchio in Florence. It is painted in clear, strong colours.""",[
sp(.5,.14,.17,"God the Father","Framed in a glowing round of angels' heads, he raises his hand in blessing over the saints and the town. His place shows the source of the protection sought."),
sp(.22,.48,.2,"Saint Romanus","The young man in a short red tunic holds a staff and turns towards his companion. His fashionable dress and easy stance recall figures from Florentine painting."),
sp(.75,.48,.2,"Saint Roch","The pilgrim saint lifts his garment to show the plague sore on his thigh. This gesture explains at a glance why sufferers turned to him for help."),
sp(.5,.93,.22,"View of Deruta","Walls, towers and houses are painted along the base. The portrait of the town makes clear which community made the vow and hoped to be spared.")])

A('Q3202077','en:Annunciation of Fano',"""The angel kneels with a lily before the Virgin in an open portico, while God the Father appears above among angels.
Perugino painted this around 1488 to 1490 for the church of Santa Maria Nuova in Fano. Its success led to a second commission for the same church, a great altarpiece completed in 1497. The portico of several bays is a setting he often used in the 1480s, and the soft hills with slender trees behind are equally typical of him. The colours are clear and the light soft.""",[
sp(.5,.14,.17,"God the Father","He leans out from a ring of cherub heads at the top, raising his hand. From him the dove descends, showing that the message comes from heaven."),
sp(.3,.76,.16,"Gabriel","The kneeling angel holds a white lily, the emblem of purity, and lifts his other hand in greeting. His profile and wings are lit from the left."),
sp(.71,.6,.17,"The Virgin","Mary stands with a gesture of surprise and acceptance, having just been reading. Her tall figure in red and blue echoes the upright lines of the pillars."),
sp(.5,.45,.2,"Open portico","Arches recede towards a landscape of gentle hills. The clear perspective gives the meeting a calm, measured space and leads the eye far into the distance.")])

A('Q3211039','en:Nativity of the Virgin (Perugino)',"""In a small wide scene, women tend the newborn Mary indoors while her mother rests in bed, and visitors arrive outside.
Perugino painted this little panel around 1472, during his short but busy time in Florence, when he was strongly influenced by Andrea del Verrocchio. It is usually taken to be part of the base of a lost altarpiece, with a companion showing the miracle of the snow. Both were in the church of Santissima Annunziata by 1786. It is in Liverpool. The story is told simply and clearly.""",[
sp(.83,.42,.12,"Saint Anne","The mother lies propped in bed in the chamber, attended by a woman. The curtained interior gives the birth the air of an ordinary household event."),
sp(.82,.68,.12,"Bathing the infant","Women seated on the floor look after the baby. Their practical task and rounded poses form the liveliest detail in the right half of the panel."),
sp(.2,.6,.18,"Arriving visitors","Outside, women in dark, white and red robes walk and greet one another. Their slow movement leads the eye towards the house and the event within."),
sp(.3,.2,.18,"Trees and hills","Small clipped trees and a rocky landscape rise behind the visitors. The painter keeps the setting clear and simple, suited to a scene viewed at close range.")])

A('Q3213763','en:Madonna della Consolazione (Perugino)',"""The Virgin sits in the sky with the blessing Child, two angels beside her, above rows of kneeling members of a confraternity.
Perugino completed this in 1498 for a Perugian brotherhood of disciples of Saint Francis, who practised penance and charity. The work was carried out in the audience hall of the bankers' guild. The figure of the Virgin is close to others for which his wife Chiara Fancelli posed. Since about 1820 it has been in the National Gallery of Umbria. The kneeling members wear their hooded habits.""",[
sp(.45,.4,.17,"Lady of Consolation","Mary looks down kindly while the infant raises his hand in blessing. The title under which she is honoured presents her as a comfort to those in trouble."),
sp(.5,.12,.3,"Flying angels","Two angels with flowing garments hover at the upper corners and bow towards the pair. Their matching movement crowns the composition and fills the rounded top."),
sp(.18,.7,.14,"Hooded brothers","Members of the confraternity kneel in white habits, very small beside the Virgin. The difference in scale expresses their humility and their need of protection."),
sp(.55,.8,.2,"Deep blue mantle","The broad folds spread across the lower part and give the figure great weight and dignity, setting her apart from the pale robes and landscape around.")])

A('Q3213788','en:Madonna and Child with Saints John the Evangelist and Augustine',"""The Virgin sits on a throne with the Child beneath an arch, between Saint John the Evangelist and Saint Augustine.
Perugino signed this on the throne and dated it 1494. The wealthy Roncadelli family had ordered it the year before for the church of Sant'Agostino in Cremona, and the painter made it in his Florentine studio and sent it north. French forces took it in 1797 and returned it in 1815, though it was not put back in its first place. The arch gives the scene a solemn frame.""",[
sp(.5,.3,.14,"Mother and Child","Mary looks down gently while supporting the infant, who sits on her knee. The pair form a quiet pyramid at the centre of a strictly balanced design."),
sp(.17,.5,.18,"Saint John","The elderly evangelist in red and dark green is shown as an author, long bearded and intent, holding the tools of writing and gazing down in thought."),
sp(.85,.35,.17,"Saint Augustine","The bishop in mitre and dark cope holds his crozier and points towards the centre. He is the patron of the church for which the picture was painted."),
sp(.5,.9,.17,"Signed pedestal","The base of the throne carries the painter's name and the date in Latin capitals, a proud record on a work destined for a distant city.")])

A('Q3213855','en:Visitation (Perugino)',"""Two women meet and clasp hands before a rocky landscape, while a third stands at one side in a golden cloak.
This small panel is usually given to Perugino and dated around 1472 to 1473, though the attribution is debated. It shows the Visitation, when the Virgin, expecting Jesus, goes to see her kinswoman Elizabeth, who is expecting John the Baptist. Small scenes of Saint Francis and the Baptist appear behind. It probably belonged to the base of a lost altarpiece. It is in Florence.""",[
sp(.66,.4,.18,"The embrace","The two expectant mothers lean their heads together and join hands. Their curving figures, in blue and in red, make a single shape full of affection."),
sp(.15,.48,.17,"Saint Anne","The woman in the yellow mantle stands apart and watches, identified as the Virgin's mother. Her upright pose frames the meeting from one side."),
sp(.4,.33,.12,"Saint Francis","A small kneeling figure in the distance receives the stigmata. This may point to a Franciscan setting for the altarpiece to which the panel once belonged."),
sp(.75,.15,.18,"Rocky distance","Hills, water and crags fill the upper background. Their careful description shows the lessons the young painter learned in the Florentine workshops. They deepen the space behind the figures.")])

A('Q3220283','en:Baptism of Christ (Perugino, Città della Pieve)',"""John pours water over Christ, who stands in a shallow river with joined hands, while a young figure waits on each side and a dove hovers above.
Perugino painted this around 1510 for the chapel of the Baptist in the cathedral of Città della Pieve, his native town, where it still hangs. Unusually for the subject, God the Father is not shown. The panel has suffered from its surroundings, with cracking wood and lifting paint, and has been restored several times. The calm symmetry is typical of the painter.""",[
sp(.38,.5,.16,"Christ","Standing calmly in the water, he bows his head and presses his hands together. The smooth, pale body is the still centre of a clear and simple design."),
sp(.62,.45,.16,"John the Baptist","In red over his rough garment, he raises the bowl with one hand and holds a tall cross in the other, leaning gently towards Christ."),
sp(.48,.09,.1,"The dove","The white bird spreads its wings at the top of the arch. It represents the Holy Spirit, which the Gospels say descended at this moment."),
sp(.87,.65,.16,"Attending youth","A young figure stands quietly at the edge of the river, one of a matching pair. They frame the action and invite the viewer to watch with reverence.")])

A('Q3428049','en:Ascension of Christ (Perugino, Sansepolcro)',"""Christ rises in an oval of light among angels, while Mary and the apostles below look up to follow him.
Perugino painted this around 1510 for what is now the cathedral of Sansepolcro. It repeats the composition of the great altarpiece he had made for San Pietro in Perugia, but because this one was larger he added richer details, such as the angels' ribbons. His workshop had a considerable share in the execution. Reusing successful designs was common practice. The colours are bright and the design is clear.""",[
sp(.5,.15,.15,"Rising Christ","Half draped in red, he lifts his hand in blessing and seems to stand on air. Heads of cherubim surround the glory that carries him upward."),
sp(.12,.4,.16,"Angels with ribbons","Flying angels twist in the sky while long ribbons curl around them. These decorative flourishes were enlarged for this version of the design. They add rhythm and movement."),
sp(.5,.72,.13,"The Virgin","Mary stands in dark blue at the centre of the lower group, hands together. She is the quiet point among the gesturing figures. The others gather closely around."),
sp(.82,.75,.18,"Apostles","The men look up with various gestures of wonder, one shading his eyes. Their strong colours form a solid band beneath the pale open sky.")])

A('Q3428055','en:Assumption of the Virgin (Perugino)',"""The Virgin rises in an oval of light surrounded by musician angels, above the apostles gathered in a broad landscape.
Perugino painted this altarpiece in 1506 for Naples Cathedral. Vasari records that he made for Cardinal Carafa an Assumption with the apostles around the tomb. Its attribution and date have been much debated, with several scholars seeing largely the work of assistants. It was restored between 2001 and 2004 and hangs in the Seripandi chapel. The design is divided into two clear zones. Heaven and earth are kept distinct.""",[
sp(.5,.25,.14,"The Virgin in glory","Mary stands with joined hands inside an almond of light ringed with cherubs. She is carried upward, calm and weightless, at the top of the composition."),
sp(.22,.3,.18,"Angel orchestra","Angels with instruments stand on small clouds in symmetrical groups. They fill the sky with music and movement around the still central figure. Their wings and robes are bright."),
sp(.5,.78,.22,"Apostles below","A long row of men and saints in bright robes look up from the ground. Their varied gestures express surprise and devotion at what they see."),
sp(.5,.6,.22,"Open country","A low horizon with trees and hills stretches behind the company. It separates the earthly scene from the crowded heaven above with a band of calm.")])

A('Q3428056','en:Transfiguration Altarpiece (Perugino)',"""Christ appears in radiance between Moses and Elijah, while three apostles fall back in amazement on the ground below.
Perugino painted this in 1517, probably for the church of Santa Maria dei Servi in Perugia, where the leading families had their chapels. When that church was demolished in the 1540s to make way for a fortress moat, the Servite friars took it with them to Santa Maria Nuova. It has been in the National Gallery of Umbria since the nineteenth century. The contrast of stillness and alarm gives the work its drama.""",[
sp(.5,.22,.18,"Transfigured Christ","Clothed in white and gold within a mandorla of light, he raises his hands. The Gospels say that his face and garments shone before his disciples."),
sp(.2,.3,.14,"Moses and Elijah","The two prophets kneel on clouds at either side, turned towards him. They stand for the Law and the Prophets that he was held to fulfil."),
sp(.45,.85,.17,"Awestruck apostles","Peter, James and John kneel and recoil on the earth, shielding their eyes or lifting their hands before a sight too bright to bear. Their poses are strongly varied."),
sp(.5,.62,.22,"Quiet landscape","A level plain with distant trees and hills separates the two groups. Its stillness gives the supernatural event above an everyday setting. It gives the eye a place to rest.")])

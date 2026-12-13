import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q3464078','fr:Saint Sébastien (Pérugin, Saint-Pétersbourg)',"""A young man, bare to the waist and pierced by a single arrow, lifts his eyes upward against a plain dark ground. A thin line of gold marks a halo above his head.
Perugino painted this small panel around 1493 to 1494. Instead of showing the whole martyrdom, with column, archers and landscape, he reduced the subject to head and chest, making an image for close and private devotion. Sebastian, a Roman soldier said to have died under Diocletian, was one of the painter's most frequent subjects. The panel is in the Hermitage in Saint Petersburg.""",[
sp(.42,.2,.18,"Upturned face","The head tilts back and the eyes roll towards heaven with parted lips. The expression speaks of trust rather than pain, and it carries the whole meaning of this very simple picture."),
sp(.5,.4,.13,"The arrow","A single fine shaft crosses at the neck. So slight a sign is enough to identify the saint and to recall his suffering without any blood or violence."),
sp(.4,.75,.25,"Bare torso","The smooth body is modelled with gentle shading, warm against the black ground. It shows the artist's ideal of youthful beauty, calm and without strong muscles or strain."),
sp(.85,.3,.16,"Dark ground","No landscape or architecture distracts from the figure. The deep black makes the lit skin seem close and present, as if the saint were before the viewer in a quiet room.")])

A('Q672817','en:Gonfalon of Justice',"""The Virgin and Child appear in the sky among angels, above two kneeling friars and a view of a walled city with a crowd.
Perugino painted this around 1501 as a processional banner for the Confraternity of Justice in Perugia, at the height of his career, just after his frescoes for the bankers' guild. The kneeling saints are Francis of Assisi, who bears the wounds of the crucifixion, and Bernardino of Siena. Banners like this were carried through the streets to ask for heavenly protection. It is now in the National Gallery of Umbria.""",[
sp(.5,.2,.15,"Virgin in the sky","Mary sits on clouds with the infant, attended by angels and winged heads. She appears as a protector hovering over the town and ready to hear its prayers."),
sp(.23,.73,.14,"Saint Francis","The founder of the Franciscans kneels in his habit and looks up. The wounds on his hands and side were his special mark and show his closeness to Christ."),
sp(.77,.73,.14,"Saint Bernardino","The popular preacher of Siena kneels opposite, mirroring Francis. He was honoured for his sermons calling towns to peace, which suits a brotherhood concerned with justice."),
sp(.5,.82,.14,"Perugia and its people","Between the saints a small view of the city rises on its hill, with members of the public gathered below. The banner places them directly under the Virgin's care.")])

A('Q3027583','en:San Pietro Polyptych (Perugino)',"""God the Father, half hidden in cloud, raises his hand in blessing within a semicircle of deep blue, surrounded by angels and winged heads.
This lunette crowned a great altarpiece that Perugino painted for the Benedictine abbey of San Pietro in Perugia, under a contract of 1495. Below it stood an Ascension of Christ, with small scenes and saints around in a carved wooden frame. The parts were later scattered among several museums. The lunette, like the main panel, is now in the fine arts museum of Lyon.""",[
sp(.5,.5,.14,"God the Father","Grey bearded and robed in red and green, he holds his place at the centre and blesses. His position above the altarpiece completed the story of Christ's return to heaven."),
sp(.17,.68,.13,"Kneeling angel","An angel in pale robes bows towards the centre in reverence. Its flowing drapery follows the curve of the frame and leads the eye inwards."),
sp(.82,.62,.13,"Answering angel","A second angel in yellow and red mirrors the first from the other side. Such paired poses, often drawn from the same design reversed, were part of the painter's method."),
sp(.3,.35,.14,"Winged heads","Small cherub faces with coloured wings are scattered around the glory. They fill the sky with a sense of countless heavenly beings without crowding the main figures.")])

A('Q3110475','de:Pietà mit Heiligen (Perugino)',"""The dead Christ lies stretched across his mother's knees, while Saint Jerome and Mary Magdalene kneel at either side in a rocky landscape.
Painted in tempera on canvas, probably in the early 1470s, this is one of the earliest works known by Perugino. It served as a banner for processions at the Franciscan house of Santa Maria della Pietà at Farneto, an early and remote settlement of the order on the road between Perugia and Gubbio. It is now in the National Gallery of Umbria in Perugia.""",[
sp(.5,.5,.17,"Mother and dead son","Mary, wrapped in a dark mantle, holds the thin, rigid body across her lap. The sharp horizontal of the corpse against her upright form makes a stark and moving cross shape."),
sp(.13,.55,.15,"Saint Jerome","The old hermit in pale robes clasps his hands and bows his bearded head. A lion beside him is the usual sign by which he is recognised in art."),
sp(.87,.45,.15,"Mary Magdalene","With long fair hair and a red cloak she kneels at the other side. Her bright colour balances the pale habit of Jerome and warms the sombre group."),
sp(.83,.12,.17,"Rocks and water","Towering stone and a distant lake fill the background, drawn with hard, clear outlines. The landscape shows the training of a young painter before his softer later manner.")])

A('Q3213786','en:Madonna and Child with St Herculanus and St Constantius (Perugino)',"""The Virgin, seen to the knees, holds the lively infant, with two local saints looking over her shoulders.
Perugino painted this around 1515, late in life. Herculanus and Constantius were patrons of Perugia. The picture is nicknamed the Madonna of the kitchen because it once hung in the former kitchen of the town hall. Once judged a workshop piece, it was reassessed after cleaning in the twentieth century, when several scholars accepted it as the master's own work with some help. It is in Perugia.""",[
sp(.47,.22,.15,"The Virgin","Her broad oval face looks straight out with a calm, mild expression. The frontal pose gives the small picture the directness of an image meant to be prayed before."),
sp(.7,.6,.18,"The Child","The infant twists on her arm with legs apart and one hand raised. His lively pose is the chief source of movement among three very still adults."),
sp(.13,.3,.15,"Elder saint","A bearded face in profile leans in at one side. His presence, as a protector of the city, linked the picture with the civic building where it was kept."),
sp(.83,.3,.14,"Companion saint","The second patron, younger in appearance, fills the other corner and turns gently inward, closing the group around mother and son. His hands are partly hidden behind her.")])

A('Q3213793','en:Madonna and Child with Two Saints (Perugino)',"""The Virgin holds the Child at the centre, with a female saint close at each side against a dark background.
Perugino painted this panel around 1495. The saint at one side is Catherine of Alexandria; the other has not been securely identified, and both Rose of Viterbo and Mary Magdalene have been proposed. The painter used the same design of mother and child in other devotional pictures, changing the companions. Such half length groups were popular for private rooms. It hangs in the Kunsthistorisches Museum in Vienna.""",[
sp(.47,.2,.15,"The Virgin","She looks out calmly from beneath a fine veil, her face a smooth and regular oval. This gentle type became one of the best known in Italian painting of the period."),
sp(.6,.55,.17,"The blessing Child","The infant raises two fingers in blessing while his mother holds him firmly. His warm, rounded body is the brightest form in a picture of deep colours."),
sp(.1,.28,.14,"First companion","A young woman with lowered eyes stands close behind, absorbed in prayer. Her soft profile frames the central pair without drawing attention away from them."),
sp(.87,.25,.14,"Second companion","The other saint inclines her head towards the centre. The two balance one another and make the little gathering feel quiet, close and complete.")])

A('Q3224571','en:Miracle of the Snow (Perugino)',"""A pope and his clergy stand on one side and laymen on the other, around a plan marked in fresh snow, while the Virgin appears above.
Perugino painted this small panel around 1472 to 1474, early in his career, when he worked in Florence. It illustrates the legend that snow fell in Rome in August of 352 and showed where the church of Santa Maria Maggiore should be built. It is usually paired with a Nativity of the Virgin from the same base of an altarpiece, and is at Polesden Lacey.""",[
sp(.24,.5,.14,"Pope and clergy","The pontiff in tiara and cope reaches forward with a tool to trace the outline, attended by cardinals in red. The Church acts on the sign it has received."),
sp(.75,.5,.15,"Lay patrons","Richly dressed men stand opposite and watch. In the legend a Roman couple had offered their wealth to the Virgin and prayed to know how to use it."),
sp(.5,.75,.18,"Plan in the snow","White snow covers the ground, and the ground plan of a church is marked out in it in strong perspective, pointing back into the distance."),
sp(.52,.13,.13,"Virgin above","A half figure in an oval of cloud looks down from the top. She is the source of the wonder and the person to whom the new church is dedicated.")])

A('Q3428042','en:Corciano Altarpiece',"""The Virgin rises in a double oval of light among seraphim and angels, above the twelve apostles gathered in a golden valley.
Perugino painted this Assumption in 1513 for the high altar of the parish church at Corciano, near Perugia, where it remains. Mary stands with her weight on one leg inside the glory, flanked in perfect symmetry. Below, only Thomas kneels apart from the others. The painter reused many drawings from earlier works, including angels from a Baptism in another altarpiece. The colouring is clear and gentle.""",[
sp(.5,.23,.16,"Mary in glory","She stands lightly in a mandorla edged with red seraph heads, hands joined and eyes raised. Her blue mantle makes a clear, strong shape against the pale light."),
sp(.18,.38,.14,"Angels","Angels pray and play instruments on small clouds at either side. Their slender, dancing poses are repeated from one side to the other to give an easy rhythm."),
sp(.45,.83,.14,"Kneeling Thomas","One apostle drops to his knees among those who stand. Tradition told that Thomas received the Virgin's girdle as proof that she had been taken up bodily."),
sp(.5,.62,.2,"Golden hills","Bare, rounded hills form a valley beneath a clear sky. The wide emptiness separates the earth from heaven and gives the many figures room to breathe. Small figures of trees mark the slopes.")])

A('Q3428053','en:Vallombrosa Altarpiece',"""Three zones rise one above another: saints standing on the earth, the Virgin carried up among musician angels, and God the Father in a circle above.
The Vallombrosan monks ordered this from Perugino in 1497 for the high altar of their abbey, and it was finished in 1500. It shows the Assumption of Mary. It once had a base with small scenes, of which portraits of the abbot and of a monk survive. It has been judged one of the finest things the painter made. It is in the Accademia in Florence.""",[
sp(.5,.14,.17,"God the Father","Framed in a round glory with angels at his sides, he looks down and blesses. He waits at the summit to receive the Virgin who rises towards him."),
sp(.5,.42,.14,"The Assumption","Mary sits enthroned on air within an oval of light, hands together, ringed by cherubim. Her stillness contrasts with the swaying angels around her."),
sp(.18,.43,.15,"Angel musicians","Harps, lutes and viols are played by angels on clouds. Their instruments and ribbons turn the upward journey into a celebration filled with sound."),
sp(.5,.82,.24,"Four saints","A cardinal, monks and the Archangel Michael in armour stand on the ground. They include saints of special honour to the order that paid for the altarpiece.")])

A('Q3907497','en:Arcevia Altarpiece',"""A towering gilded frame of pinnacles holds two rows of saints, with the Virgin enthroned below, God the Father above and small scenes at the base.
Luca Signorelli painted this for the collegiate church of San Medardo at Arcevia in the Marches, signing it beneath the Virgin's feet and dating it 1508. Saints in the frame include Paul, John the Baptist, Peter, James, Sebastian, Medardus, Andrew and Roch. The base tells episodes from the childhood of Christ. It still stands in the church for which it was made.""",[
sp(.49,.68,.11,"Madonna enthroned","At the centre of the lower row Mary sits with the Child. The artist's signature below her feet marks this as the heart of the whole structure."),
sp(.49,.3,.11,"God the Father","Above the Virgin he is enthroned in blessing and holds a book marked with alpha and omega, the first and last letters of the Greek alphabet."),
sp(.18,.67,.1,"Saint Sebastian","The young martyr, bound and pierced, stands in one of the lower niches. He was prayed to against plague, as was Roch, who also appears."),
sp(.5,.93,.2,"Predella scenes","A band of small narratives runs along the base, from the Annunciation and Nativity onwards. They could be read at close range by worshippers near the altar.")])

A('Q3698237','en:Crucifixion with Saint Mary Magdalene (Signorelli)',"""Christ hangs on a high cross while Mary Magdalene, in red, kneels at its foot, with mourners and soldiers in a landscape by the sea behind.
This canvas by Luca Signorelli is usually dated around 1502 to 1505 and held to be a late work of his own. It came to the Florentine collections from a suppressed religious house and was first given to Andrea del Castagno; scholars have since argued both for Signorelli and for an assistant. It now belongs to the Uffizi. The sea and sky are calm.""",[
sp(.5,.3,.18,"The crucified","The body is firmly modelled, its muscles clearly drawn, and stands out dark against the pale sky. The painter was famed for his study of human anatomy."),
sp(.22,.75,.18,"Mary Magdalene","Kneeling with long hair and a red robe, she turns her face up to Christ. Her large figure in the foreground leads the viewer into the scene."),
sp(.57,.92,.1,"Skull","A skull lies at the foot of the cross. It refers to Golgotha, the place of the skull, and by tradition to the burial of Adam there."),
sp(.82,.45,.15,"Small figures","Behind the cross, tiny groups tell of what happens around the death, including mourners bearing the body, set among rocks above the water. They give the scene great depth.")])

A('Q3842435','en:Madonna and Child with the Holy Trinity and Two Saints',"""The Virgin sits enthroned with the Child between two archangels, with the Holy Trinity above and two learned bishops seated below.
Luca Signorelli painted this in 1510 for a confraternity of the Trinity in Cortona, his native town, which cared for pilgrims. The archangels are Michael and Gabriel, and the doctors of the church below are Augustine and Athanasius, both known for writing on the Trinity. Small scenes from its base are kept separately. The altarpiece is now in the Uffizi. The crowded design is carefully balanced.""",[
sp(.5,.14,.14,"The Trinity","God the Father holds the cross with the crucified Son, and the dove of the Spirit completes the three. This is the doctrine to which the brotherhood was devoted."),
sp(.5,.45,.16,"Virgin and Child","Mary holds the lively infant at the centre of the crowded design. Her red dress and blue mantle anchor the composition. He holds a staff and watches calmly."),
sp(.18,.33,.16,"Archangel Michael","In armour, with wings behind, he stands at one side of the throne. Opposite him Gabriel bears the lily of the Annunciation. Their vestments are painted in rich colour."),
sp(.5,.83,.3,"Doctors and books","Two bishops in heavy copes sit below with open volumes, apparently absorbed in study and argument about the mystery shown above them. Their white mitres catch the light.")])

A('Q3842491','de:Maria mit dem Kinde (Signorelli)',"""Within a carved and gilded round frame, the Virgin sits in a landscape with the small Child, while nearly nude youths rest behind her.
Luca Signorelli painted this tondo on limewood for an unknown private patron, in the 1490s, during his middle years. It measures eighty seven centimetres across and still has its original frame, rich with leaves and fruit. Bavaria acquired it in Florence in 1894. It hangs in the Alte Pinakothek in Munich, where the round panel and frame can be seen together.""",[
sp(.47,.38,.14,"The Virgin","Mary bows her head over her joined hands, turned towards her son. Her large figure divides the picture down the middle and holds the circle steady."),
sp(.3,.6,.1,"The Child","The little boy stands at his mother's side and reaches towards her. His pale body is one of the brightest points against the reds and greens."),
sp(.67,.47,.13,"Youths behind","Unclothed figures sit among the rocks. Such studies of the body, at first sight unrelated to the subject, are typical of this painter and may stand for an older age."),
sp(.5,.93,.18,"Original frame","The thick wreath of gilded foliage is part of the work as first made. It shows how Florentine round pictures were presented as precious objects in the home.")])

A('Q3873242','en:Birth of John the Baptist (Signorelli)',"""In a dim room, women tend the newborn and his mother while an old man at the side writes, lit sharply from one direction.
Luca Signorelli painted this small wide panel around 1485 to 1490 as part of the base of an altarpiece, which has been linked with the one he made for Sant'Onofrio in Perugia. Its handling is unusually rapid for him, and it is noted as an experiment in dramatic lighting. The Louvre bought it on the art market in 1824. The figures are small but solid.""",[
sp(.88,.62,.13,"Zacharias writing","The child's father, struck dumb until then, bends over a tablet to write that the boy is to be called John, as the Gospel of Luke relates."),
sp(.34,.55,.14,"Woman in red","A figure in a red dress stoops in the middle of the room, busy with the care that follows a birth. Her broad form catches the strongest light."),
sp(.62,.4,.12,"Standing attendant","A slender woman in pale dress stands upright among the bending figures, her outline sharp against the shadowed wall. Her pale dress catches the eye at once."),
sp(.12,.4,.2,"Light and shadow","A doorway and bare walls are swept by bold contrasts of light and dark, which give the small scene a surprising sense of space and drama.")])

A('Q3937404','en:Portrait of a Man (Signorelli)',"""An elderly man in a red cap and red coat looks to one side, with ancient ruins and small figures behind him.
Luca Signorelli painted this around 1492, probably while working at Volterra under the patronage of the Medici. The sitter's dress suggests a man of substance, perhaps a jurist, though his name is not known. The background sets the portrait apart from most of its time, mixing classical architecture with nude figures, a sign of the learning that patron and painter shared. It is in Berlin.""",[
sp(.45,.37,.2,"Weathered face","Heavy lids, a long nose and a firm mouth are recorded without flattery. The painter gives the man an air of experience and reserve. The paint is firm and precise."),
sp(.45,.13,.18,"Red cap","The tall cap and matching coat make large blocks of strong colour. They frame the pale flesh and white hair and mark the sitter's standing."),
sp(.85,.53,.13,"Small figures","Behind his shoulder tiny figures, some unclothed, move among the stones. They seem drawn from the world of antiquity and invite learned interpretation. They move quietly in the middle distance."),
sp(.82,.2,.15,"Classical arch","A ruined structure with carved ornament rises in the distance. Interest in Roman remains was a badge of culture in the circle of the Medici.")])

A('Q3944500','en:Holy Family (Signorelli, Parte Guelfa)',"""Mary reads from a book while the Child looks on and Joseph bends forward with his hands raised, all packed closely within a circle.
Luca Signorelli painted this tondo around 1490 for the palace of the Parte Guelfa, a powerful political association in Florence. It is one of his first round pictures of the Holy Family and was mentioned by Vasari. It stayed in an audience chamber there until 1802, when it was moved to the Uffizi. It is one hundred and twenty four centimetres across.""",[
sp(.32,.32,.17,"The reading Virgin","Mary bends over an open book with lowered eyes. Her concentration sets the quiet mood and suggests her knowledge of what the scriptures foretold."),
sp(.57,.38,.14,"The Child","Held between his parents, the infant turns towards the page. He is small but firmly modelled and sits at the very centre of the circle."),
sp(.78,.25,.18,"Joseph","The old man leans in, in a warm golden cloak, with a gesture of wonder. His curving back follows the edge of the round panel."),
sp(.5,.88,.16,"Books on the floor","More volumes lie open in the foreground, painted in sharp perspective. They seem to project towards the viewer and add to the theme of learning.")])

A('Q3618185','en:Annunciation (Signorelli)',"""The angel strides in with raised hand towards the Virgin, who stands in a richly decorated portico, while God the Father appears in the sky.
Luca Signorelli signed and dated this panel in 1491. It was painted for Volterra, where it remains in the civic picture gallery. Gabriel's wings are set with peacock feathers, a mark of his rank among angels, and Mary bows her head in acceptance. From above, among a ring of child angels, God sends the dove of the Holy Spirit. The setting is splendid.""",[
sp(.24,.66,.18,"Gabriel","The angel arrives with swirling ribbons and drapery, caught in full movement. His energy contrasts sharply with the restraint of the woman he addresses."),
sp(.78,.62,.17,"The Virgin","Standing back within her porch, Mary lowers her eyes and draws in her hand. The pose expresses modest surprise giving way to consent. Her blue mantle falls in long folds."),
sp(.22,.17,.17,"God the Father","A burst of gold and small figures opens in the upper corner. From it the message and the dove travel diagonally down towards Mary."),
sp(.54,.4,.15,"Ornate column","A tall pillar with carved and painted decoration divides angel from Virgin. Its classical detail displays the painter's delight in architecture and perspective. Gold details enrich its surface.")])

A('Q3842589','it:Madonna col Bambino tra ignudi',"""The Virgin sits on grass, playing with the Child within a painted circle, while nude youths rest behind and three sculpted figures look down from above.
Luca Signorelli painted this around 1490 for a Medici villa at Castello, probably for Lorenzo di Pierfrancesco, who also owned Botticelli's Primavera; Vasari saw it there. The patron's cultivated taste explains its layered meanings. The youths have been read as the pagan world before Christ, and the upper reliefs as prophets who foretold him. It is in the Uffizi.""",[
sp(.38,.6,.15,"Mother and Child","Mary leans forward to support the small boy as he steps beside her knee. The tender game is painted in large forms of red and deep blue."),
sp(.7,.55,.15,"Youths in the meadow","Athletic figures sit and recline, one near a grazing horse. Their free poses let the painter show the body from several sides. Their tanned bodies stand out against the landscape."),
sp(.5,.14,.2,"Painted reliefs","Above the circle, figures in grisaille imitate carved stone, holding their writings. They frame the living scene with the voices of scripture. Their pale forms contrast with the colour below."),
sp(.5,.9,.22,"Flowering ground","Small plants are scattered across the grass in careful detail. Such flowers often carry meanings linked with the Virgin and her son. The meadow seems fresh and springlike.")])

A('Q19947784','fr:La Vierge de miséricorde avec les saints Sébastien et Bernardin de Sienne',"""The Virgin spreads her cloak over kneeling men and women, flanked by Saint Sebastian and Saint Bernardino, with angels above.
Luca Signorelli painted this around 1490, in a panel with an arched top and a dark starry ground. The image of the Virgin of Mercy, whose open mantle shelters the faithful, was often used by brotherhoods and towns seeking protection, especially from plague. Sebastian was a chief defender against that disease. The work is shown in the diocesan museum of Pienza. The message is one of shelter.""",[
sp(.5,.3,.14,"Virgin of Mercy","Tall and frontal, Mary looks down with hands joined while her cloak is held open. Her size compared with the worshippers expresses her power to protect."),
sp(.25,.5,.15,"Saint Sebastian","Nearly naked and pierced by arrows, the young martyr stands beside her. Those who feared plague turned to him, since its stroke was likened to an arrow."),
sp(.75,.45,.15,"Saint Bernardino","The gaunt friar in grey holds a tablet with the monogram of the name of Jesus, which he urged the faithful to honour in his sermons."),
sp(.52,.8,.18,"Kneeling faithful","Men and women crowd beneath the mantle, seen from the side and back. Their ordinary faces bring the viewer into the company seeking shelter.")])

A('Q3627380','en:Passerini Assumption',"""Above, the Virgin is borne up on dark clouds by child angels; below, the apostles crowd around her empty tomb and look up.
Margherita Passerini ordered this from Andrea del Sarto in 1526, at a price of 155 florins, for her altar in a church outside the walls of Cortona. The painter repeated a design that he had used a few years before. Grand Duke Ferdinand the Second acquired the panel in 1639, leaving a copy behind. It is in the Palazzo Pitti in Florence.""",[
sp(.5,.2,.15,"The rising Virgin","Seated among clouds with hands together, Mary turns her face upward. Soft shading melts the edges of the figure into the air around her."),
sp(.25,.25,.14,"Child angels","Small bodies push and support the clouds, twisting in varied poses. They supply the sense of lift that carries her from the earth. Their pale limbs stand out from the shadow."),
sp(.5,.62,.14,"Dark tomb","The open grave forms a shadowed centre among the apostles. Its emptiness is the proof of what is happening overhead. The figures crowd closely about it."),
sp(.3,.82,.2,"Apostles","Large figures in red, green and gold kneel and stand, some gazing up and others into the tomb. Their warm colours glow out of deep shade.")])

A('Q3627381','en:Panciatichi Assumption',"""The Virgin sits on clouds held up by child angels, while below the apostles gather in astonishment around the stone tomb.
Andrea del Sarto painted this around 1522 to 1523 for Bartolomeo Panciatichi, who meant it for an altar in a French church at Lyon, but the finished work stayed in Italy. The painter used the same composition again in 1526 for another patron. It later passed through the Salviati family and the grand ducal collections, and hangs in the Palazzo Pitti. The scene is warm in colour.""",[
sp(.5,.2,.16,"Virgin among clouds","Wrapped in red and dark blue, she raises her hands in prayer as she ascends. A warm glow surrounds her against the gathering dark. Her gaze is lifted upwards."),
sp(.82,.22,.14,"Angels with tablets","At the sides young angels hold panels and bear up the clouds. The blank tablets were perhaps meant to carry a signature, the donor's name and a date."),
sp(.5,.72,.15,"Tomb slab","The apostles look into and across the empty sarcophagus. Its hard, plain stone contrasts with the soft vapour above it. Their gestures express surprise and devotion."),
sp(.18,.8,.2,"Foreground apostles","Heavy, rounded draperies and expressive heads fill the lower corners. They are painted with the rich, gentle colour for which the artist was admired.")])

A('Q3701199','en:Woman with a Basket of Spindles',"""A young woman in a red dress and netted hair turns to look out, holding a small basket of spindles.
This portrait of about 1514 to 1515 is traditionally given to Andrea del Sarto, though several scholars have argued for his pupil Pontormo, and others for another Florentine. Spindles and thread were emblems of a diligent wife. The pose has been compared with Raphael's veiled woman. It entered the Pitti Palace gallery by 1773 and is now in the Uffizi. The portrait is intimate and direct.""",[
sp(.52,.27,.17,"Face and glance","She meets the viewer with a sideways, slightly guarded look. Soft shading around the eyes and mouth keeps the expression open to more than one reading."),
sp(.3,.6,.2,"Red sleeve","A great patterned sleeve swells across the foreground. Its warm colour and folds display both the sitter's finery and the painter's skill. It seems to press towards the viewer."),
sp(.57,.45,.12,"Necklace","A string of beads hangs over the white chemise, a modest ornament that draws the eye from the face down towards the hands. It gleams softly against her skin."),
sp(.7,.88,.14,"Basket of spindles","The little basket held in her fingers refers to spinning, a household task long praised as a sign of virtue in women of good family.")])

A('Q3851957','it:Matrimonio mistico di santa Caterina (Andrea del Sarto)',"""Beneath a canopy drawn open by angels, the Virgin sits raised on steps while the Child gives a ring to Saint Catherine, as another saint looks on.
Andrea del Sarto painted this around 1512 to 1513, early in his career. It recalls altarpieces of the same years by Raphael and Fra Bartolomeo, and it strongly influenced his pupils Rosso and Pontormo. The lively sacred gathering was bought for the Saxon collection from the imperial gallery at Prague in 1749. It is now in the picture gallery in Dresden.""",[
sp(.5,.4,.15,"Virgin and Child","Mary supports the laughing infant, who stands and leans towards the kneeling saint. Their movement gives the formal arrangement a playful warmth. Her red dress and blue mantle glow richly."),
sp(.27,.55,.15,"Saint Catherine","In yellow and blue, she kneels to receive the ring that signifies her spiritual marriage, her profile turned up towards the child. Her draperies are painted in soft, bright colour."),
sp(.5,.14,.18,"Canopy and angels","Child angels pull back the dark curtains of a tent like hanging, revealing the throne as if at the start of a performance. Their wings and curls add to the liveliness."),
sp(.37,.85,.18,"Young Saint John","The little Baptist plays with a lamb on the lowest step, turning towards us and linking our space with the holy company above. A second child plays close beside him.")])

A('Q3428057','en:Trinity Altarpiece',"""Four tall panels show the Trinity, a cleric beside an organ, a kneeling king with his patron saint and a kneeling queen with hers.
Hugo van der Goes, with assistants, painted these in the late fifteenth century, probably as both faces of the wings of a triptych for Trinity College Kirk in Edinburgh. The central part is lost. The king is James the Third and the queen Margaret of Denmark. Rare survivors of the Scottish Reformation, they belong to the Royal Collection and are lent to the Scottish National Gallery.""",[
sp(.12,.5,.11,"The Trinity","God the Father holds the dead Christ on a throne, with the dove between them. The solemn group gave the church its dedication. A globe lies at his feet."),
sp(.37,.55,.11,"Cleric and organ","Edward Bonkil, identified by his coat of arms, kneels before an angel playing the organ. He may well have commissioned the whole work. The pipes rise tall behind them."),
sp(.63,.55,.11,"The king","James the Third kneels in ermine and red, with a saint standing behind and a young prince nearby. The likeness was probably based on drawings sent abroad."),
sp(.87,.55,.11,"The queen","Margaret kneels at her prayer desk, attended by an armoured saint with a banner. Her richly jewelled dress is painted with Flemish precision. Her crown marks her royal rank.")])

A('Q17036232','en:Triptych with Scenes from the Life of the Virgin',"""Four scenes under painted stone arches show the Annunciation, the Visitation, the Adoration of the Angels and the Adoration of the Magi.
Dieric Bouts painted this around 1445. It was in the Spanish royal collection by the reign of Philip the Second, recorded at the Escorial in 1584, and moved to the Prado in 1839. The two outer panels once worked as hinged wings, though all are now set together in one fixed frame. The carved looking arches carry further small scenes. The colours are clear and bright.""",[
sp(.14,.62,.11,"Annunciation","The angel greets Mary in a vaulted chapel. Her deep blue dress marks her out, and she will appear in it again in each following scene."),
sp(.37,.62,.11,"Visitation","Out of doors, Elizabeth greets her kinswoman before a winding road and a castle. The open landscape contrasts with the enclosed room beside it."),
sp(.63,.65,.11,"Adoration","Mary kneels before her newborn son with small angels, under a ruined shelter. The quiet act of worship turns the birth into a devotion."),
sp(.87,.55,.11,"The Magi","The visiting kings in rich robes present their gifts. The procession from the wider world completes the story told across the panels. The stable and animals are only lightly shown.")])

A('Q18399815','en:The Fall of the Damned (Bouts)',"""Naked men and women tumble and struggle among rocks and flames as grotesque demons drag, bite and torment them.
This was the hell wing of a Last Judgment ordered from Dieric Bouts for the town hall of Louvain in 1468. The central panel is lost, but this shutter and its companion showing the ascent of the blessed survive. A judgment scene in a town hall reminded magistrates and citizens that their own acts would be weighed. It is in Lille, on loan from the Louvre.""",[
sp(.45,.83,.16,"The rising woman","Near the bottom a pale figure clutches her head as creatures close in. Her open despair brings the general horror down to one person."),
sp(.5,.55,.2,"Heap of bodies","Limbs cross and tangle in a mass of falling figures. The painter shows each body with cool exactness, which makes the scene more disturbing."),
sp(.45,.12,.17,"Flying demons","Winged creatures swoop through a dark sky carrying victims downward. Their invented shapes join parts of different animals. Some have bat like wings and long claws."),
sp(.18,.33,.17,"Burning rocks","Jagged cliffs and glowing openings form the landscape of punishment, a barren contrast to the garden on the other wing. Smoke and fire fill the hollows.")])

A('Q18384768','en:The Ascension of the Elect (Bouts)',"""An angel leads the saved, newly risen and unclothed, through a flowering garden towards a tall fountain, while others rise into a bright cloud.
Dieric Bouts painted this around 1470 as the wing opposite his Fall of the Damned, in a Last Judgment for the town hall of Louvain. Its imagery draws on Genesis, the Book of Revelation and a medieval tale of a journey through Purgatory and the earthly paradise. The central panel is lost. The painting is in Lille. The mood is calm and hopeful.""",[
sp(.33,.68,.15,"Angel guide","A winged figure in a heavy brocade cope, seen from behind, gathers the company and shows them the way with calm authority. His dark wings frame the scene."),
sp(.67,.6,.16,"The elect","Slender figures walk quietly with hands joined, their faces serene. Their order and stillness answer the chaos of the other wing. Some turn to look upward."),
sp(.37,.27,.12,"Fountain","A tall gothic fountain rises in the garden. It recalls the water of life and the river said to spring in paradise. Birds and water surround its base."),
sp(.55,.08,.14,"Opening sky","At the top a radiant break in the clouds receives small figures borne upward, the final stage of the journey from earth to heaven.")])

A('Q22262029','en:Martyrdom of Saint Erasmus (Bouts)',"""Saint Erasmus lies bound while men turn a windlass that draws out his entrails, as an emperor and courtiers watch in a quiet landscape.
Dieric Bouts painted this triptych before 1464 for the collegiate church of Saint Peter in Louvain. Erasmus was a bishop martyred in the fourth century. Saint Jerome and Saint Bernard stand in the wings within the same continuous countryside. All nine figures keep a remarkable calm, which turns a brutal subject into an object for steady meditation. The colours are clear and bright.""",[
sp(.5,.78,.16,"The martyr","Stretched on a board with only a cloth at his hips, the saint shows no struggle. His composure presents suffering accepted through faith. The windlass stands directly above him."),
sp(.58,.33,.13,"Emperor and court","Richly dressed observers, the emperor Diocletian among them, stand behind the frame of the windlass and look on without emotion. Their splendid clothes catch the light."),
sp(.1,.45,.11,"Saint Jerome","In a cardinal's red robes, with a lion at his feet, the great scholar stands in one wing as a witness from a later age."),
sp(.9,.5,.11,"Saint Bernard","The abbot in a dark habit occupies the other wing, holding his staff. The wings frame the central ordeal with solemn stillness. His pale face is turned slightly inwards.")])

A('Q14940737','fr:Rixe de musiciens',"""Five half length figures crowd a dark space as two street musicians fight, one brandishing a knife, while others stare or grin.
Georges de La Tour painted this in the earlier part of his career, around the 1620s. It was once given to Caravaggio and was identified as La Tour's in 1958. The hard light and the unsparing faces of the poor show the Caravaggesque manner, yet the clear frieze of figures is the painter's own. The J. Paul Getty Museum acquired it in 1973.""",[
sp(.27,.4,.14,"Old hurdy gurdy player","A grey bearded man defends himself with a small blade. Players of this instrument were often blind, and his rivals may be testing whether he really is. His face is mercilessly detailed."),
sp(.62,.4,.14,"The lemon","The other bearded musician squirts lemon juice towards his rival's eyes, a cruel trial of his blindness. The clash of the two men forms the centre of the action."),
sp(.1,.35,.11,"Frightened woman","At one edge an old woman in a white head cloth looks out with mouth open, inviting the viewer to share her alarm. Her worn face is painted very frankly."),
sp(.9,.35,.11,"Grinning onlooker","A man in a plumed hat, holding a violin, smiles at us as though enjoying the quarrel, a note of bitter comedy. He seems to know we are watching.")])

A('Q3210847','en:Death of the Virgin (Christus)',"""The Virgin lies on a red bed surrounded by the apostles, while an angel flies outside and an open door looks onto a landscape.
Petrus Christus, the leading painter of Bruges after Jan van Eyck, made this around 1460 to 1465. It is his largest surviving work. Above the bed, angels carry the soul upward beneath a red canopy. It was once lent to the National Gallery of Art in Washington and now belongs to the Timken Museum of Art in San Diego. The mood is grave and hushed.""",[
sp(.13,.55,.14,"The dying Virgin","Pale in her white head cloth, Mary rests against the pillow. Those closest to her lean in, giving the scene an intimate hush. Her hands lie quietly on the coverlet."),
sp(.67,.7,.17,"Dark robed apostle","A tall barefoot figure stands before the bed and turns in quiet speech. His long dark garment is a strong upright accent. He stands out sharply against the red."),
sp(.38,.13,.16,"Angels and canopy","Red hangings are knotted above the bed while angels rise among them, taking the soul towards heaven as the body remains below. Their wings are dark against the light."),
sp(.82,.35,.16,"Open doorway","Beyond the room a road and countryside appear in clear daylight, with a flying angel. The view connects the solemn chamber with the everyday world.")])

A('Q17039684','en:Nødhavn Ved Norskekysten',"""A storm drives heavy seas into a rocky Norwegian harbour, where ships ride at anchor and people gather on the shore to watch.
Hans Gude completed this large canvas in 1873. It won a gold medal at the World Exhibition in Vienna that year and was later shown in Berlin and Dresden. The Bremen art society bought it, and it passed to the city's art museum before being sold, partly for its great size. Gude reused several of its motifs in later pictures. The sea dominates the scene.""",[
sp(.43,.57,.14,"Anchored ships","Tall masts sway in the swell within the shelter of the rocks. Their dark lines stand out sharply against the pale water and sky. Their sails are furled against the wind."),
sp(.68,.87,.13,"Watchers ashore","Women, children and others stand on the landing and follow the rescue with anxious attention, giving human scale to the weather. Their red clothes catch the eye."),
sp(.12,.87,.13,"Rowing boat","A small boat labours through the breaking waves near the shore. Its crew must pull hard against the force of the sea. Foam breaks around its bow."),
sp(.75,.4,.2,"Cliffs","Great rounded headlands enclose the refuge and soften into the haze, their shapes echoing the waves that run beneath them. Buildings cluster at their foot.")])

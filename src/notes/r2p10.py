import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q3705718','en:Deposition (Rosso Fiorentino)',"""Men on three ladders struggle to lower the body of Christ from a tall cross, while below them the Virgin swoons and Mary Magdalene throws herself at her feet.
Rosso Fiorentino signed and dated this large altarpiece in 1521. The sharp angular folds, strange colours and unstable poses broke with the balance of the previous generation, and it is widely thought to be his masterpiece. The flat greenish sky makes every figure stand out. It is in the civic museum of Volterra. The effect is strange, urgent and unforgettable.""",[
sp(.6,.22,.14,"The body of Christ","Greenish and limp, the dead weight slides down through the hands of the men who receive it. His face wears a faint, strange smile that has puzzled many who have looked closely at it."),
sp(.3,.12,.18,"Men on ladders","High on the cross beam the helpers shout, lean and grasp, their cloaks blown into stiff shapes. The sense of hurry and danger is quite unlike the calm of earlier versions of the subject."),
sp(.38,.9,.14,"Mary Magdalene","In a brilliant red dress she drops to her knees and reaches out to clasp the Virgin. This flash of colour and movement leads the eye from the lower edge into the grief above."),
sp(.82,.88,.13,"Saint John","Turned away with his head buried in his hands, the young disciple bends almost double. His hidden face expresses sorrow more powerfully than any open lament could have done.")])

A('Q3715966','en:Two Venetian Ladies',"""Two elaborately dressed women sit on a balcony, one holding a dog by the paws, surrounded by birds, vases and a small boy.
Vittore Carpaccio painted this panel around 1490. It is only part of a larger work: the upper section, showing hunting on the lagoon, is now in Los Angeles. Once taken to be courtesans, the women are now usually understood as wives waiting for their husbands to return from the hunt. It is in the Museo Correr in Venice. The quiet details reward a long, close look.""",[
sp(.6,.25,.14,"Seated lady","With her fair hair piled in curls and a pearl necklace, she gazes into the distance with an air of long boredom. A handkerchief hangs from her hand, neglected like the time she is passing."),
sp(.65,.55,.15,"Second lady","Bending forward, she teases one dog with a stick and lets another stand up with its paws in her hand. Even this play seems listless, done to fill the empty hours."),
sp(.45,.82,.12,"Little white dog","Upright on its hind legs, the small animal looks straight out of the picture, the only creature that seems to notice the viewer. Dogs were often associated with faithfulness in marriage."),
sp(.3,.1,.18,"Birds and vases","Doves and other birds perch along the marble rail beside glazed pots. Several of these objects and creatures have been read as emblems of love and married virtue.")])

A('Q3731236','en:Hercules and the Hydra (Pollaiuolo)',"""A muscular man wearing a lion skin strides forward with a raised club, seizing one of the writhing necks of a many headed monster.
Antonio del Pollaiuolo painted this tiny panel around 1475, a companion to one showing Hercules wrestling Antaeus. Though only a few inches high, it has the energy of a monumental work. The painter was famous for his study of the body in violent action. Behind stretches a wide river landscape. It is in the Uffizi. The colours are warm, clear and finely handled.""",[
sp(.45,.42,.18,"Hercules","Every muscle of the legs and torso is tensed as he drives forward and swings back. The hero is a study of force in motion, drawn with an almost scientific interest in anatomy."),
sp(.75,.7,.17,"The Hydra","Scaly coils wind round his leg while several heads hiss and snap. In the legend each severed head grew back, which made this one of the hardest of his labours."),
sp(.45,.13,.14,"Raised club","The knotted weapon cuts diagonally across the sky at the very top of the panel. It marks the instant before the blow lands and gives the composition its drive."),
sp(.2,.62,.15,"Distant plain","A river valley with fields recedes far below the fighters. The tiny, calm landscape makes the struggle in the foreground seem gigantic by comparison.")])

A('Q3685121','en:Lamentation of Christ (Correggio)',"""The dead Christ lies stretched across the lap of his fainting mother, while a woman weeps at his feet and a man climbs down a ladder behind.
Correggio painted this around 1524 as one of two canvases commissioned by a nobleman of Parma for a family chapel in a church there. The bodies are placed low and to one side, meant to be seen at an angle as one entered. The soft light and open emotion look forward to the Baroque. It is in the National Gallery of Parma.""",[
sp(.4,.7,.18,"The dead Christ","The long, pale body rests with head tipped back and one arm fallen. It is modelled so softly that it seems still warm, which makes the loss feel close and personal."),
sp(.35,.38,.15,"The Virgin","Her eyes close and her head falls as she swoons, supported by a companion. Her collapse echoes the lifelessness of her son and binds the two together in one movement."),
sp(.83,.55,.14,"Mary Magdalene","Sitting at Christ's feet with loosened golden hair, she clasps her hands and stares with red eyes. Her separate, inward grief balances the group on the other side."),
sp(.64,.2,.14,"Man on the ladder","Still descending after the task of taking down the body, he turns his back to the mourners. The ladder recalls the cross that stands just outside the view.")])

A('Q3863241','ca:La mort de Cèsar (Camuccini)',"""In a grand hall of the Roman Senate, Julius Caesar falls in his white toga as men with daggers close around him and others rise in alarm.
Vincenzo Camuccini completed this enormous canvas in the early nineteenth century, after work that began with a commission in 1793 from an English patron, the Earl of Bristol. The severe setting and clear gestures follow the neoclassical taste of the time, based on close study of ancient Rome. It is in the Capodimonte museum in Naples. The colours are strong and the drawing very clear.""",[
sp(.45,.55,.1,"Caesar","Stumbling with arms flung out, the dictator is the still pale point among the reds and blues. The painter shows the instant in which power passes from him to his killers."),
sp(.28,.65,.16,"Conspirators","Men lunge forward with blades drawn, their cloaks swinging. Each is given a different pose, so that the crowd reads as a sequence of single decisions to act."),
sp(.2,.2,.12,"Statue of Pompey","A tall marble figure looks down from a pedestal. Ancient writers told that Caesar fell at the foot of the statue of Pompey, the great rival he had defeated."),
sp(.75,.3,.2,"Senators rising","On the steps other members start from their seats and raise their hands in horror. They take no part, and their confusion spreads the shock across the whole hall.")])

A('Q3889272','en:Pala Portuense',"""The Virgin sits with the Child on a tall throne under an arch, between two female saints, with two churchmen standing below and a view of the sea through the base.
Ercole de' Roberti painted this between 1479 and 1481 for a church just outside Ravenna. The throne is raised on an open platform so that water and sky appear beneath it, a daring idea. Reliefs of stone and gold cover the architecture. It is in the Brera in Milan. The colours are bright and the detail is very rich.""",[
sp(.5,.35,.13,"Mother and Child","Enthroned far above the viewer, they are framed by the carved back of the seat and the great arch. The sharp, clear drawing is typical of the painters of Ferrara."),
sp(.3,.4,.11,"Female saints","Two women in red and white sit beside the throne, hands joined or holding books. Their solid, quiet forms flank the central pair like supporting pillars of the design."),
sp(.5,.73,.14,"Open base","Through slender columns we look out to a grey sea and sky. The gap makes the heavy throne seem to float, and probably refers to the coastal setting of the church."),
sp(.5,.88,.15,"Carved reliefs","The octagonal pedestal is covered with small scenes painted as if in stone and gold. They invite the worshipper to come close and read them one at a time.")])

A('Q3842681','en:Madonna of the Quail',"""A crowned Virgin in a dark mantle bends tenderly over her Child in a rose garden, with angels above and birds at her feet, one of them a quail.
The panel dates from around 1420 and is generally attributed to Pisanello. Its flowing lines, gold ground and love of birds and flowers belong to the International Gothic style then admired in courts across Europe. It was stolen from the museum in Verona in 2015 and recovered the following year. Every surface is worked with delicate decorative care.""",[
sp(.52,.3,.15,"Faces","The mother inclines her head until it almost meets the child's, within halos of worked gold. The soft, rounded features and intimate pose make a devotional image of great sweetness."),
sp(.69,.77,.13,"The quail","The plump speckled bird that gives the picture its name stands at the lower edge. It is observed from nature with the care for which Pisanello's animal drawings are celebrated."),
sp(.45,.17,.18,"Angels and crown","Two small angels with dark wings swoop down to hold a crown over the Virgin's head, their bodies curving to fit the pointed top of the panel."),
sp(.22,.6,.18,"Rose hedge","Flowers and goldfinches fill the ground around the figures. The enclosed garden was a familiar image of the Virgin's purity, turned here into a rich decorative pattern.")])

A('Q3842732','en:Madonna of Saint Francis (Correggio)',"""The Virgin and Child sit on a high throne between columns, while Saint Francis kneels below and other saints gather round, with small angels in the air.
Correggio painted this between 1514 and 1515 for a Franciscan church in his home town; he was still in his early twenties. The theme is the Virgin's intercession, with Francis bearing the marks of the stigmata. The soft modelling already shows the influence of Leonardo and Raphael. It is in Dresden. The design is balanced, warm and graceful throughout.""",[
sp(.5,.27,.14,"Mother and Child","Raised against a glow of light and cherub heads, the Virgin looks down and extends her hand towards Francis. This gesture is the hinge of the composition, linking heaven and earth."),
sp(.22,.65,.14,"Saint Francis","Kneeling in his brown habit with one hand open, he shows the wounds he received in imitation of Christ. His upward gaze answers the Virgin's lowered one."),
sp(.83,.62,.13,"John the Baptist","Standing in a red cloak, he looks out at the viewer and points to the throne, a role that draws the worshipper into the gathering."),
sp(.5,.73,.12,"Throne medallion","The pedestal carries an oval relief held by two little figures. Such details, painted as sculpture, add a learned ornament to the architecture of the altarpiece.")])

A('Q3842735','en:San Sebastiano Madonna',"""The Virgin and Child appear enthroned on clouds in golden light, above Saint Sebastian bound to a tree, Saint Roch asleep or swooning, and Saint Geminianus.
Correggio painted this around 1524 for a confraternity of Saint Sebastian in Modena. All three saints below were called upon against the plague, and the picture seems to give thanks or ask protection. The swirling clouds of angels foretell the painter's great ceiling decorations. It is in Dresden. The golden light unites heaven and earth in one warm and lively whole.""",[
sp(.5,.22,.16,"Heavenly vision","The Virgin holds the Child amid a burst of warm light ringed with faint angel faces. No solid throne is shown, only cloud, so that the group seems to have just appeared."),
sp(.17,.65,.14,"Saint Sebastian","Tied to a tree with his arms behind him, he lifts his face to the vision with joy instead of pain. The strong light models his youthful body."),
sp(.77,.78,.16,"Saint Roch","Slumped at one side in pilgrim's clothing, the healer of plague victims lies with eyes closed, receiving the vision as if in a dream."),
sp(.48,.72,.14,"Saint Geminianus","The patron bishop of Modena kneels and turns to the viewer, pointing upward. He acts as the go between for his city and the figures above.")])

A('Q3842746','en:Madonna and Child with Cherubs',"""The Virgin, in a green radiance, holds the standing Child to her, while a group of small angels tumble and embrace in the darkness below her.
Rosso Fiorentino painted this between about 1512 and 1517, early in his career in Florence. It was originally on wood and was later moved to canvas. The odd glowing colour and restless infants show his independence from the calm style of his teachers. It was bought in Paris for the Hermitage. The effect is strange and lively, quite unlike earlier Madonnas.""",[
sp(.5,.2,.14,"The Virgin","Her pale oval face tilts beneath a dark hood with a slight, enigmatic smile. Rays of greenish light spread behind her head, an unusual substitute for a golden halo."),
sp(.35,.37,.14,"The Child","He climbs against his mother and hides his face in her breast, a natural, clinging gesture that contrasts with her formal frontal pose. His curls are touched with red."),
sp(.5,.85,.22,"Small angels","At the bottom curly headed infants push, hug and peer out. Their lively tangle forms a warm ring of flesh tones against the deep blue of the mantle."),
sp(.5,.6,.2,"Dark mantle","A great mass of blue and green cloth fills the middle of the picture and lifts the figure above the children, like a column rising out of the shadows.")])

A('Q3937591','fr:Portrait de Laura da Pola',"""A young woman in a rich dark gown with a gold patterned bodice holds a feather fan and looks out, with a green curtain behind her.
Lorenzo Lotto painted this in 1543 to 1544, as a companion to a portrait of her husband, Febo Bettignoli of Brescia. The painter kept careful account of his work, and his portraits are noted for their attention to the inner state of the sitter. This half length, life sized likeness is in the Brera in Milan. The deep colours give it great warmth.""",[
sp(.52,.28,.14,"Her face","With her hair bound in a jewelled headdress, she regards the viewer steadily but with a hint of reserve. The careful light on brow and cheek gives the head a calm presence."),
sp(.18,.65,.15,"Feather fan","A soft white plume on a gold chain is held low at one side. It was a fashionable and costly accessory that signalled the family's standing."),
sp(.5,.55,.18,"Bodice","Gold embroidery covers the front of the dark velvet dress in a dense pattern. Lotto renders each thread's glint without losing the shape of the body beneath."),
sp(.83,.25,.17,"Green curtain","A heavy drape drawn across one side supplies the strongest colour and sets off the crimson of the chair back and sleeves against it.")])

A('Q3937678','en:Young Knight in a Landscape',"""A young man in black armour stands full length in a landscape crowded with plants and animals, drawing or sheathing his sword, while a horseman rides behind.
Vittore Carpaccio painted this and dated it 1510. If it is a portrait, as seems likely, it is the earliest full length one known in Western painting. The identity of the knight is debated, and the flowers and creatures around him carry symbolic meanings, chiefly of virtue. It is in the Thyssen-Bornemisza Museum in Madrid. The detail repays long and careful looking.""",[
sp(.5,.3,.13,"The young knight","His pale face with long fair hair looks past us with a thoughtful, somewhat sad expression. This quiet mood has led some to think he was painted as a memorial."),
sp(.48,.65,.18,"Armour","The polished plates reflect light from the surroundings and are described piece by piece. His hands rest on the hilt and scabbard in a gesture that may show restraint."),
sp(.2,.48,.14,"Mounted squire","A rider in bright colours carrying a lance emerges by the castle wall. He is often linked with the knight as his attendant or as another moment of his life."),
sp(.5,.9,.25,"Plants and animals","Lilies, herbs, a stoat and other creatures fill the foreground with minute exactness. A scroll nearby bears a motto about preferring death to dishonour.")])

A('Q3937719','en:Portrait of a Young Man with a Lamp',"""A young man with long reddish hair, black cap and dark coat stares directly out, against a white brocade curtain with a narrow opening at one side.
Lorenzo Lotto painted this around 1506, probably while working at Treviso. Through the gap in the curtain a small lamp burns in the dark, a detail that has been much discussed and is often thought to refer to mortality or to the sitter's name or fate. It is in the Kunsthistorisches Museum in Vienna. The effect is direct and strangely modern.""",[
sp(.45,.33,.16,"Searching eyes","Large, light eyes under level brows meet the viewer without any softening. The painter records the shape of nose and lips honestly and gives the whole face great intensity."),
sp(.95,.12,.07,"The lamp","A tiny flame glows in the darkness behind the curtain. So small that it is easily missed, it is the clue from which the picture takes its usual name."),
sp(.15,.2,.18,"Brocade curtain","The pale patterned cloth with its creases makes a shallow, bright backdrop. It pushes the dark figure forward and hides most of what lies beyond."),
sp(.5,.82,.22,"Black coat","The buttoned dark garment forms a plain broad triangle. Its simplicity concentrates all the interest on the face above the narrow white edge of the collar.")])

A('Q3947097','en:Saint Francis Embracing Christ on the Cross',"""A friar in a brown habit embraces the body of Christ, who reaches down from the cross with one freed arm, while little angels hold an open book.
Bartolomé Esteban Murillo painted this in 1668 to 1669 as part of a series for the Capuchin church in Seville. Francis sets his foot on a globe to show that he has rejected the world. The soft golden haze and tender gestures turn a vision into something intimate. It is in the Museum of Fine Arts in Seville.""",[
sp(.5,.3,.14,"Christ","Still nailed by one hand, he lowers the other to rest on the friar's shoulder and bends his head to meet his gaze. The response of the crucified is the miracle shown."),
sp(.36,.55,.15,"Saint Francis","Wrapping both arms round the body, he looks up with complete devotion. The rough habit and bare feet express the poverty he chose as his way of life."),
sp(.18,.92,.11,"The globe","Under the saint's foot a dark sphere stands for worldly goods and ambitions, which he pushes away as he turns to Christ. It is painted as a solid ball."),
sp(.82,.33,.14,"Angels with a book","Two small figures display pages bearing words from the Gospel about renouncing all possessions, which explain the meaning of the embrace below them. Their wings are softly painted.")])

A('Q3948677','en:Saint Augustine in His Study (Carpaccio)',"""A scholar pauses with his pen raised at a desk in a spacious room filled with books and instruments, gazing towards the window while a small white dog watches.
Vittore Carpaccio painted this in 1502 for the Venetian confraternity of the Dalmatians. Saint Augustine is writing a letter to Saint Jerome when a light and a voice tell him that Jerome has just died. The painting is a celebrated picture of a Renaissance study. It still hangs in the confraternity's hall. The light is clear and the space carefully measured.""",[
sp(.7,.48,.13,"Augustine","Lifting his pen and turning his head, he is arrested by something we cannot see. The whole quiet room seems to hold still at the moment of the vision."),
sp(.18,.86,.09,"The dog","Sitting upright in the open floor and looking towards its master, the little animal is one of the best loved details in Venetian painting."),
sp(.45,.4,.14,"Altar niche","At the back a red niche holds a statue of the risen Christ, with a mitre and staff nearby that mark the writer's office as a bishop."),
sp(.9,.82,.14,"Books and music","Open volumes and sheets of music lie about the floor and desk. With scientific instruments on the shelves they show the breadth of his learning.")])

A('Q4009968','en:Madonna and Child with Saints Dominic and Thomas Aquinas',"""The Virgin sits holding the standing Child, with Saint Dominic on one side and Saint Thomas Aquinas on the other, each displaying an open book.
Fra Angelico painted this fresco around 1435 in the dormitory of his own Dominican convent at Fiesole, where the friars would pass it daily. After the convent was suppressed it was cut from the wall and eventually came to Russia. The calm arrangement and pale colours suit its purpose. It is in the Hermitage. The mood is one of quiet, steady devotion.""",[
sp(.5,.45,.17,"Mother and Child","The Child stands on his mother's knee in a simple tunic and faces the friars who would look up at him. The group is grave, gentle and easy to take in at a glance."),
sp(.16,.35,.15,"Saint Dominic","The founder of the order, with a star above his head and a book in his hands, looks outward as an example of prayer and study."),
sp(.83,.35,.15,"Thomas Aquinas","The great teacher of the order holds his open volume towards the viewer. A small sun on his breast is one of the signs by which he is recognised."),
sp(.5,.9,.3,"Painted ledge","A plain band with coloured panels runs below the figures like a step. It links the painted space to the real wall of which it was once part.")])

A('Q4892369','en:The Spanish Vicarage',"""In a richly furnished sacristy a wedding party gathers round a table where the groom bends to sign the register, while guests chat and others wait.
Mariano Fortuny worked on this small, brilliant painting between 1868 and 1870. The costumes are those of the later eighteenth century. Its jewel like colours and dazzling touch caused a sensation in Paris and made the painter one of the most sought after of his day. It is in the National Art Museum of Catalonia. The small scale holds a great wealth of incident.""",[
sp(.4,.62,.11,"Signing the register","The groom stoops over the table to write his name, watched by officials. This dry legal moment, rather than the ceremony itself, is the centre of the story."),
sp(.57,.62,.11,"The bride","In a pale gown she turns to talk with a companion holding a fan, apparently more interested in her friends than in the paperwork. Her veil and fan catch the light."),
sp(.83,.67,.15,"Waiting guests","Seated along the wall, figures in colourful dress gossip and lounge. Each is sketched with a few lively strokes that suggest character and costume at once."),
sp(.3,.18,.2,"Ornate interior","Gilded ironwork, a great lamp, carved cupboards and dark hangings fill the upper part with a wealth of detail that shows the painter's love of fine objects.")])

A('Q5227954','en:Daughters of Revolution',"""Three elderly women stand stiffly before a framed picture of Washington crossing the Delaware, one of them holding a china teacup.
Grant Wood painted this in 1932 and called it his only satire. He had been angered when members of a patriotic society objected to a stained glass window he had designed, because the glass was made in Germany. The picture behind them is itself by a German born painter. It is in the Cincinnati Art Museum. The sharp, smooth style makes the joke plain.""",[
sp(.55,.6,.13,"Teacup","A hand with a lifted little finger holds a fragile blue patterned cup. The genteel gesture mocks the distance between these ladies and the rough fight for independence they claim."),
sp(.75,.5,.15,"Spectacled woman","Lips pressed into a thin smile and eyes behind round glasses, she looks at the viewer with self satisfaction. Her beads and collar are painted with sharp precision."),
sp(.1,.55,.15,"Lace and pearls","The woman with white hair wears a lace collar and a patterned dress, emblems of respectability that the painter records without any softening. Her eyes are narrowed."),
sp(.62,.2,.2,"Washington's crossing","The famous scene of the general standing in a boat among ice floes fills the frame behind. It was painted by Emanuel Leutze, who was born in Germany.")])

A('Q5561848','en:The Tailor (Moroni)',"""A young man in a cream doublet and red breeches stands at a table with shears in his hand and looks up from a piece of black cloth.
Giovanni Battista Moroni painted this between about 1565 and 1570. The sitter has traditionally been taken for a tailor at work, and he may have belonged to a family in the cloth trade. It was most unusual to portray someone in the act of working with such dignity. It is in the National Gallery, London. The colours are restrained and beautifully observed.""",[
sp(.47,.2,.14,"Direct look","He raises his eyes to the viewer as if we had just come into the shop. The alert, appraising glance might be that of a man measuring a new customer."),
sp(.43,.88,.13,"Shears","The large scissors rest in his right hand, ready to cut. They are the sign of his craft, held as naturally as another sitter might hold a book or sword."),
sp(.75,.82,.16,"Black cloth","Chalk marks show on the dark fabric laid on the table. The work has been planned and is about to begin, which gives the portrait its sense of a paused moment."),
sp(.45,.48,.2,"Doublet","The pale, pinked jacket is painted in subtle greys and creams that catch the side light. It shows a well dressed man, not a poor labourer.")])

A('Q6102310','fr:Rébecca et Éliézer',"""At a well outside a town a traveller drinks from a jar held by a young woman, while three others look on with curiosity.
Bartolomé Esteban Murillo painted this around 1660. In the Book of Genesis Abraham sends his servant Eliezer to find a wife for his son Isaac, and the man knows Rebecca by her kindness in giving him water. The painter treats it like a scene from daily life in Andalusia. It is in the Prado. The warm browns and reds hold the group together.""",[
sp(.3,.3,.12,"Eliezer drinking","The servant bends eagerly to the jar, his staff in hand and his travelling clothes worn from the road. This simple act is the sign he had prayed for."),
sp(.45,.3,.12,"Rebecca","In a white blouse and red skirt she tips the vessel carefully for him and watches as he drinks, generous and as yet unaware of what it will lead to."),
sp(.75,.4,.18,"Companions","Three women pause over their own jars and exchange glances. Their poses and faces give the scene the air of village talk around a well."),
sp(.53,.83,.13,"Clay jar","A large earthen pitcher stands on the ground in front, painted with solid realism. The painter's feeling for humble objects is part of the charm of the picture.")])

A('Q5824293','en:The Jewish Cemetery',"""White tombs stand beside a rushing stream under a stormy sky, with a ruined building behind, a bare dead tree in front and a faint rainbow at one side.
Jacob van Ruisdael painted this around the middle of the seventeenth century. The tombs are those of the Jewish burial ground at Ouderkerk near Amsterdam, but the ruins and hills are invented. The whole is often read as a meditation on death and the hope that follows. It is in the Detroit Institute of Arts. The colours are deep and the mood solemn.""",[
sp(.6,.77,.14,"The tombs","The pale stone monuments catch a shaft of light and stand out sharply. They were real graves, which the artist had drawn, set into an imagined wild landscape."),
sp(.86,.7,.13,"Dead tree","A bleached and broken trunk rises at the edge, its bare branches echoed by fallen wood in the water. It is a clear emblem of the end of life."),
sp(.4,.42,.14,"Ruin","The broken walls of a great building loom on the hill, a reminder that even works of stone decay with time. Trees grow up beside it."),
sp(.15,.4,.14,"Rainbow","A thin arc appears through the dark cloud. Together with the green living trees it offers a sign of promise amid the signs of loss.")])

A('Q6675297','en:Looking Down Yosemite Valley, California',"""Sheer granite cliffs rise on both sides of a broad valley, which opens towards a glowing evening sky, with a river winding through meadows below.
Albert Bierstadt painted this in 1865. It was the first of his very large views of Yosemite, a subject he would return to often, and it was based on sketches made on a journey two years before. Such pictures shaped how Americans imagined the West. It is in the Birmingham Museum of Art in Alabama. The effect is vast, calm and very bright.""",[
sp(.18,.35,.18,"Western cliffs","Tall spires and buttresses of rock stand in warm shadow against the sky. Their size is measured by the tiny trees that cluster at their feet."),
sp(.62,.55,.16,"Golden haze","Low sunlight floods the far end of the valley and dissolves the distant forms. This radiance gives the real place the air of an earthly paradise."),
sp(.88,.5,.14,"Sheer wall","A vast dark face of stone drops almost straight from the upper edge, framing the view like the wing of a stage set. Its light is soft."),
sp(.45,.8,.22,"River and meadow","Still water and grass with scattered trees lie in the foreground. No people appear, so the land seems untouched and waiting to be seen.")])

A('Q6745929','it:L\'odalisca',"""A nude woman lies asleep on white sheets in a richly furnished interior, while a man seated behind her plays a long necked stringed instrument.
Mariano Fortuny painted this in Rome in 1861, as one of the works he had to send home under the terms of his scholarship from Barcelona. It follows a long European tradition of imagined eastern scenes, fed also by the painter's recent visit to Morocco. It is in the National Art Museum of Catalonia. The colours are rich and the handling brilliant.""",[
sp(.4,.6,.2,"Sleeping figure","She stretches across the whole width of the canvas with head thrown back and dark hair spilling down. The warm pale tones of the body are the brightest thing in the room."),
sp(.82,.35,.15,"Musician","A bearded man in a turban bends over his instrument in the shadow, absorbed in his playing and seemingly unaware of the viewer. His face is half hidden."),
sp(.3,.25,.18,"Green hanging","A heavy curtain and carved, inlaid furniture close off the back of the space, painted with the quick sparkle that became the artist's hallmark."),
sp(.5,.85,.22,"White sheets","Rumpled linen and drapery are laid on in broad creamy strokes that set off the smoother painting of the skin above. Folds catch the light.")])

A('Q6805218','en:Medea (Sandys painting)',"""A dark haired woman stands behind a marble ledge of strange ingredients, clutching at her red bead necklace as she casts something into a small brazier.
Frederick Sandys painted this on panel in 1868. In Greek legend Medea was a sorceress who helped Jason win the golden fleece and took terrible revenge when he abandoned her. The Royal Academy did not hang the picture that year but showed it the next. It is in the Birmingham Museums. The colours glow against the flat gold. The mood is tense.""",[
sp(.47,.25,.14,"Her face","With eyes turned upward and lips parted, she seems both entranced and in anguish. The model's strong features are framed by a mass of black hair."),
sp(.4,.5,.14,"Hand and coral","Her fingers pull tensely at the strings of red beads. The gesture betrays violent feeling in an otherwise still and frontal figure. Her nails press at the throat."),
sp(.53,.84,.15,"Spell ingredients","A burning brazier stands among toads, shells and dried plants on the ledge, each painted with exact detail as the apparatus of her magic."),
sp(.15,.18,.16,"Golden background","A gilded screen with a ship and the fleece on a tree recalls the voyage of the Argo, the earlier part of her story.")])

A('Q7715196','en:The Babylonian Marriage Market',"""Young women sit in a row waiting their turn, while one stands veiled on a platform before a crowd of bidding men.
Edwin Long painted this large canvas in 1875. It illustrates an account by the Greek historian Herodotus of an annual auction in Babylon at which women were sold as brides. The careful archaeological detail drew on objects in the British Museum, and viewers saw in it a comment on marriage in their own day. It is at Royal Holloway, University of London. The colours are pale and clear.""",[
sp(.62,.25,.12,"On the block","A figure in white drapery is unveiled before the buyers with her back to us. We are placed behind the platform and do not see the face that they see."),
sp(.45,.7,.24,"The waiting row","Each woman is given a different expression and posture, from vanity to fear and resignation. Together they turn a distant custom into a series of personal feelings."),
sp(.23,.3,.14,"Auctioneer","A man stands with arm outstretched, directing the sale. His business like gesture treats the matter as ordinary trade. He wears long robes. He faces the crowd."),
sp(.8,.2,.2,"Decorated wall","Painted and carved ornament with Assyrian motifs covers the background, the result of the painter's study of ancient reliefs and tiles. Blue tiles run across it.")])

A('Q7763918','en:The Shop Girl',"""Inside a Paris shop a young woman in black holds the door open and looks at us, with a parcel in her hand, as ribbons and fabric spill over the counter.
James Tissot painted this between 1883 and 1885 as part of a series on the women of Paris in their various occupations. The viewer is placed in the position of a departing customer. Outside the window the life of the street goes on. It is in the Art Gallery of Ontario. The scene is bright, busy and very observant.""",[
sp(.62,.38,.13,"The assistant","Tall and neat in her plain dark dress, she gives a polite, professional glance. Her attention is turned to the customer, who is in effect the person looking at the picture."),
sp(.3,.5,.18,"Counter of ribbons","Loose coils of pink and red silk and pieces of cloth lie in disorder, suggesting the choosing that has just taken place. Lace lies beside them."),
sp(.33,.28,.15,"Window and street","Through the glass a man peers in and figures pass. The window frames the shop as a place where looking goes in both directions. A carriage wheel shows outside."),
sp(.3,.8,.15,"Chair","An empty wooden chair with a dark frame stands in the foreground, left pushed aside as though someone had just risen from it. It stands on a red rug.")])

A('Q9401827','en:The Entombment of Atala',"""At the mouth of a cave an old hooded priest and a young man lower the body of a young woman, who clasps a cross in her joined hands.
Anne-Louis Girodet painted this in 1808. It comes from Chateaubriand's novel of 1801, set in America, in which Atala, bound by a vow to remain unmarried, takes poison rather than break it, though she loves Chactas. The soft light and deep feeling look towards Romanticism. It is in the Louvre. The mood is hushed, tender and deeply mournful.""",[
sp(.68,.45,.14,"Atala","Pale and smooth, with eyes closed and hands folded on the crucifix, she seems to be sleeping. The light falls chiefly on her, making her the calm centre of the scene."),
sp(.3,.65,.14,"Chactas","Seated with bowed head, he clings to her legs and buries his face against them. His curved body expresses a grief that cannot be consoled."),
sp(.77,.3,.14,"The hermit","The old priest in a brown hood supports her shoulders with solemn care. His presence gives a Christian meaning to the burial in the wilderness."),
sp(.28,.15,.12,"Distant cross","Outside the cave a small cross stands against the evening sky, echoing the one in her hands and pointing to the faith that shaped her fate.")])

A('Q11864003','en:The Attack (painting)',"""A great eagle with two heads swoops on a fair haired young woman and tears at a large book that she clutches, on a rocky shore under a storm.
Edvard Isto painted this in 1899. The woman is the Maiden of Finland, the book is the law, and the double headed eagle stands for imperial Russia, which that year moved to limit Finnish self government. It became one of the most famous Finnish images. It is in the National Museum of Finland. The colours are vivid and the meaning is plain.""",[
sp(.55,.18,.22,"The eagle","Dark wings spread across the upper canvas as the bird drives down with beak and talons. Its two heads make the reference to the Russian arms unmistakable."),
sp(.45,.35,.11,"Book of law","The heavy volume is the object of the struggle. Its pages are being torn, as the painter and many of his countrymen felt their rights were."),
sp(.38,.65,.18,"The maiden","In a white dress with a blue sash, the colours later associated with the nation, she braces herself and refuses to let go. Her hair streams out in the wind."),
sp(.8,.55,.17,"Stormy sea","Grey clouds and breaking waves surround the rocks. The harsh weather turns a political allegory into a scene of immediate physical danger. Spray flies from the waves.")])

A('Q11789741','en:Nativity (Barocci)',"""The Virgin kneels in a dim stable, opening her hands before the infant who lies glowing in the manger, while Joseph opens the door to shepherds.
Federico Barocci painted this in 1597 for Francesco Maria the Second, Duke of Urbino, who later sent it as a gift to the queen of Spain. The soft pinks and yellows, the light radiating from the child and the intimate setting show the painter at his most tender. It is in the Prado. The colours are soft and the mood warm and joyful.""",[
sp(.52,.52,.14,"Mary","Half kneeling in rose and yellow, she spreads her hands in wonder and bends towards her son. The graceful movement leads the eye directly across to the manger."),
sp(.83,.68,.13,"The child","Wrapped in white and resting on a blue cloth, the baby is the source of a warm glow that lights his mother's face. His small face is turned to her."),
sp(.25,.28,.14,"Joseph","At the door he turns and points back into the stable, inviting the shepherds who peer in from outside to come and see. He wears a yellow cloak."),
sp(.92,.4,.1,"Ox and ass","The heads of the animals push forward from the shadows beside the manger, watching quietly over the newborn. Their soft muzzles catch the light.")])

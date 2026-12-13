import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q21693177','en:The Hurdy-Gurdy Player with a Dog',"""A blind street musician stands against a bare wall, turning the handle of his hurdy-gurdy and singing, while a small dog curls on the ground at his feet.
Georges de La Tour painted this tall canvas around 1622, early in his career. It belongs to a group of pictures of beggar musicians, made in the clear daylight manner that came before his famous candlelit scenes. At a time when elegant Mannerist art was in favour, he showed poor people with plain and unsparing truth. It is in the museum at Bergues in northern France.""",[
sp(.48,.14,.11,"Singing head","The mouth hangs open and the eyes are closed. The painter records the lined face and grey beard of an old man without trying to make him picturesque."),
sp(.62,.34,.13,"Hurdy-gurdy","Held against the body, the instrument is played by turning a wheel against its strings. Its droning sound was the familiar music of wandering beggars."),
sp(.28,.89,.13,"Little dog","Curled up tightly near the man's shoes, the dog is his guide and only company. It adds a touch of warmth to a bare and lonely scene."),
sp(.3,.35,.18,"Long cloak","The heavy cloak falls in broad grey folds from the shoulders. Its simple mass gives the thin figure an unexpected dignity against the plain background.")])

A('Q29644867','fr:Saint Thomas à la pique',"""A bald, bearded man in a pale tunic and dark blue cloak holds a lance and a thick book, looking down with a grave expression.
Georges de La Tour painted this Saint Thomas some time between about 1620 and 1635. The apostle is known by his attributes: the lance recalls the manner of his martyrdom, and the book his mission of preaching. A restrained range of colour and a strong fall of light invite quiet contemplation. The Louvre bought the canvas in 1988 with the help of a public subscription.""",[
sp(.5,.22,.16,"Furrowed brow","Light falls on the bare head and deep creases. The saint seems sunk in thought, a man of flesh and age rather than an ideal figure."),
sp(.12,.44,.14,"The lance","The broad metal head gleams near the edge. It is the sign by which Thomas is recognised, since tradition says that he died by a spear."),
sp(.55,.82,.14,"Thick book","Held close against his body, the volume is painted with worn pages and heavy binding. It stands for the teaching that the apostle carried abroad."),
sp(.62,.55,.18,"Buttoned tunic","The row of buttons and the stiff folds are observed with patient exactness. Such concrete detail brings the sacred figure into the painter's own world.")])

A('Q118895167','fr:Les Joueurs de dés (Georges de La Tour)',"""Four players lean over a small table to watch the dice by candlelight, while a man at the side draws on a pipe.
La Tour painted this canvas around 1650, near the end of his life. The flame, mostly hidden behind an arm, turns faces and sleeves a glowing red and cuts them out sharply against the dark. The simplified, smooth forms are typical of his late night scenes. The work came to the museum at Stockton-on-Tees in England as a bequest of Annie Elizabeth Clephan in 1930.""",[
sp(.5,.82,.13,"The dice","The small cubes on the tabletop are the point on which every gaze converges. Their fall will decide the stake, and the room holds its breath."),
sp(.57,.23,.13,"Player in armour","Facing us behind the table, the figure wears a gleaming breastplate and looks down calmly. The candle from below models the face like polished wood."),
sp(.1,.14,.13,"Pipe smoker","At the edge a man raises a pipe to his mouth, apart from the game. Some have suspected that such onlookers are not as innocent as they seem."),
sp(.3,.45,.16,"Red sleeve","A large area of red glows where the light strikes it. These broad simple shapes give a crowded tavern pastime an almost solemn stillness.")])

A('Q3685129','en:Lamentation over the Dead Christ (Signorelli, Cortona)',"""Mourners crowd around the body of Christ lying on the ground, with the Crucifixion and the Resurrection acted out in the landscape behind.
Luca Signorelli painted the altarpiece in 1502 for the church of Santa Margherita in his home town of Cortona. That year his son Antonio died of the plague there; Vasari tells how the grieving father drew the body so as to remember it. The strong anatomy and vivid colours are typical of the artist. The panel is now in the Diocesan Museum.""",[
sp(.55,.6,.16,"The body","Christ lies across the foreground, pale and finely muscled. Signorelli was famous for his command of the nude, seen here in the service of mourning."),
sp(.26,.55,.14,"The Virgin","Supported by her companions, Mary sinks beside her son. The group of bowed heads and clasping hands carries the emotion of the whole picture."),
sp(.45,.25,.14,"The column","A tall shaft rises in the middle and recalls the scourging. It also divides the two events shown in the distance on either side."),
sp(.18,.12,.15,"Crucifixion behind","Far off, soldiers and crosses crowd a hill. By setting earlier and later events in one view, the painter tells the whole Passion story.")])

A('Q3973082','fr:Étendard de la Crucifixion',"""Christ hangs on a tall cross above a group of grieving women and the apostle John, with a wide landscape and pale sky beyond.
Luca Signorelli painted this at the start of the sixteenth century as a processional banner on canvas, with images on both faces. It was ordered by the town of Borgo San Sepolcro for the church of Sant'Antonio Abate, and was carried by members of a confraternity. It is displayed in the museum of Sansepolcro. The figures are large and clear, made to be read from a distance.""",[
sp(.48,.14,.16,"Christ crucified","The body hangs high against the sky, visible above the crowd in a procession. Its modelling shows the painter's close study of the human frame. It dominates the whole banner."),
sp(.3,.82,.18,"Fainting Virgin","Low in the foreground Mary collapses into the arms of the women. Their heaped robes make a heavy mass of colour beneath the upright cross. One woman bends low to support her."),
sp(.12,.45,.14,"Saint John","The young apostle stands with head raised or bowed in grief. His long garment and flowing hair mark him out at one side. His red and grey garments stand out clearly."),
sp(.68,.35,.18,"Umbrian landscape","Rocks, buildings and thin trees stretch behind, with tall poles. The calm country sets off the tumult of sorrow in front. A white house sits in the middle distance.")])

A('Q3889269','en:Sant\'Onofrio Altarpiece',"""The Virgin and Child sit on a high throne surrounded by saints, while a nearly naked angel tunes a lute on the steps below.
Signorelli painted the altarpiece in 1484 for Perugia cathedral at the order of Bishop Jacopo Vagnucci, who came from Cortona, the painter's own town. It is a sacred conversation, in which saints of different ages gather quietly around Mary. She holds a book, and the Child a white lily, sign of purity. It is in the cathedral museum in Perugia. The strong drawing already shows a mature hand.""",[
sp(.52,.22,.14,"Virgin and Child","Raised above the others on a classical throne, Mary reads while the infant holds his flower. A decorated arch with greenery crowns the group. The throne gives the composition a strong central axis."),
sp(.5,.73,.14,"Lute-playing angel","Seated on the step, the young musician bends over the instrument to tune it. The foreshortened, lifelike body was much admired in this painting. His pink flesh stands out against the step."),
sp(.12,.58,.15,"Saint Onuphrius","The hermit who gave the altarpiece its name is gaunt and bearded, covered only by leaves. His wiry body shows the painter's interest in anatomy. He leans on a staff beside the Baptist above him."),
sp(.83,.63,.16,"Saintly bishop","In a rich green cope and mitre, the old man reads intently. His vestments are painted with great care, and may honour the patron's office. His book is open wide before him.")])

A('Q3605540','en:Adoration of the Magi (Signorelli)',"""A dense crowd of kings, attendants and onlookers presses around the Virgin and Child in front of a tall building and a hilly distance.
Signorelli and his assistants painted this large panel around 1493 to 1494. It was probably the first work he made in Città di Castello, where it stood over the high altar of the monastery church of Sant'Agostino. It was the main part of an altarpiece that has since been dispersed, with small panels from its base now in other collections. It is in the Louvre.""",[
sp(.53,.72,.13,"Mother and Child","Seated low in blue, Mary presents the infant to the visitors. In the press of bodies this calm pair is the point that everything serves. The oldest visitor kneels close before the child."),
sp(.82,.68,.15,"Standing king","A figure in flowing green and red robes holds himself with courtly grace. The rich dress shows the splendour expected of the eastern visitors. The figure's long cloak falls in heavy, sculptural folds."),
sp(.25,.55,.18,"Crowded retinue","Helmets, turbans and caps pile up in rows. The painter takes the chance to show men in many poses and from many angles. Some look toward the child while others talk among themselves."),
sp(.45,.2,.2,"Winding distance","Riders and walkers descend through a landscape of hills and buildings. They suggest the long journey that brought the Magi to Bethlehem. The classical building at one side frames this view into depth.")])

A('Q3605554','it:Adorazione dei pastori (Signorelli)',"""Shepherds and angels kneel around the newborn child, who lies on the bare ground before a rocky cave and a distant town.
Signorelli and assistants painted the altarpiece around 1496 for the church of San Francesco in Città di Castello, probably the second work he made in that town. Much of it was carried out by his workshop. After the religious houses were suppressed it passed through the art market, and the National Gallery in London bought it in 1882. The kneeling ring gives the crowded scene its order.""",[
sp(.55,.86,.1,"The infant","The tiny child lies alone on the earth with open space around him. This simple placing makes the smallest figure the centre of attention. Its pale body is picked out against the dark brown ground."),
sp(.52,.62,.11,"Praying Virgin","Mary kneels with joined hands, facing outward and down. Her dark mantle forms a quiet shape among the bustle of arriving figures. Angels in bright robes kneel beside her in the same attitude."),
sp(.22,.7,.17,"Eager shepherds","The herdsmen crowd in from one side, one of them bending low. Their movement contrasts with the stillness of the holy family. One wears a broad hat and carries the tools of a countryman."),
sp(.2,.1,.13,"Angel's message","High in the sky an angel appears, a reference to the announcement made to the shepherds in the fields before they came. Rocks and a temple-like building rise in the distance below.")])

A('Q3685501','en:Communion of the Apostles (Signorelli)',"""Christ stands in a classical hall and distributes the bread to his apostles, who crowd and kneel around him.
Signorelli painted this around 1512. The subject, in which Christ gives communion directly to his followers instead of sitting at supper, was unusual in Italy. It was inspired by an altarpiece by Justus of Ghent that the painter had seen in Urbino. The brightly dressed figures form a pyramid before an architecture that recalls the work of Perugino. It is in the Diocesan Museum at Cortona.""",[
sp(.5,.33,.13,"Christ with the bread","Tall in red and blue at the centre, he holds a dish and offers the host. The gesture turns the Last Supper into an act of worship."),
sp(.18,.68,.17,"Kneeling apostles","Figures in yellow, green and blue drop to their knees with raised faces. Their devout poses show the viewer how to receive the sacrament. Some press their hands together while others cross them on their breasts."),
sp(.5,.1,.18,"Open arches","Pillars with carved ornament frame a view of sky. The orderly architecture gives the gathering a solemn and ideal setting. Inscriptions and reliefs decorate the upper part of the building."),
sp(.52,.9,.18,"Tiled floor","The squares of coloured paving recede sharply toward Christ. They build a clear space and lead the eye straight to him. The geometry shows the painter's interest in measured perspective.")])

A('Q3207678','en:Lamentation over the Dead Christ (Perugino)',"""The body of Christ rests on a white cloth, supported by his followers, as women and disciples gather close before a calm lake and hills.
Perugino painted this in 1495 for the Poor Clares of the convent of Santa Chiara in Florence. It was greatly admired at the time and inspired later pictures of the same theme by Fra Bartolomeo and Andrea del Sarto. Carried to Paris during the Napoleonic occupation, it later returned. It hangs in the Palazzo Pitti. Its calm balance was much imitated.""",[
sp(.35,.72,.18,"The body of Christ","Held in a half-seated position on the pale sheet, the figure is serene and unmarked by violent suffering. Its smooth forms catch a gentle light. A loincloth and the white sheet set off the pale skin."),
sp(.52,.62,.11,"Mother and son","Mary, veiled in white and black, takes his hand and gazes at his face. The gaze between them is the emotional heart of the work. Her companions lean close to support her in her sorrow."),
sp(.5,.45,.14,"Raised hands","A woman behind spreads her hands in surprise and grief. Around her each face shows a different, restrained degree of sorrow. Red, green and dark mantles make a rhythm of colour across the group."),
sp(.45,.18,.25,"Lake and hills","The wide, still landscape with slender trees is Perugino's hallmark. Its peace surrounds the mourning and softens it. A town or buildings can be glimpsed far away beside the water.")])

A('Q3213783','de:Maria mit Kind und Johannesknaben (Perugino)',"""The Virgin, seen to the knees, holds the plump Christ Child, while the young John the Baptist presses close with folded hands.
Perugino painted this small panel on poplar around 1495. It is a work for private devotion, built from a few simple, rounded forms against a soft landscape and clear sky. Mary tilts her head slightly and looks out with a mild, thoughtful gaze. The Städel Museum in Frankfurt has owned the picture since 1832, when it was bought in Munich. The mood is quiet, tender and unhurried.""",[
sp(.52,.22,.15,"Gentle face","The oval face with its lowered, dreamy eyes is the sweet type for which the painter was famous and which the young Raphael learned from him. A thin halo circles her head above the neatly parted hair."),
sp(.48,.68,.17,"The Child","Sitting upright in his mother's hands, the infant is solid and lively. His look and posture link him with the other child beside him. Her large hands support him securely from beneath and around the middle."),
sp(.14,.72,.14,"Young Saint John","The little Baptist joins his hands in prayer. His presence looks forward to his later role of recognising and announcing Christ. His curly fair hair and round face resemble those of the Christ Child."),
sp(.83,.55,.17,"Soft landscape","Trees and hills dissolve into pale blue distance. The quiet background keeps all attention on the figures while giving them air. Her red dress and blue mantle stand out clearly before it.")])

A('Q3213789','en:Madonna and Child Enthroned with Saints John the Baptist and Sebastian',"""The Virgin sits on a carved throne with the Child, flanked by John the Baptist and the young Sebastian, under a tall arch opening onto blue sky.
Perugino painted this in 1493 for the chapel of the convent of San Domenico at Fiesole, commissioned by Cornelia Salviati, widow of a Venetian merchant, and her son. That year the painter married Chiara Fancelli, and her face is said to be the model for the Madonna. The panel is in the Uffizi. The symmetry gives the altarpiece its stillness.""",[
sp(.52,.3,.13,"The Madonna","Seated high and still, Mary looks down with a soft, serious expression. Tradition holds that the painter gave her the features of his young wife. A thin halo and dark mantle set off her face against the sky."),
sp(.17,.45,.18,"John the Baptist","Lean and wrapped in red, he holds a slender cross and points to the Child, fulfilling his role as the one who announces. His bare legs and rough garment recall his life in the wilderness."),
sp(.83,.48,.18,"Saint Sebastian","Pierced by arrows yet perfectly calm, the youth looks upward. His smooth nude body shows the grace that made such figures popular. Tradition invoked him as a protector against outbreaks of the plague."),
sp(.52,.87,.14,"Carved throne","The base is decorated with painted ornament in the classical taste. It raises the holy group above the saints at either side. Its shape echoes the solid forms of the architecture above.")])

A('Q3212610','en:San Francesco al Prato Resurrection',"""Christ rises in an almond-shaped glory above his empty tomb, holding a banner, as angels attend him and soldiers sleep or wake below.
Perugino received the commission in 1499 for the church of San Francesco al Prato in Perugia, and finished it around 1501. Napoleon's occupation took it to Paris; it came back to Italy in 1815 and has since hung in the Vatican picture gallery. Some scholars have looked for the hand of the young Raphael in it. The design is clear, balanced and formal.""",[
sp(.5,.28,.17,"Risen Christ","Surrounded by a mandorla of light, he floats calmly with his banner of victory. The upright pose is the still axis of the composition. His red cloak falls loosely and leaves the chest with its wound bare."),
sp(.18,.33,.13,"Attendant angels","One on each side, they bow in mid-air with fluttering ribbons and drapery. Their matching poses give the upper part a formal grace. Their feet rest on small clouds that hold them up in the sky."),
sp(.5,.75,.14,"Empty tomb","The stone chest with its raised lid is drawn in careful perspective. It divides the sleeping guards and proves that the body has gone. The lid lies at an angle, as if pushed aside with great force."),
sp(.18,.83,.17,"Guards","Soldiers in bright armour sprawl or start up around the base. Their confusion contrasts with the serenity of the figure overhead. One raises an arm to shield his eyes while others remain asleep.")])

A('Q282277','en:The Circumcision (Parmigianino)',"""In a night scene, the infant Jesus glows with light on a table as figures press in from every side around the old priest.
Parmigianino painted this small panel around 1523, before he left Parma for Rome. The circumcision of the child, described in the Gospel of Luke, was a common subject in church art. Vasari mentions a painting of the theme by the artist, but his description does not match this one, which is securely known only from the 1830s. It is in Detroit.""",[
sp(.52,.42,.12,"Radiant child","Light streams from the infant himself and illuminates the faces around him. In a dark picture he is the source of all brightness. Rays of white light spread from the small head into the shadows."),
sp(.42,.38,.11,"Old priest","The bearded man holds the child with careful hands. His venerable head stands out beside the young women and attendants. He bends over the task with grave and gentle attention to the infant."),
sp(.68,.82,.14,"Offerings","Doves and other gifts lie near the lower edge. They recall the offering that the law required after a first son was born. A green cloth covers the table on which the child is supported."),
sp(.5,.12,.2,"Temple columns","Great classical shafts rise into shadow behind the crowd, giving a setting of grandeur to a scene painted on a small scale. A dim sky and landscape can be seen beyond them at one side.")])

A('Q3839035','en:Lucretia (Parmigianino)',"""A young woman with elaborately braided hair raises her face in profile as she presses a dagger to her breast against a black ground.
Parmigianino painted this around 1540, and it is usually linked with a Lucretia that Vasari praised as the artist's final work. In Roman legend Lucretia took her own life after being violated by the king's son, and her death led to the overthrow of the monarchy. The painting came from the Farnese collection and is in Naples. The half-length format brings her very close.""",[
sp(.45,.2,.16,"Lifted profile","The face turns upward with parted lips, as in appeal to heaven. The clean outline has the refinement of an ancient cameo. Light falls sharply on brow, nose and throat against the black."),
sp(.6,.14,.16,"Braided hair","Plaits threaded with ornament are painted strand by strand. Such elaborate, jewel-like detail is a delight of the Mannerist style. A small twist of hair is gathered high at the back of the head."),
sp(.3,.89,.15,"The dagger","Held firmly in her hand, the weapon tells the story without showing blood. The moment is one of resolve rather than violence. Her shoulder and breast are bared as she turns the blade inward."),
sp(.82,.5,.15,"Golden clasp","A carved jewel fastens the drapery at the shoulder. Its warm gleam stands out against the darkness and the pale skin. Folds of golden and white cloth fall away below it in rich shapes.")])

A('Q3842680','en:Madonna of the Rose',"""The Virgin looks down as the naked Christ Child, stretched across her lap, offers her a rose and rests his arm on a globe.
Parmigianino completed this panel by about March 1530 in Bologna. It was first intended for the writer Pietro Aretino, but was instead given to Pope Clement VII, who was in the city for the coronation of the emperor Charles V. The graceful, long-limbed forms and porcelain finish are typical of the artist. It is in Dresden. The result is refined rather than homely.""",[
sp(.47,.22,.15,"Elegant Virgin","A long neck, lowered lids and carefully dressed hair give Mary a courtly beauty. Her expression is composed and inward. Her fingers are long and slender, and her gown falls in fine pleats."),
sp(.53,.34,.09,"The rose","The small flower passes between child and mother. The rose was a sign of the Virgin and, with its thorns, of the Passion. Both of them hold it delicately between their fingertips."),
sp(.82,.8,.15,"Globe","The child's arm rests on a painted sphere of the earth, a sign that he holds the world, especially apt for a gift to a pope."),
sp(.8,.2,.18,"Red curtain","The heavy drapery sweeps back behind the figures, setting off their pale skin and adding a note of ceremony. Its warm colour balances the cool greens and pale golds on the other side.")])

A('Q3937503','en:Portrait of Cecilia Gozzadini',"""A young woman in a pink dress and a large golden turban looks out calmly from a dark background with a green curtain.
The portrait is attributed to Parmigianino and dated to about 1530. The sitter has been identified as Cecilia Gozzadini. Her dress follows the fashion of the day, with slashed sleeves over a modest white guimpe tied at the neck. The round headdress embroidered with gold, called a balzo, was popular among Italian women of the 1530s. The picture is in Vienna. The effect is fresh and direct.""",[
sp(.48,.18,.22,"The balzo","The broad rounded headdress frames the head like a halo. Its net of gold threads is painted with patient, glittering touches. Its warm golden tone picks up the colour of her hair beneath it."),
sp(.45,.4,.16,"Quiet face","Clear eyes and a small mouth are smoothly modelled. The direct but reserved look suits a portrait meant to show modesty. Soft light falls evenly across the cheeks without any harsh shadow."),
sp(.25,.8,.18,"Slashed sleeves","Small cuts in the pink fabric let a lighter layer show through. This fashionable detail becomes a lively pattern of paint. The soft pink silk catches the light in small rounded folds."),
sp(.1,.2,.14,"Green curtain","A fold of drapery at the edge breaks the dark ground and sets a cool colour against the warm pinks and golds. It is drawn aside to show the dark space behind the sitter.")])

A('Q3937655','en:Portrait of Pier Maria Rossi di San Secondo',"""A bearded nobleman in a dark fur-trimmed coat stands before a gold patterned hanging, with a glimpse of sculpture and ruins at one side.
Parmigianino painted the portrait around 1535 to 1539. The sitter was the count of San Secondo, and the work forms a pair with a portrait of his countess and three sons, whose attribution is less certain. It was listed in the royal palace in Madrid in 1686 and is now in the Prado. The costly setting proclaims the rank and wealth of the sitter.""",[
sp(.42,.14,.13,"Sideways glance","The count turns his head and looks away from the viewer. The pose suggests a man of rank who does not need to seek attention."),
sp(.22,.38,.16,"Fur and sleeves","The broad shoulders and banded sleeves swell to fill the space, a fashion that made the wearer look powerful. Deep blue and black cloth absorbs the light and frames the hands."),
sp(.62,.67,.13,"Sword hilt","His hand rests near the weapon at his side, a reminder that he was a soldier as well as a lord. The gold hanging behind throws the dark figure into strong relief."),
sp(.85,.78,.12,"Statue","A small figure and architecture appear beyond the hanging. They point to learning, antiquity or the arts of war, and open the space. It stands on a pedestal within a narrow strip of view beyond the cloth.")])

A('Q15917669','fr:Sainte Marie l\'Égyptienne (Ribera)',"""A gaunt woman with long loose hair stands among rocks with her hands clasped to her chest, a skull and a piece of bread beside her.
Ribera painted the canvas in 1641. According to legend, Mary of Egypt had been a courtesan who was converted and withdrew to the desert beyond the Jordan, taking only three loaves bought with alms, and lived there in penance for many years. The painter shows the marks of hardship without disguise. The picture was left to the Musée Fabre in Montpellier in 1837.""",[
sp(.52,.2,.14,"Upturned eyes","The hollow cheeks and raised gaze express fasting and prayer. Light picks the face out sharply from the dark rock. Long dark hair falls loosely around the shoulders and neck."),
sp(.53,.55,.14,"Clasped hands","The thin fingers meet over the breast in a gesture of repentance. They form the centre of the composition. The bare shoulder and arm are wasted by years of fasting in the desert."),
sp(.8,.9,.13,"Skull and bread","The skull calls death to mind, and the dry bread is all her food. Together they sum up the life of the hermit. They rest on a flat stone at the lower corner of the picture."),
sp(.18,.4,.2,"Rough cloak and rocks","Coarse drapery and stone share the same earthy browns, so that the saint seems almost part of the wilderness. A patch of cloudy sky opens above the rocks to light the figure.")])

A('Q11787907','en:Martyrdom of Saint Andrew (Ribera)',"""The old apostle is being bound to a rough cross by his executioners, his pale body stretched across the lower part of a dark canvas.
Ribera painted the picture in 1628. It shows the death of Saint Andrew, one of the twelve apostles, and reveals how strongly Caravaggio's realism affected him, especially that painter's Crucifixion of Saint Peter. The work belonged to the Admiral of Castile and was later given to a convent in Madrid before being dispersed during the French occupation. It is in Budapest.""",[
sp(.55,.68,.2,"Stretched body","The aged flesh is lit fiercely against the gloom. Every fold and muscle is recorded from a living model. His arms and legs are pulled apart as the cords are fastened to the wood."),
sp(.63,.45,.1,"The saint's face","Andrew lifts his head with open eyes toward heaven, finding strength in the middle of the ordeal. His white hair and beard catch the light as he turns away from his tormentors."),
sp(.6,.24,.16,"Figures above","A man leans over him, apparently urging him to give up his faith. The saint pays him no attention. His dark cloak and hooded head loom out of the background behind the cross."),
sp(.15,.45,.17,"Executioners","At the side, men work at the ropes in the shadows. Their concentration on the task makes the cruelty matter of fact. A soldier with a banner or lance watches from the upper corner.")])

A('Q3710280','en:Disputation on the Trinity',"""Four saints stand debating beneath a vision of the Trinity in the clouds, while Sebastian and Mary Magdalene kneel in front.
Andrea del Sarto painted this around 1517. The standing figures are Augustine with his bishop's staff, Lawrence with the gridiron of his martyrdom, Peter Martyr in the Dominican habit, and Francis. The kneeling Magdalene was modelled on the painter's wife, Lucrezia del Fede. The rich colour and lively exchange of gestures show the artist at his best. It is in the Palazzo Pitti. The design is both orderly and animated.""",[
sp(.5,.08,.15,"The Trinity","God the Father holds up the crucified Son in a break in the clouds. This mystery is the subject of the discussion below. Dark storm clouds and angels surround the apparition on every side."),
sp(.18,.32,.15,"Saint Augustine","Vigorous and bearded, the bishop speaks with force. He wrote a famous work on the Trinity, which explains his leading place. His tall crozier and rich cope make him easy to recognise."),
sp(.8,.72,.15,"Mary Magdalene","Kneeling with her jar of ointment, she looks on quietly. Her features are said to be those of the painter's wife. Her white and rose garments are among the brightest in the painting."),
sp(.18,.75,.16,"Saint Sebastian","Seen from behind with bare shoulders, he kneels and listens. The figure shows the painter's skill in modelling flesh. Blue drapery gathers around his waist as he turns toward the standing saints.")])

A('Q3944647','en:Sacrifice of Isaac (Andrea del Sarto)',"""Abraham raises his knife over his young son on a stone altar, as an angel flies down to stop him.
Andrea del Sarto painted this from about 1527, and three versions exist, in Dresden, Cleveland and Madrid. The large Dresden picture was ordered by Giovanni Battista della Palla as a gift for King Francis I of France, but the agent was imprisoned and the artist died before the work could reach its goal. The subject comes from the Book of Genesis. The painter catches the instant of rescue.""",[
sp(.45,.24,.15,"Abraham","The old father twists his head toward the voice from above, caught between obedience and relief. His red cloak swirls around him. His grey beard and tense arm are drawn with great energy."),
sp(.32,.55,.17,"Isaac","The boy stands bound with one knee on the altar, looking out in fear. His pose recalls ancient sculpture. His discarded clothes lie on the step beneath the altar."),
sp(.66,.09,.14,"Angel","The small winged figure arrives just in time, pointing and reaching. The whole story turns on this interruption. Its pale limbs tumble downward through the sky in a bold foreshortening."),
sp(.82,.5,.17,"Distant land","A landscape with buildings and trees opens behind. It gives the drama space to breathe. Warm evening colours fill the sky behind the hills and rocks.")])

A('Q3889243','fr:Pala di Gambassi',"""The Virgin and Child appear on clouds in a golden glow above a half circle of saints who look up or out in devotion.
Andrea del Sarto painted this altarpiece around 1528 for the monastery of Saints Lawrence and Onuphrius at Gambassi. It is divided into a heavenly and an earthly part, yet reads like a gathering of saints in one space. Grand Duke Ferdinand acquired it in 1818, and it has since hung in the Palatine Gallery of the Palazzo Pitti. Soft light and shade unite the whole group.""",[
sp(.52,.3,.17,"Vision of the Virgin","Seated in light with the Child standing on her knee, Mary wears red and blue. Soft shading makes the figures seem to float. Golden light spreads around her head like a great halo behind."),
sp(.18,.55,.16,"Young Baptist","A lean youth with reed cross gazes toward us and points the viewer's attention upward, as John the Baptist customarily does. His animal skin and tousled hair recall his life in the desert."),
sp(.3,.8,.16,"Kneeling hermit","The bare back and grizzled head of an old saint make a strong shape in the foreground, turned toward the vision. His hands are joined as he raises his eyes to the figures above."),
sp(.68,.82,.16,"Kneeling woman","In green and gold, a female saint lifts her face. Her gesture completes the ring of figures around the lower part. Her smooth profile is painted with the soft shading typical of the artist.")])

A('Q3842430','en:Salting Madonna',"""The Virgin, with lowered eyes, holds a small, doll-like Child, while two angels suspend a jewelled crown over her head.
This panel is attributed to Antonello da Messina on grounds of style and belongs to his early work, around 1460. It mixes influences that have led scholars to place it variously, Flemish precision meeting southern Italian taste. The collector George Salting, whose name it carries, left it to the National Gallery in London in 1910. The dark ground makes the colours of the robes and the crown glow.""",[
sp(.5,.14,.16,"The crown","Pearls and precious stones are painted one by one. Held aloft by the angels, it proclaims Mary as queen of heaven. The angels' wings and robes spread out to either side at the top."),
sp(.5,.35,.15,"Smooth face","The oval head with closed or lowered lids has a sculptural calm, almost like carved ivory, against the dark. Her hair is smoothed back beneath a thin band and the veil."),
sp(.22,.65,.13,"The Child","Small and upright in richly coloured clothes, he reaches toward his mother with a solemn, grown expression. His bright clothes stand out clearly against her darker mantle."),
sp(.72,.7,.18,"Veil and brocade","A transparent veil falls over a patterned gown. Rendering such fine stuffs was a Netherlandish skill that the painter mastered. Gold thread and jewels on the bodice echo the richness of the crown.")])

A('Q3937393','fr:Portrait d\'un marin inconnu',"""A man in a white cap and dark jacket turns three quarters toward us and smiles slyly against a black ground.
Antonello da Messina painted this small portrait between about 1465 and 1476. It is one of the earliest known portraits of a smiling sitter. Nothing is known about who ordered it; by tradition it was given to the Baron of Mandralisca on the island of Lipari, where it is said to have served as a cupboard door in a pharmacy. It is in Cefalù.""",[
sp(.48,.55,.11,"The smile","The lips curl with an air of irony or private amusement. It is this expression that has made the unknown man famous. The dimpled mouth is modelled with very delicate shading."),
sp(.45,.42,.17,"Knowing eyes","The sideways glance meets the viewer directly and seems to share the joke. Lines around the eyes make it convincing. Their lively glint is one of the triumphs of early oil painting in Italy."),
sp(.45,.18,.22,"White cap","The plain cap follows the shape of the head. Its soft light tone frames the ruddy face against the darkness. Under it the brows and weathered skin are sharply described by the light."),
sp(.4,.85,.18,"Collar and jacket","Crisp white edges and dark cloth are kept very simple. The title of sailor is only a later guess from such dress. The shapes are almost geometric beside the lifelike modelling of the face.")])

A('Q12133475','nl:Neptunus en Amfitrite',"""Neptune, holding his trident, and his wife Amphitrite stand nude and close together in a richly ornamented classical shrine.
Jan Gossaert signed and dated this panel in 1516. It is regarded as the first monumental classical nude in Netherlandish painting. The painter had seen ancient art in Italy and also used engravings, such as those of Dürer, to build the figures. The Berlin museums bought the picture in 1821 with the collection of the English merchant Edward Solly. The smooth painting gives the bodies the look of carved stone.""",[
sp(.3,.4,.18,"Neptune","The god of the sea stands with his trident and a wreath in his hair. His muscular body is modelled like a marble statue."),
sp(.67,.45,.18,"Amphitrite","His consort leans toward him with bent head. Her pale figure and his darker one form a pair that echoes Adam and Eve. Her hair is braided and dressed with care, and her hand touches his."),
sp(.5,.1,.2,"Temple frieze","Carved ornament and columns are drawn in exact perspective, showing the painter's enthusiasm for ancient architecture. Coloured marble and gilded details glow above the heads of the two gods."),
sp(.3,.85,.14,"Trident and base","The long shaft runs down to the plinth, where the figures stand like sculptures placed on display in a niche. A small inscription below gives the painter's name and the date of the work.")])

A('Q2248691','fr:Le Jugement dernier (Lucas van Leyden)',"""Christ sits in judgement in the sky above a wide plain where the dead rise, with paradise on one wing and the mouth of hell on the other.
Lucas van Leyden painted this triptych in 1526 to 1527. It was ordered by a family of Leiden to honour their dead father and hung in a church of the city. When closed it shows Saints Peter and Paul. The bright, airy colour and freely posed nudes show his knowledge of Italian art. It is in the Lakenhal museum.""",[
sp(.5,.4,.11,"Christ the judge","Seated on a rainbow among apostles and saints, he raises his hand. The dove and God the Father above complete the Trinity. Golden light surrounds him and separates heaven from the earth below."),
sp(.5,.75,.18,"Rising dead","Men and women climb from the earth across the level plain. The deep, empty space between them is a striking invention. Their varied poses, seen from front and back, show a study of the body."),
sp(.11,.7,.12,"The blessed","On one wing the saved are welcomed and lifted by angels toward the light of paradise. Soft blue sky and pale clouds give this side an air of calm."),
sp(.89,.55,.13,"Mouth of hell","On the other wing the damned are driven into fire, pictured as the gaping jaws of a monstrous fish. Flames and dark smoke fill the upper part with red and brown.")])

A('Q3983802','it:Tentazioni di sant\'Antonio (Grünewald)',"""The aged Saint Anthony lies on the ground while a swarm of monstrous creatures beats, bites and drags at him among ruined timbers.
Grünewald painted this panel between about 1512 and 1516 as part of the Isenheim Altarpiece, made for a house of monks who cared for the sick. The story comes from the life of the saint written by Athanasius, who tells how demons seemed to break through the walls of his shelter. It is in the Unterlinden museum in Colmar. The clamour contrasts with the calm scenes elsewhere on the altar.""",[
sp(.3,.78,.15,"Saint Anthony","Flat on his back in blue, with flowing white beard, the old man is pulled by the hair yet keeps hold of his faith."),
sp(.65,.6,.2,"Demons","Beaked, horned and scaled beasts raise clubs and open jaws. The painter combines parts of many animals into nightmares. Their bright and sickly colours add to the sense of uproar."),
sp(.45,.2,.14,"Figure in glory","High in the sky a radiant figure appears, the sign that help has not abandoned the saint. Small combatants with wings seem to battle the devils among the clouds."),
sp(.18,.9,.12,"Diseased creature","A bloated, sore-covered being lies at the corner. It may allude to the illnesses treated by the monks who saw this image. A scrap of paper with words of complaint lies near the other corner.")])

A('Q3985203','en:Testament and Death of Moses',"""Moses, seated on a mound, reads the law to a crowd, while further episodes of his last days unfold on the hills behind.
This fresco in the Sistine Chapel, painted around 1482, is attributed to Luca Signorelli and Bartolomeo della Gatta. It belongs to the cycle for which Pope Sixtus IV called Florentine painters to Rome as part of a reconciliation with Lorenzo de' Medici. The scenes pair the life of Moses with that of Christ on the opposite wall. Many figures crowd the foreground in rich colours.""",[
sp(.77,.45,.11,"Moses reading","The old leader sits raised above the people with the book of the law, rays of light on his head. Listeners turn their faces up to him from every side of the mound."),
sp(.39,.68,.13,"Seated youth","A nude young man in the centre of the crowd is often read as a stranger, showing that the law and its care extend to him."),
sp(.62,.66,.15,"Women and children","Mothers with infants stand in the throng, their graceful poses adding variety to the solemn gathering. Their bright garments and flowing hair recall the manner of Florentine painting."),
sp(.55,.2,.2,"Later episodes","On the slopes, small figures show Moses viewing the Promised Land and coming down, before his death is mourned in the distance. Trees and great rocks divide one moment of the story from the next.")])

A('Q18573349','en:The Sandvik Fiord',"""Silver light breaks through heavy clouds onto a broad fjord with wooded islets and anchored ships, seen from a high bank with pines.
Hans Gude, a leading Norwegian painter of the Romantic generation, completed this view in 1879. He had painted the Christiania Fjord repeatedly from 1870, and worked from studies made at Snarøen in 1873. He drew ships with great care, and his brother even supplied him with models of them. The painting is in the National Museum in Stockholm. The wide view rewards slow looking.""",[
sp(.7,.45,.2,"Gleaming water","A sheet of light lies across the fjord where the clouds part. Gude studied such reflections on water for many years. The bright patch is the focus of a picture built mostly from greys and browns."),
sp(.53,.5,.1,"Ships","Masts of small vessels stand dark against the bright surface. They are drawn accurately, from sketches and models. A jetty and boats near the shore show that the fjord was a busy waterway."),
sp(.25,.55,.2,"Low islands","Flat tongues of land divide the water into bays, leading the eye step by step toward the far hills. Scattered firs and pines in front give a dark frame to the shining distance."),
sp(.5,.14,.3,"Cloudy sky","Heavy grey masses fill the upper part and control the mood, promising change in the weather. Beneath them a long blue ridge of hills closes the horizon.")])

A('Q18686145','',"""Tall, straight pines rise in a dense stand above a shallow stream and sandy bank, their upper trunks glowing reddish in the sun.
Ivan Shishkin painted this large canvas in 1898, the year of his death. The title refers to timber fit for ships' masts, the finest and straightest pines. Shishkin spent his life studying the Russian forest, and here he sums up that knowledge with a calm and monumental design. The painting belongs to the Russian Museum in Saint Petersburg. No figure disturbs the quiet of the wood.""",[
sp(.32,.3,.18,"Mast pines","The bare trunks climb like columns beyond the top of the picture, which makes them seem even taller. Their red-gold bark is caught by the low light and glows against the dark crowns."),
sp(.45,.88,.2,"Stream","Clear brown water runs over stones and reflects the bank. Its level line balances the many verticals. Pebbles, roots and grasses along its edge are painted with a naturalist's care."),
sp(.86,.6,.14,"Young pine","A smaller tree stands in the open light beside the older ones, a sign of the forest renewing itself. Its fresher green stands out clearly against the sombre wall of the older wood."),
sp(.15,.55,.2,"Deep shade","Between the trunks the wood recedes into darkness, giving a sense of its great extent and silence. Rough ground and fallen wood lie at the foot of the trees.")])

A('Q20072542','ru:Автопортрет (Розальба Каррьера)',"""A grey-haired woman with a wreath of laurel in her hair looks out gravely from a dark ground.
Rosalba Carriera, a Venetian famous throughout Europe for her portraits in pastel, made this self-portrait around 1746, a few years before cataracts took away her sight. She shows herself without flattery, older and serious. The laurel is an emblem traditionally given to poets and artists, and here it has been linked with the figure of Tragedy. It is in the Accademia in Venice. It is a sober and searching image.""",[
sp(.48,.45,.17,"Unsparing gaze","The eyes look slightly past the viewer with a heavy, thoughtful expression, very unlike the charm of her commissioned portraits. The mood has often been read as one of melancholy."),
sp(.25,.25,.16,"Laurel leaves","The wreath woven into the hair is a mark of honour and fame, handled in soft touches of green. A few pale touches suggest the leaves catching the light above her brow."),
sp(.52,.6,.13,"Frank features","The full nose, firm mouth and creases are recorded honestly. Soft pastel gives the skin its velvet surface. Nothing is done to smooth away the signs of her seventy years."),
sp(.3,.85,.2,"Fur and drapery","Loosely stroked fur and cloth frame the shoulders, showing the speed and lightness of her technique. A bare neck rises from the loose garment and catches the warm light.")])

A('Q62066112','ru:Зимний обоз в пути',"""A line of horse-drawn sledges moves across a snowfield under a hazy, golden winter sky, past a frosted tree, a cottage and a well sweep.
Ivan Aivazovsky, best known for seascapes, painted this in 1857 for an exhibition in Paris. It belonged to a series on the riches of Russia, for which the painter was made a knight of the Legion of Honour. The alternative title, a caravan of gold, refers to the goods carried. It is in the gallery at Smolensk. The mood is hushed and spacious.""",[
sp(.33,.83,.15,"Sledge train","Horses under their high wooden arches draw the loaded sledges in file. Their dark forms stand out sharply on the pale snow. A lone walker goes ahead of them through the snow toward the viewer."),
sp(.7,.55,.17,"Frosted tree","Every branch is coated with rime and catches the warm light. It rises as the one tall accent in a level land. Its fine twigs make a delicate lacework against the pale air around it."),
sp(.82,.75,.13,"Well and cottage","The long pole of the well and the snowbound roof mark a homestead by the road, a place of shelter. A bucket hangs from the pole above the trampled snow beside the house."),
sp(.45,.25,.3,"Winter haze","Sky and snow melt into one glowing veil, painted with the same mastery of light that the artist gave to water. The horizon almost disappears, so that the land seems to have no end.")])

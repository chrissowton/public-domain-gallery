import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q7448284','en:Self-Portrait (Kramskoi)',"""Within an oval frame, a young man with dark hair and a reddish beard looks out sternly, his head turned slightly and his dress formal.
Ivan Kramskoi painted this self-portrait in 1867, when he was thirty. It reads as an assessment of himself and of his stance towards the world, and the Tretyakov Gallery, which owns it, has described the look as severe and demanding. Ilya Repin wrote admiringly of the small, deep-set grey eyes and the serious face, from which, he felt, there was no hiding.""",[
sp(.52,.35,.13,"The eyes","Small and deeply set, they fix the viewer with a searching stare. This look was what struck Repin most, and it gives the portrait much of its force."),
sp(.45,.2,.2,"Dark hair","Thick waves of hair frame the high forehead and merge with the muted ground. Against this darkness the lit side of the face stands out with great clarity."),
sp(.45,.68,.15,"Bow tie and collar","The neat white collar and dark tie present a serious professional man. The painter was a leader among artists who wished to be taken seriously as thinkers."),
sp(.75,.55,.2,"Olive ground","A plain, softly brushed background in green-grey surrounds the figure. Nothing in it competes with the head, which carries the whole meaning of the picture.")])

A('Q56810945','en:View of Pillnitz Castle',"""Through an open casement in a dark green wall, the eye meets a sunlit valley with a river, fields and the roofs of Pillnitz Castle.
Johan Christian Dahl painted this in 1823, after he had settled in Dresden, where he worked in a Romantic manner close to that of his friend Caspar David Friedrich. The view is presented as if from the artist's studio, although the baroque castle on the Elbe lies several miles upriver. The fine detail called for a miniaturist's touch. It is in the Museum Folkwang in Essen.""",[
sp(.5,.62,.17,"The distant view","Within the lower half of the window a whole landscape unfolds in tiny detail, with trees, meadows and buildings bathed in warm evening light."),
sp(.85,.57,.12,"Open casement","One wing of the window swings into the room and catches the glow. It invites the viewer to step forward and look out beside the painter."),
sp(.5,.22,.18,"Upper panes","The closed lights above show only pale, clear sky. Their simple grid gives the composition a calm order that contrasts with the busy land below."),
sp(.5,.85,.2,"Green wall","The deep, shadowed wall beneath the sill fills much of the panel. Its darkness makes the sunlit world outside seem all the more bright and distant.")])

A('Q3944485','en:Holy Family with the Infant Saint John the Baptist (Parmigianino)',"""The Virgin sits beneath a tree and reaches gently towards two small children, the Christ Child and the young John, with a wide landscape behind.
Parmigianino painted the panel around 1528, though its date is debated, while its attribution is almost undisputed. It was in the Farnese palace in Rome until 1662 and then moved to Parma, where an account of 1725 called it one of the finest works on show. With the rest of the Farnese collection it later went to Naples and now hangs at Capodimonte.""",[
sp(.53,.33,.13,"The Virgin","Her head inclines with a graceful, thoughtful expression. The long neck and refined features show the elegant ideal of beauty that the painter developed."),
sp(.14,.78,.14,"The children","The two infants meet in the lower corner, one leaning towards the other. Their soft, pale bodies are the brightest forms against the earth tones."),
sp(.62,.75,.18,"Blue drapery","A broad blue mantle spreads across the lap and down to the ground. It anchors the group and gives weight to the delicate figures."),
sp(.3,.2,.2,"Landscape and tree","Foliage, water and distant hills open behind. The loose, airy painting of the scenery sets off the smoother finish of the figures. The blue distance deepens the sense of calm around them.")])

A('Q1595032','en:Saint Barbara (Parmigianino)',"""A young woman seen in strict profile, her hair braided around her head, holds her hands before her against a deep dark ground.
Parmigianino painted this small panel around 1523. It is probably the Saint Barbara bought in 1624 for Cardinal Alessandro d'Este, and was later praised in a Verona collection as one of the artist's most beautiful works. It reached the royal collection in Spain by 1686 and is now in the Prado. Early copies exist in several collections, a sign of its popularity.""",[
sp(.38,.32,.18,"Pure profile","The clear outline of brow, nose and chin recalls ancient coins and cameos. Soft modelling keeps the face alive inside its crisp contour. The pale skin seems to glow from within."),
sp(.55,.14,.18,"Braided hair","Plaits are wound about the head and painted with fine, glossy strokes. Such care over hair is one of the pleasures of this artist's work."),
sp(.55,.63,.2,"Rose-coloured dress","The pink drapery and white linen gather in small folds. Their gentle colour glows warmly against the darkness behind the figure. The sleeves fall in soft bunches near the elbow."),
sp(.15,.82,.15,"The hands","Held low and close, the hands are busy with an object at the edge of the panel, likely linked with the tower that identifies the saint.")])

A('Q3851962','en:Mystic Marriage of Saint Catherine (Parmigianino, London)',"""Catherine, resting against her spiked wheel, receives a ring from the infant Christ on his mother's lap, while an old man looks in from the lower corner.
Parmigianino painted the panel around 1529. It may be the Madonna seen from the side that Vasari says the artist made for a saddler friend in Bologna, though some date it earlier, to his years in Rome. It was in the Borghese collection by 1693, passed to the English collector Ottley in 1800, and was bought by the National Gallery in London in 1974.""",[
sp(.53,.47,.11,"The ring","At the centre the child's hand meets the saint's. This small action signifies Catherine's spiritual marriage to Christ, the subject of the whole picture. Every gaze and gesture leads towards it."),
sp(.75,.82,.18,"The wheel","The great wooden wheel fills the lower corner. It is Catherine's emblem, recalling the instrument of torture that broke before it could harm her. Its curved rim echoes the rounded shapes of the group."),
sp(.12,.82,.15,"Bearded onlooker","Only the head and shoulders of an old man appear, cut off by the edge. Such a daring placing draws the viewer into the space."),
sp(.78,.18,.18,"Green curtain","A heavy drapery sweeps down on one side, while a doorway opens behind. Together they give unusual depth to a small panel. Its cool green sets off the warm skin of the figures.")])

A('Q3851963','en:Mystic Marriage of Saint Catherine (Parmigianino, Louvre)',"""The Virgin holds the Christ Child, who reaches towards Saint Catherine, while a bearded man watches from the side; much of the surface is only sketched.
Parmigianino left this small panel unfinished around 1529, in his Bologna years or slightly earlier in Rome. It belonged to the Spanish ambassador in Rome in the seventeenth century and later to French collectors. The Society of Friends of the Louvre gave it to the museum in 1992. Its open state lets us see how the painter built up a composition.""",[
sp(.55,.22,.14,"Madonna's face","The oval head is the most complete part of the panel. Its downcast eyes and smooth finish show the standard the rest was meant to reach."),
sp(.43,.55,.15,"The Child","Sketched in pale tones, the infant leans across towards the saint. Quick strokes catch the movement before any detail has been added. The wriggling pose already feels entirely alive."),
sp(.82,.35,.15,"Profile of a man","At one side a head is indicated with only a few lights and shadows, a presence that has not yet taken on full substance. The calm profile balances the figure of the saint opposite."),
sp(.18,.3,.2,"Sketched landscape","Trees and sky are brushed in broadly over the ground. These free marks reveal the speed and confidence of the artist's hand. Much of the bare preparation still shows through.")])

A('Q3889239','en:Bardi Altarpiece',"""Saints gather round the Virgin and Child above a stone pedestal under a domed apse, with a broken wheel lying on the step below.
Parmigianino painted this around 1521, when he was about seventeen. War had driven his family to send him to Viadana, where, according to Vasari, he made pictures including a Marriage of Saint Catherine. The wheel and the raised group reflect that theme. The panel hangs in the church of Santa Maria at Bardi, in the hills of the province of Parma.""",[
sp(.53,.28,.13,"Virgin and Child","Mary sits high in the middle, holding the lively infant. Her red and blue dress and gentle tilt of the head form the focus of the company."),
sp(.82,.6,.17,"John the Baptist","A powerful figure in green with a slender cross stands at one side. His strong limbs show an ambition to rival older masters in anatomy."),
sp(.48,.72,.14,"Stone pedestal","A plain cylinder of stone, like a fragment of a column, rises in front. It raises the holy group and gives the space a firm centre."),
sp(.37,.9,.18,"Broken wheel","The spiked wheel rests on the floor, painted in strict perspective. It is the sign of Saint Catherine of Alexandria and her martyrdom. Its broken rim recalls that the instrument failed to kill her.")])

A('Q3937480','en:Portrait of Camilla Gonzaga and Her Three Sons',"""A noblewoman in a richly worked dress stands holding a small object, while three boys press close around her against a dark ground.
The painting is attributed to Parmigianino and his workshop and dated around 1539 to 1540. It shows Camilla Gonzaga, wife of the imperial general Pier Maria de' Rossi, and forms a pair with his portrait, also in the Prado, which is unanimously given to the artist. Both were recorded in 1686 in the royal palace in Madrid. The sumptuous dress declares the family's standing.""",[
sp(.48,.2,.13,"The countess","Her head turns to one side with a composed, distant expression. Jewels in the hair and a fine chemise announce her rank. She does not look towards her children or us."),
sp(.6,.5,.2,"Embroidered gown","The dark dress with its pale slashes and gold bodice is painted in careful detail. It was as much a part of the portrait as the face."),
sp(.85,.65,.12,"Eldest boy","Dressed like a young man, he looks out with a serious air. His upright pose suggests the future heir learning his role. He holds himself apart with quiet self-possession."),
sp(.1,.78,.17,"Younger sons","Two smaller children crowd at the other side, one reaching towards his mother's hand. Their movement softens the formality of the portrait. Their faces are lively and clearly individual.")])

A('Q3937763','en:Portrait of a Collector',"""A man in a black cap and fur-lined coat sits at a table with coins or small antiquities, a green landscape and a carved relief behind him.
Parmigianino painted this around 1524. Early Farnese inventories call it the portrait of a priest, and it was later sold in London as a self-portrait, but the objects around the sitter point to a lover of antiquities whose name is not known. After passing through English collections it was acquired by the National Gallery in the 1970s. It is a portrait of a man and his interests.""",[
sp(.5,.35,.14,"Piercing look","The man stares out from under his cap with a shrewd, slightly frowning expression, as if interrupted while examining his treasures. The strong light makes his features stand out sharply."),
sp(.45,.9,.2,"Coins on the table","Small metal pieces lie scattered on the green cloth. Collecting ancient coins and medals was a mark of learning in Renaissance Italy. A few seem to have been set out for study."),
sp(.15,.3,.17,"Ancient relief","A pale carving of figures rises behind his shoulder. It underlines the sitter's interest in the art of the classical past. Its pale stone contrasts with the living face."),
sp(.82,.7,.12,"Object in hand","He holds a little case or book richly bound, turning it towards himself. The gesture shows a connoisseur's care for fine things. His rings and fur collar suggest comfortable means.")])

A('Q4006164','en:Man Holding a Book (Parmigianino)',"""A young man in black with a thick beard leans his elbow on a table, a finger to his temple, and pauses over an open book.
Parmigianino painted this around 1529. The brushwork is unusually quick, leaving strokes visible on the forehead, the doublet and the pages instead of blending them. The pose gives the impression of a reader who has just stopped to think over what he has read. The sitter is unknown. The panel belongs to the Kunsthistorisches Museum in Vienna. The quiet mood is unusual and very direct.""",[
sp(.4,.38,.12,"Finger to temple","This simple gesture is the key to the portrait. It stands for thought and memory, and gives the young man an inward, absorbed air."),
sp(.57,.32,.14,"Thoughtful face","The eyes are lowered and unfocused, as of someone following an idea. The beard is painted in soft, warm strokes. The mouth is closed and the whole figure still."),
sp(.25,.88,.17,"Open book","The pages catch the light at the lower edge. They are suggested rapidly, with no readable text, yet convincingly solid. One hand keeps the place while the mind wanders."),
sp(.55,.14,.18,"Flat black cap","The broad cap and dark clothes form large, simple shapes against the brown ground, so that face and hands stand out. The soft hat casts a gentle shadow over the brow.")])

A('Q3636746','en:Baptism of Christ (Parmigianino)',"""John bends forward to pour water over Christ, who stands with folded arms, while angels and a dove appear in a glow of light above.
Parmigianino painted this around 1519, when he was only sixteen, and it is the earliest of his works that survives. It is usually identified with the panel that Vasari says astonished all who saw that a mere boy had made it, placed in a church of the Annunziata in Parma. It now belongs to the Gemäldegalerie in Berlin. The elongated grace of his later work is already hinted at.""",[
sp(.28,.45,.15,"Christ","Calm and pale, he crosses his arms on his chest and lowers his head. The smooth body contrasts with the rugged figure beside him."),
sp(.68,.55,.2,"The Baptist","Wrapped in red, John leans in with a long reed cross and reaches over. His sharp diagonal pose supplies the energy of the scene."),
sp(.67,.15,.17,"Dove and angels","A burst of light holds the dove of the Holy Spirit and a crowd of small heads, showing heaven's approval of the act. The pale bird hovers directly above Christ's head."),
sp(.45,.2,.2,"Dark woodland","Dense foliage and a glimpse of town stretch behind. Even so early, the young painter gives care to atmosphere and depth. The warm evening colours of the sky deepen the mood.")])

A('Q3889233','en:Casalmaggiore Altarpiece',"""The Virgin appears in a golden blaze of light above Saint Stephen and John the Baptist, who sit in shadow below.
Parmigianino painted this altarpiece in 1540 for a church at Casalmaggiore, the town where he had taken refuge after being imprisoned in Parma over the unfinished work at the Steccata. He died there of a fever after a few months. By tradition the man who ordered it appears at the lower edge. The panel reached Dresden from the Este collection in 1746. It is among the last works of his short life.""",[
sp(.5,.15,.2,"Radiant Virgin","The elongated figure stands against a burst of yellow light, seeming to rise out of the picture. She is remote from the earth below."),
sp(.22,.55,.18,"Saint Stephen","Seated in rich vestments, the young deacon gazes out towards us, serving as a link between the worshipper and the vision. His calm glance contrasts with the movement of the other saint."),
sp(.75,.55,.18,"John the Baptist","Draped in green, he turns upward and away, leading our eyes to the apparition that has captured him. The twisting body is typical of the Mannerist manner."),
sp(.18,.88,.14,"Donor's head","Low in the corner a face peers out, traditionally said to be the patron, placed humbly at the feet of his saint. The face is small and easy to miss in the shadow.")])

A('Q3605537','en:Adoration of the Magi (Parmigianino)',"""The kings crowd around the Virgin and the lively infant, offering a tall vessel, with ruins and a distant procession behind.
Parmigianino painted this panel around 1529. By 1622 it was in the church of San Domenico at Taggia in Liguria, perhaps a gift to one of the brothers who ran the Inquisition there. It was long given to other painters, until the scholar Roberto Longhi restored the attribution by comparing it with the artist's Madonnas of the same years. The warm reds give the scene its glow.""",[
sp(.45,.5,.14,"The Madonna","In a warm red dress she looks aside while supporting her son. Her refined oval face is the calm point among the bearded visitors."),
sp(.45,.77,.14,"The infant","The child leans forward to touch the gift, his rounded body painted in soft light. His curiosity brings the solemn moment to life. He is the true focus."),
sp(.78,.73,.17,"Kneeling king","The old man with a long white beard bends low and holds up his offering, the model of humble worship. The vessel glints as he raises it towards the child."),
sp(.68,.3,.17,"Distant figures","Beyond the columns small riders and attendants appear, suggesting the long train that followed the wise men to Bethlehem. Their tiny forms give a strong sense of depth.")])

A('Q3842425','en:Virgin and Child (Parmigianino, Courtauld)',"""The Virgin, seated in profile, reaches towards the Christ Child, before a classical building and a deep blue landscape.
Parmigianino left this panel unfinished around 1527 to 1528. It is often called the Vasari Madonna, as it is usually identified with a work that Vasari saw in Bologna and later bought for himself. A preparatory drawing in Vienna includes an angel that was dropped. Traces of underdrawing still show in places, while the architecture is complete. It is in the Courtauld Gallery. The figures already have his typical long grace.""",[
sp(.67,.3,.14,"Profile of the Virgin","Her bowed head and braided hair are drawn with an elegant, continuous line. The pose gives the figure a sculpted grace. Her eyes are turned down towards the child at her knee."),
sp(.2,.72,.17,"The infant","Still pale and lightly worked, the child turns towards his mother. The unfinished state shows the ground and first strokes. His outstretched hand meets hers in a gentle gesture."),
sp(.18,.25,.2,"Classical building","A small structure with columns stands behind, fully painted and lit from one side, a solid foil to the flowing figures. The sharp edges and shadows contrast with the soft figures."),
sp(.62,.68,.18,"Warm drapery","The golden and red garment is laid in with free, broken touches that catch the light across the knees. The paint seems to move with the folds of the cloth.")])

A('Q3842737','en:Santa Margherita Madonna',"""The Virgin and Child are surrounded by saints in a shady grove, as a young woman in gold leans up to meet the infant's gaze.
Parmigianino painted this in 1529 to 1530 for the nuns of Santa Margherita in Bologna. Vasari names the saints as Margaret, Petronius, Jerome and Michael. It was one of the main works of the painter's years in that city. In 1530 the nuns gave the picture and a large sum for a neighbouring house. It is now in the Pinacoteca of Bologna.""",[
sp(.62,.55,.13,"Saint Margaret","Seen in profile in golden yellow, she rises towards the child. Their intimate exchange is the heart of the composition. Her elaborate hair and flowing robe add to her grace."),
sp(.48,.45,.12,"Mother and Child","Mary supports the infant, who reaches out to the saint. The soft, interlocking forms give the group a flowing unity. Their faces are lit softly against the dark foliage."),
sp(.12,.25,.17,"Saint Petronius","The bishop with his tall white mitre stands for Bologna, whose patron he is. He frames one side of the gathering. His calm presence balances the lively figures around him."),
sp(.82,.4,.14,"Saint Jerome","The aged scholar with a long beard appears in red at the other side, adding weight and gravity to the youthful company. His bent head is turned towards the group beside him.")])

A('Q3873235','en:Nativity (Parmigianino)',"""In a ruined building hung with ivy, the Virgin reclines on a stone ledge with the newborn and a small angel, while old Joseph sits facing them.
The small panel is usually dated around 1521 to 1522 and is read either as a Nativity or as a rest on the flight into Egypt. Its attribution to the young Parmigianino was long disputed, but recent scholarship tends to accept it by comparison with other early works. It passed through several noted collections and is now in the Courtauld Gallery.""",[
sp(.73,.45,.14,"The Virgin","Leaning back in rose and grey-blue, Mary watches her child with calm affection. Her relaxed pose makes the sacred scene informal. A blue mantle spreads softly across the stone beside her."),
sp(.48,.68,.14,"Child and angel","The tiny bodies tumble together on white cloth, painted with light, quick touches that give them a lively air. The angel seems to play gently with the newborn."),
sp(.22,.5,.18,"Joseph","The old man in yellow sits with his staff, turned towards mother and child. He mirrors the Virgin and balances the design. He leans forward."),
sp(.62,.15,.2,"Ivy and columns","Trailing green and broken architecture fill the upper part, a sign of the old world giving way to the new. A glimpse of the ox and ass appears behind them.")])

A('Q3937792','en:Portrait of a Young Man (Parmigianino, Uffizi)',"""A bearded young man in a black cap and black coat looks directly out, one long hand laid against his chest.
Parmigianino painted this around 1530. An inscription on the back led to its long being taken for a self-portrait, a view still current in the eighteenth century but no longer generally held. It was in Florence at least by the time of Grand Duke Cosimo the Third and entered the Uffizi in 1682. Several early copies of it survive. The refined handling is typical of his mature work.""",[
sp(.48,.28,.14,"Direct gaze","The steady dark eyes meet the viewer with quiet intensity. Light falls on one side of the face and leaves the other in shadow."),
sp(.45,.78,.14,"Elongated hand","The slender fingers spread across the dark cloth. Their graceful length is typical of the artist's refined manner. The pale skin stands out vividly against the coat."),
sp(.52,.52,.13,"White ties","Thin cords and a strip of linen fall from the collar, a small bright accent in the broad mass of black. They catch the eye between the face and the hand."),
sp(.85,.3,.16,"Carved frame","At the edge an ornamented shape catches a warm light, suggesting a chair, niche or work of art beside the sitter. The warm brown ground around it gives depth to the space.")])

A('Q3944466','en:Holy Family with Angels (Parmigianino)',"""The Virgin holds the standing Christ Child, who receives fruit from an angel, as an aged Joseph looks over her shoulder.
Parmigianino painted this around 1524. It is usually identified with a large painting that Vasari says he made with skill and judgement just before leaving for Rome. It was given to Pope Clement VII, who passed it to Ippolito de' Medici, and by the early seventeenth century it was in Madrid. It hangs today in the Prado. The figures are pressed close together in an intimate group.""",[
sp(.3,.4,.13,"The Virgin","With lowered eyes and elaborately dressed hair, she inclines gently towards the child. Her beauty is refined and self-contained. Her calm profile is one of the most finished passages."),
sp(.5,.45,.15,"The Child","Upright and solid on her lap, he looks out towards us while his hand reaches for the offering. His curly hair and round limbs are painted with great softness."),
sp(.77,.57,.15,"Angel with fruit","A young angel holds out the gift. Fruit in such scenes often recalls the fall of Adam, which Christ came to redeem. He leans in gracefully from the side."),
sp(.12,.2,.16,"Old Joseph","His long white beard and rough features contrast with the smooth young faces, and Vasari remarked on his hairy arms. He watches the exchange from the shadows behind.")])

A('Q3949270','en:Female Martyr with Two Angels',"""A young saint with golden hair reclines in a rich dress, while two small angels climb and reach among palm fronds beside her.
Parmigianino painted this little panel around 1523 to 1524. It was long thought a copy of a version in Vienna, which adds the wheel of Saint Catherine, but in 1932, after an X-ray showed fine underdrawing beneath later repainting, scholars reversed that view. A baroness from a family of bankers gave it to the Städel Museum in Frankfurt in 1913. The small scale suits private devotion.""",[
sp(.3,.35,.15,"The saint","Her tilted head and bright curls are painted with delicate grace. She looks out sweetly, showing no sign of suffering. Her pale skin and loose sleeves catch the light."),
sp(.62,.12,.18,"Palm fronds","The long green leaves are the traditional emblem of martyrdom, standing for victory over death. Their pointed shapes make a lively pattern against the dark background."),
sp(.78,.45,.18,"Two angels","The plump little figures twist and stretch in playful poses, filling the side of the panel with movement. One reaches up to the branches above the saint's head."),
sp(.35,.78,.22,"Flowing drapery","Loose folds in warm and pale colours sweep diagonally across the lower half, painted with a free and shimmering touch. The fabric seems to flow and ripple around her body.")])

A('Q19966608','en:Mystic Marriage of Saint Catherine (Parmigianino, Parma)',"""A crowd of saints and small angels presses round Saint Catherine on a bank of clouds, under a warm golden sky.
Parmigianino painted this around 1524, at about the time of his first work in the church of San Giovanni Evangelista in Parma. A recent restoration showed that it was made very quickly, without underdrawing, with the painter even using his fingers and the end of the brush. It was left to that church late in the sixteenth century and is now in Parma's National Gallery.""",[
sp(.4,.45,.16,"Saint Catherine","Reclining in soft pink and blue, she turns her profile with downcast eyes. Her flowing pose leads across the whole canvas. Her gentle face is turned towards the child."),
sp(.22,.18,.16,"Two old saints","Grey-bearded heads bend together in close talk, painted with vigorous strokes against the glowing ground. Their rough features contrast with the smooth faces around them."),
sp(.68,.3,.18,"Child angels","A cluster of young faces peers in from all sides, each turned a little differently, giving the picture its bustle. Their curls and rosy cheeks are suggested very quickly."),
sp(.42,.88,.18,"Heads in the clouds","Small figures look up from the lower edge, as if the company floats just above our own level. Soft white clouds support the whole group from below.")])

A('Q16070027','en:Ixion (Ribera)',"""A powerful nude man is bound head downward to a wheel in deep darkness, while a satyr-like tormentor works below him.
Ribera signed and dated this canvas in 1632. In Greek myth, Ixion abused the hospitality of Zeus by trying to seduce Hera and was tied for ever to a turning wheel. The picture was one of four of the great condemned sinners; only this and the Tityos survive, both in the Prado. The fierce light on the body shows the lesson of Caravaggio. No landscape distracts from the ordeal.""",[
sp(.62,.3,.2,"Straining torso","The muscles stretch and twist as the body is forced round. The painter studies anatomy under extreme tension. Strong light picks out each rib and sinew."),
sp(.72,.55,.12,"Face of Ixion","Turned upside down and half in shadow, the head shows pain without any dignity or relief. The open mouth seems to utter a cry of anguish."),
sp(.25,.78,.16,"The tormentor","A grinning figure emerges from the dark at the lower edge and attends to the bonds of the wheel. Only a part of him is visible in the gloom."),
sp(.22,.35,.18,"Darkness","Most of the setting is swallowed in black, so that the wheel can only be guessed at and the body seems suspended. This economy of setting makes the figure seem all the more vivid.")])

A('Q112045236','en:Saint Bruno Receiving the Rule',"""A kneeling monk in a white habit joins his hands and looks up to an angel who holds an open book in a deep blue sky.
Ribera painted this small canvas in 1643, one of three works commissioned for the private rooms of the prior of the Certosa di San Martino in Naples, a Carthusian house. It shows Bruno of Cologne, founder of the order, receiving its rule from heaven. The painter also supplied larger works for the church. It remains in the museum there.""",[
sp(.62,.52,.14,"Saint Bruno","The shaven head is lifted and the mouth slightly open. His face expresses complete attention to the vision. His hands are pressed together in an attitude of humble devotion."),
sp(.22,.15,.16,"Angel with the book","The small figure descends on the clouds and displays the pages, which contain the rule that the monks were to follow. Its wings and pale skin catch the golden light."),
sp(.55,.8,.2,"White habit","Heavy folds of pale wool are modelled with great richness. The Carthusian dress stands out against the earth and sky. The plain garment speaks of a life of poverty and silence."),
sp(.8,.4,.18,"Blue sky","A broad field of strong blue fills the background, unusual for this painter of dark interiors and very fresh in effect. Below it a low landscape with mountains is faintly visible.")])

A('Q112045368','fr:Martyre de saint Sébastien (Ribera, 1651)',"""A young man tied to a tree raises one arm above his head and lifts his eyes to the sky, two arrows in his body.
Ribera painted this in 1651, near the end of his life. He returned several times to Sebastian, the Roman soldier who was shot with arrows for his Christian faith. Here the body is seen at an angle against an open sky, the wounds are slight and the mood is one of trust rather than agony. The canvas is in the museum of San Martino in Naples.""",[
sp(.72,.27,.14,"Upward gaze","The saint turns his face to heaven with parted lips, finding strength there. The light falls softly on brow and cheek. The expression is calm and intensely focused."),
sp(.8,.1,.16,"Raised arm","Bound high to the trunk, the arm draws the body into a long, graceful curve from hand to hip. The other hand hangs low beside him."),
sp(.3,.51,.15,"Arrow","The thin shaft crosses against the sky and enters the side. There is little blood, and no archers are shown. A second arrow strikes lower down near the hip."),
sp(.4,.8,.22,"White cloth","Loose folds gather around the hips and spill downward, brilliantly lit against the dark rock. It is painted with broad and confident strokes of thick white.")])

A('Q18222990','en:The Blind Sculptor',"""An old man with closed eyes and a beard sits at a table and explores a carved head with his fingers.
Ribera signed and dated this picture in 1632. It was once thought to show the blind Italian sculptor Giovanni Gonnelli, but Gonnelli was then only thirty, far younger than this sitter. It has also been read as the blind philosopher Carneades, or as an image of the sense of touch. First recorded at the Escorial in 1764, it has been in the Prado since 1837. The quiet concentration is deeply human.""",[
sp(.52,.25,.14,"Closed eyes","The face is turned slightly away from the object, showing that the man relies on something other than sight. His brow is furrowed with concentration as he works out what he holds."),
sp(.52,.8,.16,"Exploring hands","Fingers spread over the curls and features of the carving. Touch is painted here as a form of seeing. The knuckles and veins are recorded with great care."),
sp(.5,.9,.14,"Carved head","The stone or plaster head lies under his hands, its classical features picked out by the light. It may stand for the art of sculpture itself."),
sp(.45,.52,.2,"Sober dark coat","The plain black garment with a white collar gives gravity to the figure and concentrates attention on face and hands. The deep shadow behind him adds to the quiet of the scene.")])

A('Q18225106','en:Tityos (Ribera)',"""A naked giant lies chained on his back across a dark canvas and cries out as a bird of prey tears at his side.
Ribera signed and dated this in 1632. In Greek myth Tityos was punished in the underworld for assaulting Leto by having vultures devour his liver, which grew again. It belonged to a set of four condemned sinners bought for the Buen Retiro palace in 1634, a theme that suggests rebellion against rightful power. Only this and Ixion survive, in the Prado.""",[
sp(.72,.35,.14,"The cry","The head is thrown back with mouth open. The agony is shown with a directness meant to shock. The wrinkled brow and staring eyes intensify the effect."),
sp(.45,.5,.12,"The wound","At the side the bird's work is marked in red, the only strong colour in a sombre picture. The bird itself is nearly lost in the surrounding gloom."),
sp(.8,.18,.15,"Chained hand","The wrist is held fast while the fingers splay. The gesture carries the sense of helplessness. The chain links are drawn with hard, cold precision."),
sp(.62,.9,.17,"Foreshortened arm","The other arm and hand thrust out towards the viewer, seeming to break through the surface of the canvas. This bold device brings the suffering uncomfortably close to us.")])

A('Q51955232','en:The Assumption of Mary Magdalene (Ribera)',"""Mary Magdalene rises through a blue sky in a flowing red cloak, borne up by a throng of small angels.
Ribera painted this large canvas in 1636. According to the Golden Legend, the saint spent her last years in solitude and was lifted by angels into the sky each day. The bay below may refer to Naples or to Marseille, where the legend places her. It was probably ordered by a Spanish patron, was once at the Escorial and is now in the Academy of San Fernando.""",[
sp(.52,.18,.14,"Lifted face","The saint looks upward with a rapt expression, long hair falling over her shoulders. Her whole being is turned to heaven. Her hand rests on her breast in a gesture of devotion."),
sp(.8,.35,.18,"Red cloak","The billowing mantle streams to one side, conveying the rush of ascent and giving a great blaze of colour. Its folds are painted with great energy and freedom."),
sp(.45,.8,.24,"Angels","Plump children tumble and push beneath her, their pale bodies forming a cloud that carries the figure aloft. Some look up at her while others seem absorbed in play."),
sp(.85,.93,.13,"Distant bay","Far below, water and hills appear in cool tones, showing how high above the world she has risen. Soft clouds separate the earth below from the figures above.")])

A('Q97594325','en:Saint Peter and Saint Paul (Ribera)',"""Two apostles lean together over a long sheet of writing, one bald and white-bearded, the other dark, with books on the table below.
Ribera painted this around 1616, early in his Italian career, and signed it at length along the edge of the table, naming himself a Spaniard from Xàtiva and a member of the Roman academy. It shows the strong naturalism he took from Caravaggio. The museum in Strasbourg bought it in 1890, and its history can be traced securely back to 1809. The figures are shown at close range.""",[
sp(.25,.25,.15,"Saint Peter","The bald head and grey beard follow the traditional type. Light strikes the furrowed brow as he reads. His yellow cloak glows warmly against the dark ground."),
sp(.8,.3,.15,"Saint Paul","Dark-haired and bearded, he turns his eyes out towards us, drawing the viewer into the discussion. One hand steadies the paper while the other holds a sword."),
sp(.57,.45,.2,"The sheet","The large paper curls and catches the light, forming the brightest shape and the centre of the apostles' attention. Both men hold it, joining the two figures together."),
sp(.6,.82,.2,"Books and signature","Worn volumes lie open on the table, painted with tactile care, near the painter's proud Latin signature. Their curling pages show his delight in close observation.")])

A('Q98545387','en:Communion of the Apostles (Ribera)',"""Christ stands and gives communion to a kneeling apostle, while the others crowd round and angels hover beneath a drawn red curtain.
Ribera completed this large canvas in 1651 for the choir of the Certosa di San Martino in Naples, where it still hangs. It had been ordered in 1638 and closes a cycle that already included works by Guido Reni, Veronese, Stanzione and Caracciolo. A classical arch and open sky give the last supper a grand and airy setting. It is one of the painter's last great compositions.""",[
sp(.73,.55,.13,"Christ","In red and blue he bends slightly and offers the bread. His calm upright figure organises the whole company. The apostles around him lean in to watch the act."),
sp(.45,.75,.16,"Kneeling apostle","Seen from the side in a golden cloak, he leans forward with deep reverence to receive the sacrament. The rich folds of his cloak are painted with great warmth."),
sp(.75,.15,.22,"Angels","A group of small angels looks down from the clouds, showing that heaven attends the first communion. Their soft flesh and drifting poses lighten the solemn scene."),
sp(.42,.25,.18,"Archway","Painted architecture recedes towards the sky, giving depth and a solemn, ordered backdrop to the gathering. The bright sky behind sets off the darker figures in front.")])

A('Q112045366','it:San Girolamo (Ribera Napoli 1651)',"""An old man with a long white beard, bare-shouldered in a red cloak, looks up from his writing beside a skull.
Ribera painted Saint Jerome in 1651. It belongs to the works that the prior of the Certosa di San Martino in Naples gathered from leading painters while renewing his monastery. Jerome, the scholar who translated the Bible into Latin, was one of the artist's favourite subjects, allowing him to study an aged body and face. The painting is now in Naples. The mood is grave and attentive.""",[
sp(.57,.28,.14,"Searching eyes","The saint pauses and looks out, as though weighing a phrase. The wrinkled face is painted with great sensitivity. The light falls strongly on the brow and nose."),
sp(.28,.66,.13,"Quill pen","The white feather in his hand marks him as a writer, the translator whose labour gave the church its Latin Bible. He holds it lightly, ready to continue with the page."),
sp(.1,.62,.11,"Skull","The bone rests close by the paper, a reminder of death that accompanied the hermit's study. Its smooth dome catches a faint light in the corner."),
sp(.72,.7,.22,"Red cloak","The rich drapery recalls the dress of a cardinal, a traditional honour given to Jerome in art. Its warm colour fills the lower half of the canvas.")])

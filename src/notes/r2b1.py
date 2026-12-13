import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q1807195','en:Saint George in the Forest',"""A dense wall of foliage fills almost the whole panel. At its foot a small knight in black armour on a white horse confronts an unremarkable red dragon.
Altdorfer painted this little work in 1510, on parchment laid on linden wood. He was a leading figure of the Danube School, painters for whom forest and mountain scenery became subjects in their own right. Here the usual balance is reversed: the heroic combat takes up only a fraction of the surface, and the living growth of the wood is the true spectacle. The picture is in the Alte Pinakothek in Munich.""",[
sp(.45,.88,.13,"Saint George","The saint sits on a startled white horse, facing his enemy. He is so small among the trees that the viewer has to search for the story the title promises."),
sp(.55,.9,.08,"The dragon","The monster is modest and easy to miss, a tangle of reddish forms in the undergrowth. Its smallness makes the contest seem hushed rather than grand."),
sp(.35,.3,.28,"Leaf by leaf","Countless small touches build up layer upon layer of foliage. This miniature-like technique turns the forest into a shimmering pattern that almost swallows the sky."),
sp(.73,.68,.14,"Glimpse of distance","A single opening reveals far hills and light. The break in the leaves gives relief from the enclosing wood and suggests how deep in it the knight has ridden.")])

A('Q649408','en:Nativity of the Virgin (Altdorfer)',"""Inside a lofty church, angels swing a censer and circle in a great ring through the air, while below, the newborn Mary is tended in a curtained corner.
Altdorfer painted the panel around 1520. The birth of the Virgin, traditionally set in a domestic bedchamber, is moved here into a soaring sanctuary, with the household scene pushed to the lower part. The composition is typical of the Danube School in its inventive staging. The architecture mixes Gothic and Renaissance forms and reflects the painter's interest in building; he later served as city architect of Regensburg. It hangs in the Alte Pinakothek.""",[
sp(.5,.22,.24,"Ring of angels","Small angels link together in a floating circle that weaves between the piers. Their movement turns a quiet birth into a celebration filling the whole church."),
sp(.52,.82,.11,"The newborn","A woman sits holding the infant Mary. This intimate, everyday action is kept small and low, a homely centre beneath all the splendour above. It could be any household welcoming a child."),
sp(.82,.82,.12,"Seated man","A figure with a staff, usually read as Joachim, the child's father, arrives or rests nearby. His bright red clothes mark him out in the grey interior."),
sp(.5,.45,.18,"Church architecture","Clustered columns, ribbed vaults and round-arched galleries recede into shadow. The building itself may allude to Mary as a symbol of the Church. Its arches lead the eye deep into the gloom.")])

A('Q3850303','en:The Martyrdom of Saint Florian',"""Soldiers crowd a wooden bridge over a river, pushing a bound man toward the edge with a millstone, while a wide landscape opens below.
Altdorfer painted the panel around 1518 to 1520. It comes from a series on the life of Saint Florian, a Roman officer put to death for his Christian faith by drowning in the river Enns. The artist signed it with his monogram on a post of the bridge. With its companion scene it passed through a collection in Siena and was transferred in 1914, and it is now in the Uffizi.""",[
sp(.47,.45,.11,"Saint Florian","Stripped and kneeling, the saint prays quietly among his captors. His pale body is the calm point in a press of red and dark costumes."),
sp(.6,.47,.1,"The millstone","The heavy round stone tied to him will drag him under. It became the saint's emblem, along with the water that he is often shown pouring."),
sp(.5,.28,.26,"Crowding soldiers","Bright caps and leaning bodies hem in the victim. Their varied poses and contemporary German dress bring the ancient event into the painter's own day."),
sp(.3,.82,.18,"River landscape","Water, wooded banks and blue mountains stretch beneath the planks. Such scenery, inspired by the Danube region, was the artist's special gift. The bridge posts cut dark verticals across the view.")])

A('Q18683046','en:Christ Taking Leave of His Mother (Altdorfer)',"""Christ raises his hand in blessing as his mother sinks in grief among her companions, beneath tall trees and a broken archway.
Altdorfer painted the panel around 1520. The subject does not come from the Gospels but from later devotional writing: before going to Jerusalem to face his death, Jesus says farewell to Mary. His gesture calms her distress, while apostles wait to set out with him. The towering trees and ruin frame the parting with a sense of foreboding. A tiny donor family kneels at the edge. The work is in the National Gallery in London.""",[
sp(.57,.62,.11,"Christ","Upright in a plum-coloured robe, he lifts his hand toward the mourners. The gesture is at once a blessing and a plea to accept what is coming."),
sp(.29,.82,.14,"The fainting mother","Mary collapses, supported by the women around her. Their bending bodies make a heavy, rounded group that contrasts with the standing figures opposite. Her collapse foretells the grief to come."),
sp(.62,.18,.18,"Feathery trees","The foliage rises in trailing, light-tipped strands. This lively manner of painting trees is a signature of the artist and his Danube School. They rise far above every figure in the scene."),
sp(.2,.45,.16,"Ruined arch","Crumbling masonry overgrown with plants may suggest an old order passing away. It also gives the grieving group a shadowed backdrop. Plants have taken root along its broken top.")])

A('Q1241129','en:San Gallo Annunciation',"""The angel Gabriel kneels with a lily before the Virgin, who turns in surprise from her reading, in front of a classical portico.
Andrea del Sarto painted the panel around 1513 to 1514 for the Augustinian church of San Gallo outside Florence, the middle one of three works he made for it, after a Noli me tangere and before a Disputation on the Trinity. Behind the holy pair the painter sets ruins, small figures and a bright distance. The rich, softly blended colour shows why he was praised in his day as a painter without faults.""",[
sp(.18,.45,.16,"The Virgin","Mary draws back with a poised, sculptural turn. Her red dress and blue mantle are the traditional colours, handled with a smoothness for which the painter was admired."),
sp(.7,.65,.16,"Gabriel","The kneeling messenger raises one hand in greeting and holds a lily, the sign of purity. Two companion angels attend behind him. His lifted hand and flowing robes give the moment movement."),
sp(.83,.12,.13,"The dove","A white bird in a burst of cloud stands for the Holy Spirit. It descends toward Mary at the moment the message is spoken."),
sp(.43,.3,.17,"Portico","The arch and its gallery give the meeting a measured stage. A figure on the balcony above adds a note of everyday life, or of an Old Testament allusion.")])

A('Q3947281','en:Saint John the Baptist as a Boy',"""The young John the Baptist sits half turned against a dark ground, wrapped in a red cloak, holding a bowl, with a reed cross beside him.
Andrea del Sarto painted the panel around 1525. Vasari records two half-length pictures of the boy Baptist by the artist, and this was the first, made for Giovan Maria Benintendi. John was the patron saint of Florence, so images of him had civic as well as religious meaning. Strong modelling in light and shade and a direct gaze give the figure an unusual presence. It hangs in the Palazzo Pitti.""",[
sp(.38,.18,.15,"Direct gaze","The curly-haired youth looks out calmly and seriously. The frank expression invites devotion while keeping the natural quality of a portrait from life. The soft shadows around the eyes add depth to it."),
sp(.75,.55,.2,"Red cloak","The mantle falls in broad folds, its warm colour glowing against the shadows. Red often alludes to the saint's eventual martyrdom. It wraps around one side of the seated body."),
sp(.3,.87,.13,"The bowl","The shallow dish is the attribute of baptism. John would later use water from the Jordan to baptise those who came to him, including Christ."),
sp(.83,.9,.13,"Reed cross","The slender cross foretells the sacrifice that the saint announced. It is one of the standard signs by which he is recognised. It leans lightly beside him against the edge.")])

A('Q444078','en:Saint Sebastian (Antonello da Messina)',"""Saint Sebastian stands pierced by arrows, tied to a tree, in a sunlit paved square with arcades, carpets on balconies and townspeople going about their day.
Antonello completed the panel in 1477 to 1479, after a visit to Venice that is seen as a turning point for painting there. It was once part of an altarpiece. Sebastian was invoked against the plague. The low viewpoint and exact perspective make the figure tower like a column, while his calm face shows no suffering. The work is in the Gemäldegalerie in Dresden.""",[
sp(.47,.16,.2,"Calm face","The saint looks upward and aside with serene detachment. Faith, not pain, is what the painter sets out to show. The upward look was a sign of trust in heaven."),
sp(.47,.45,.2,"Column of the body","Smooth, evenly lit and seen from below, the figure has the clarity of a statue. Its geometry reflects close study of space and proportion. He stands close to us."),
sp(.75,.93,.14,"Fallen column","A broken shaft lies on the pavement in sharp foreshortening. It displays the painter's skill in perspective and recalls the fall of the pagan world."),
sp(.76,.77,.16,"Daily life","Small figures chat, stroll and even doze, paying the martyrdom no attention. The setting suggests a Venetian town, with rugs hung out above. It is an ordinary day.")])

A('Q3937397','en:Portrait of a Man (Antonello da Messina)',"""A young man in a red cap and dark tunic turns three quarters toward the viewer and meets our eyes against a plain black ground.
Antonello painted this small panel around 1475 to 1476. He had absorbed the oil technique and the close observation of Netherlandish painters, and brought them into Italian portraiture, where the profile view was still usual. It has often been suggested that the picture may be a self-portrait, though the sitter is not securely identified. It became widely familiar when it appeared on the Italian 5,000 lire banknote. It is in the National Gallery, London.""",[
sp(.45,.42,.18,"The eyes","The sideways glance follows the viewer. Tiny highlights, made possible by slow-drying oil paint, give the look its moist, living quality. Such a look was still a novelty in Italian portraits."),
sp(.53,.16,.2,"Red cap","The soft cap is the strongest colour in the picture. It frames the face and lifts it away from the darkness behind. Its folds are shaded with great subtlety."),
sp(.4,.58,.14,"Modelling","Cheek, lips and the shadow of the beard are built from delicate gradations. The solid, rounded form shows an Italian sense of volume joined to northern detail."),
sp(.5,.82,.18,"Plain dress","The dark tunic with a sliver of white at the neck is kept simple, so that nothing competes with the face. This plain manner became a model for later portraits.")])

A('Q5108945','en:Christ at the Column (Antonello da Messina)',"""Christ, crowned with thorns and with a rope around his neck, lifts his face with parted lips, filling a tiny panel.
Antonello painted it around 1476 to 1478, among his last years. The subject is the Flagellation, but the painter cuts away the column, the tormentors and the setting, leaving only the sufferer at very close range. The work shows how he had brought Netherlandish exactness and Venetian softness into a mature style. Its small size suggests that it was meant for private prayer, held or set close to the eye. It is in the Louvre.""",[
sp(.62,.36,.2,"Upturned eyes","The gaze is raised toward heaven, wet with tears. The expression asks the viewer to share the pain rather than merely witness a story."),
sp(.45,.14,.22,"Crown of thorns","The woven branches press into the brow. Each spine is picked out with a precision that makes the hurt almost physical. Small drops of blood run from the wounds."),
sp(.22,.55,.18,"Curling hair","Long locks fall in separate strands, painted with a fine brush. Such detail reflects the lesson of painters from the north. They frame the face and soften its outline."),
sp(.5,.9,.17,"The rope","A knotted cord hangs around the neck and chest. It stands in for the whole scene of binding and scourging that lies outside the frame.")])

A('Q15935001','fr:Le Condottiere (Antonello de Messine)',"""A man with a firm jaw and a small scar on his lip looks sharply from a dark ground, his head turned three quarters.
Antonello painted the portrait around 1475, during his stay in Venice. It is known as the Condottiere, a name for a commander of hired troops, because of the sitter's air of hard determination, though his identity is unknown. The three-quarter view, unlike the usual Italian profile, and the use of oil in the manner learned from painters such as Jan van Eyck were new to Italian portraiture. It hangs in the Louvre.""",[
sp(.45,.4,.17,"Penetrating look","The eyes are fixed directly on the viewer with a cool, appraising stare. It is largely this look that earned the sitter his martial nickname. Few portraits of the century feel so immediate."),
sp(.37,.55,.1,"Scarred lip","A small mark on the upper lip is recorded without flattery. Such frankness gives the face the force of a particular person. It adds to his hard air."),
sp(.5,.25,.2,"Bowl of hair","The thick, straight hair frames the features like a helmet, painted strand by strand above the brow. Its straight cut follows the fashion of the day."),
sp(.5,.82,.22,"Darkness","The dark tunic almost dissolves into the background, so that the lit face stands forward with a sculptural solidity. Only a sliver of white collar breaks the dark.")])

A('Q7732307','en:The Entombment (Bouts)',"""Mourners lower the body of Christ into a stone tomb, each absorbed in quiet sorrow, under a pale sky and a gentle landscape.
The work is attributed to Dieric Bouts and was probably painted between about 1440 and 1455 in glue-based colour on linen, a fragile technique of which few examples survive. It is thought to have been a wing of a large folding polyptych with a Crucifixion at its centre, now broken up. The matt, muted surface is very unlike the gloss of oil and suits the restrained mood. It is in the National Gallery, London.""",[
sp(.3,.4,.18,"The body","The pale figure is wrapped in a long white cloth that the bearers use to support it. Its stillness is the focus of every gaze."),
sp(.33,.22,.11,"The Virgin","Mary, veiled, bends close and touches her son for the last time. The gesture is small and controlled, with no loud display of grief."),
sp(.62,.75,.14,"Kneeling woman","The woman in a white headdress and pale cloak kneels with her back partly turned, leading the viewer into the circle of mourners. Her pale cloak is one of the lightest shapes in the scene."),
sp(.82,.17,.15,"Quiet landscape","Fields, trees and distant buildings roll gently away. The calm countryside, painted in soft tones, deepens the hush of the burial. A few small travellers or buildings show that life goes on.")])

A('Q537192','pl:Chrystus w domu Szymona (obraz Dirka Boutsa)',"""At a table laid with bread, fish and glasses, a woman kneels to anoint the feet of Christ while his host and two apostles look on and a monk prays.
Bouts painted the scene around the middle of the fifteenth century. It comes from the Gospel of Luke, where a Pharisee named Simon invites Jesus to dine and a sinful woman washes his feet with her tears. The host is troubled, but Jesus forgives her. The kneeling figure in white is evidently the donor who paid for the work. It is in the Gemäldegalerie in Berlin.""",[
sp(.14,.78,.14,"The penitent woman","Bent to the floor, she dries and anoints the feet with her long hair. Her humble act is the moral heart of the story and is often linked with Mary Magdalene."),
sp(.84,.6,.13,"Praying donor","The white-robed cleric kneels as if present at the meal. Including the patron in a sacred scene was a common Netherlandish practice. His black and white habit sets him apart from the diners."),
sp(.53,.55,.17,"Still life on the table","Loaves, knives, fish and vessels are set out with patient exactness on a creased cloth. Some can be read as allusions to the Eucharist. The cloth hangs stiffly."),
sp(.27,.28,.12,"Christ blessing","Jesus raises his hand as he answers his host. The calm gesture shows that he accepts the woman whom others would turn away. His companions watch.")])

A('Q3210251','en:Magdalene with Two Flames',"""A young woman sits in darkness, hands folded on a skull in her lap, turning toward a candle that is reflected in a mirror.
Georges de La Tour, a painter from the duchy of Lorraine, returned several times to the penitent Magdalen. She has put aside her jewels, which lie on the table and floor, and given up a worldly life for one of reflection. The single flame and its double in the glass suggest how quickly life burns away. Collectors gave the canvas to the Metropolitan Museum of Art in New York in 1978.""",[
sp(.72,.3,.17,"Candle and mirror","The flame and its reflection are the only source of light. A mirror, once a sign of vanity, now serves meditation on the passing of time."),
sp(.53,.67,.12,"The skull","Resting beneath her hands, the skull is the classic reminder of death. She holds it quietly, without fear. Its pale curve answers the roundness of the candlelit hands."),
sp(.43,.18,.14,"Averted face","She looks away from us, her profile barely lit. The turned head makes her thought private and keeps the viewer at a respectful distance."),
sp(.55,.93,.2,"Cast-off jewels","A string of pearls and other ornaments lie abandoned in the shadows, marking the life she has renounced. They glint faintly, still within reach but ignored.")])

A('Q8774031','en:The Newborn Child',"""By the light of a hidden candle, a young mother in red cradles a tightly swaddled infant, while an older woman shades the flame with her raised hand.
La Tour painted the canvas in the mid 1640s. Nothing names the figures, and it can be seen as an ordinary scene of birth, or as the Virgin and Child with Saint Anne, which explains why it is also called the Nativity. The simplified shapes and deep quiet are hallmarks of the painter's late night pieces. It is one of the treasures of the fine arts museum in Rennes.""",[
sp(.55,.68,.14,"Swaddled infant","The baby is wrapped in white bands, as newborns then were. The small glowing face is the brightest point and the centre of both women's attention."),
sp(.32,.47,.1,"Raised hand","The older woman screens the candle, so that the flame itself is unseen. Her gesture can also be read as a blessing. It gives the scene a sense of hushed protection."),
sp(.66,.32,.14,"Mother's face","Lowered eyes and smooth features express wonder and calm. La Tour reduces the face to broad planes of warm light. Nothing distracts from this quiet look downward."),
sp(.68,.7,.22,"Red dress","The large, simple mass of red holds the composition together and reflects warmth back onto the child. Its edges are clear against the plain dark ground.")])

A('Q9335245','en:The Dream of Saint Joseph (La Tour)',"""An old man dozes over an open book by candlelight, while a child in an embroidered sash stretches out a hand toward him without quite touching.
La Tour painted the work between about 1628 and 1645. In the Gospel of Matthew, an angel appears to Joseph in dreams with messages about Mary and her child. The painter gives the messenger no wings or halo, so the visitor might be an angel or simply a young girl. This refusal of the usual signs makes the holy encounter feel both plain and mysterious. It belongs to the fine arts museum of Nantes.""",[
sp(.73,.32,.14,"Sleeping Joseph","His head rests on his hand and his beard catches the light. He has nodded off while reading, unaware of the presence beside him."),
sp(.2,.2,.13,"The messenger","The child's profile is outlined against the dark, lit from below. Only the stillness and the outstretched arm suggest something more than human. No wings, halo or other sign announces who it is."),
sp(.5,.44,.11,"The hand","Held just short of contact, the fingers seem to speak into the dream. The gap is one of the most delicate passages in the picture."),
sp(.4,.6,.14,"Hidden flame","The candle is screened by the raised arm and sends a warm glow over both figures, leaving all else in shadow. This was a favourite device of the painter.")])

A('Q11740522','fr:La Femme à la puce',"""A woman sits alone at night, her shift open, and crushes a flea between her thumbnails by the light of a candle standing on a chair.
La Tour painted the canvas in the early 1630s. It turns a humble and very common nuisance into an image of great stillness, with large simple forms and a limited range of red and brown. Some have looked for a religious or moral meaning, but the painter gives none away. A historical society in Lorraine acquired it in 1955 for the Lorraine museum in Nancy, the artist's home region.""",[
sp(.57,.42,.13,"Busy thumbs","Both hands meet close to her body in a small, precise action. The whole composition is arranged to lead the eye to this point."),
sp(.3,.45,.12,"Candle","The flame sits on the seat of a chair and lights the figure from the side. It is the sole source of light in the room."),
sp(.6,.17,.16,"Bowed head","Her hair is tied up and her eyes are lowered in total concentration. She is unaware of any onlooker. Her whole attention is bent toward her own hands."),
sp(.45,.75,.18,"Bare legs","The simplified limbs and the plain stool are modelled like carved forms, giving an ordinary moment a monumental calm. Warm light slides along them and fades into the floor.")])

A('Q655657','en:Death of the Virgin (Hugo van der Goes)',"""The apostles crowd around the bed where Mary lies dying, their faces drawn with grief and bewilderment, as Christ appears above in a circle of light.
Hugo van der Goes painted the panel around 1472 to 1480. The story comes from the Golden Legend, a thirteenth-century collection of saints' lives, which tells how angels carried the apostles to Mary's house on clouds. The cold, clear colours and restless hands give the scene an unusual emotional tension. The painter later entered a monastery and suffered a mental crisis. The work is in the Groeningemuseum in Bruges.""",[
sp(.45,.1,.18,"Christ in glory","Framed by a ring of light and attended by angels, Christ opens his arms to receive his mother's soul. The vision hovers where the apostles seem not to see it."),
sp(.4,.43,.15,"The Virgin","Mary lies pale on a blue covered bed, her eyes turned upward. She sees what the grieving men around her do not. Her stillness contrasts with the agitation all around."),
sp(.62,.83,.18,"Apostle in rose","Seated close to the front, he stares out with a troubled, absent look, drawing the viewer into the room. His pink robe is one of the strongest colours here."),
sp(.62,.3,.13,"Restless hands","Candle, book and clasped or raised hands fill the space around the bed. Each apostle reacts in his own way. Together they make a restless rhythm around her.")])

A('Q2741537','en:Adoration of the Shepherds (van der Goes)',"""Two men draw back green curtains to reveal the infant in the manger, adored by Mary, Joseph and angels, as shepherds rush in from the side.
This late work by Hugo van der Goes, painted around 1480, is unusually wide. The two half-length figures who open the curtains are thought to be prophets who foretold the birth; they present the scene to us like a stage performance. The shepherds' rough eagerness contrasts with the stillness at the centre. The painter is said to have made it before retiring to religious life. It is in the Gemäldegalerie, Berlin.""",[
sp(.29,.42,.12,"Rushing shepherds","With open mouths and tumbling steps, the herdsmen burst onto the scene. Their weathered faces are studied with startling realism. One seems to kneel while still in motion."),
sp(.67,.75,.1,"The manger","The newborn lies on straw and white cloth in a wooden crib. A sheaf of wheat nearby can allude to the bread of the Eucharist."),
sp(.92,.6,.1,"Prophet with curtain","One of the two large figures pulls the drapery aside and points the way, linking Old Testament promise with its fulfilment. He looks out as if inviting the viewer in."),
sp(.53,.45,.1,"Mary","Kneeling in deep blue with joined hands, she is the calm axis around which the angels and visitors gather. Around her, small angels kneel and watch.")])

A('Q1952284','en:The Adoration of the Kings (Gossaert)',"""Kings in magnificent costumes bring gifts to the Christ Child amid the broken arches of a ruined palace, while angels hover in the sky.
Jan Gossaert, also called Mabuse, painted this large panel between about 1510 and 1515. He signed it cunningly, in the embroidered headdress of King Balthazar and on the collar of an attendant, yet it was sometimes given to Dürer. The wealth of brocade, fur and goldsmith's work shows the Netherlandish love of detail, and the classical ruins point to the painter's interest in ancient architecture. It is in the National Gallery, London.""",[
sp(.5,.63,.11,"Mother and Child","Mary, in blue, sits calmly with the infant at the centre of a ring of visitors. All the splendour around converges on them. Her calm contrasts with the busy retinue behind."),
sp(.67,.68,.1,"Kneeling king","The old king has laid aside his hat and offers a golden vessel. Kneeling, the greatest rank bows to a child. His red robe and grey head stand out clearly."),
sp(.22,.5,.14,"Balthazar","The richly dressed king stands holding his gift, his towering headdress bearing the artist's hidden signature. The fabrics of his costume are painted thread by thread."),
sp(.45,.14,.2,"Angels above","Bright-winged angels and the star fill the upper air among the arches. The crumbling building stands for the old order giving way. Their robes and wings add flashes of pure colour.")])

A('Q4892475','fr:Danaé (Gossaert)',"""Danaë sits in a circular pavilion ringed with marble columns and gazes up as a shower of gold drifts down to her.
Gossaert painted the panel around 1527. In Greek myth, Danaë was shut away by her father, but Zeus reached her in the form of golden rain, and she bore the hero Perseus. The elaborate building draws on Italian Renaissance architecture, including the manner of Bramante, which the painter could have seen when he travelled to Rome in 1509 with his patron. It is one of the early northern treatments of a classical nude. It is in Munich.""",[
sp(.52,.2,.16,"Shower of gold","The god arrives as a stream of glittering flecks falling through the open top. Later viewers read the gold both as divine grace and as worldly wealth."),
sp(.57,.62,.13,"Upward gaze","Seated on a cushion, Danaë lifts her eyes toward the light. Her blue drapery recalls the colour usually worn by the Virgin. She seems calm and receptive."),
sp(.18,.45,.16,"Marble columns","Polished shafts and carved capitals surround her. The painter delights in coloured stone and in rigorous perspective. Their dark gleam frames the figure like a theatre."),
sp(.75,.3,.16,"City beyond","Between the columns rise towers and facades mixing Gothic and classical forms, a fantasy that contrasts with her confinement. The sharp blue sky makes each pinnacle stand out.")])

A('Q3937560','fr:Portrait de Guillaume Jouvenel des Ursins',"""A stout man in a fur-trimmed red robe kneels in profile with joined hands before a wall of gilded ornament, a book on a cushion before him.
The portrait is attributed to Jean Fouquet, the leading French painter of the fifteenth century, and dates from about 1460. Guillaume Jouvenel des Ursins was chancellor of France under Charles VII and again under Louis XI. Fouquet worked repeatedly for the financiers and counsellors around the court. The praying pose suggests that the panel once formed part of a devotional ensemble facing a holy figure. It is in the Louvre.""",[
sp(.45,.3,.15,"Weighty profile","The heavy features are modelled with solid, unflattering truth. The slightly turned head conveys both authority and devotion. Fouquet shows every fold of an older man's face."),
sp(.75,.58,.1,"Joined hands","The pale hands pressed together point toward the unseen object of prayer. They are the second focus after the face. They rest just above the cushion and book."),
sp(.5,.62,.22,"Red robe","The broad crimson garment edged with fur speaks of high office and gives the figure a monumental bulk. Its folds are picked out with touches of gold."),
sp(.3,.09,.15,"Gilded heraldry","Carved pilasters and animals holding shields allude to the family name, which evokes a bear. The golden wall declares rank. Such settings were a way of naming a patron without words.")])

A('Q3399420','fr:Portrait de Charles VII',"""The king of France faces us between two white curtains, in a red robe and a broad hat, his hands resting on a cushion.
Jean Fouquet painted the portrait around the middle of the fifteenth century in oil on oak, and it is among the earliest independent royal portraits of its kind in western painting. Charles VII had been crowned with the help of Joan of Arc and went on to drive the English from almost all of France. The painter does not flatter his tired face. The Louvre acquired the panel in 1838.""",[
sp(.53,.3,.14,"The royal face","Small eyes, a long nose and a full mouth are recorded frankly. The expression is wary and withdrawn rather than heroic. His pale skin shows against the green hanging."),
sp(.5,.13,.2,"Broad hat","The dark blue hat with gold pattern adds to the king's presence and frames his head like a crown. Its gold zigzags are one of the few bright ornaments."),
sp(.15,.2,.18,"Parted curtains","The drawn hangings recall the private oratory from which a king heard mass. They also reveal him like a sacred image. The white folds frame the dark green behind him."),
sp(.45,.72,.25,"Padded shoulders","The fashionable robe swells into a wide shape that fills the frame, making a slight man appear imposing. His clasped hands below are small by comparison.")])

A('Q3897210','en:Landscape with Charon Crossing the Styx',"""A vast blue river divides a green paradise from a burning land, and in the middle of it the ferryman Charon rows a small soul across.
Joachim Patinir, one of the first painters to make landscape the chief subject, created this panel around 1515 to 1524. It joins classical myth with Christian ideas of heaven and hell: the soul has not yet landed and seems to hesitate between the two shores. The high viewpoint lets the eye travel far into the distance, a device Patinir made his own. The work is in the Prado in Madrid.""",[
sp(.5,.62,.1,"Charon's boat","The giant ferryman and his tiny passenger are caught in mid-stream. The soul appears to look toward the easier-seeming shore that leads to hell. This moment of choice was the point of the picture."),
sp(.18,.6,.16,"Paradise","Meadows, a fountain and angels fill the near bank on one side. The way there is narrow and rocky, following Gospel imagery. Small figures stroll there."),
sp(.85,.3,.16,"Fires of hell","Flames and smoke rise over dark ruins, and a gateway is guarded by the three-headed dog Cerberus below. It is a warning that the easy road can deceive."),
sp(.5,.18,.2,"World in bands","Brown, green and blue succeed one another from near to far, a colour scheme that Patinir used to create enormous depth. The sky repeats the same cool tones with scattered clouds.")])

A('Q5803847','fr:Paysage avec la fuite en Égypte (Patinier)',"""The Holy Family makes its way along a path, tiny beneath jagged crags, with farms, woods and blue mountains spreading far beyond.
Patinir painted this small panel around 1515. The flight from Herod's soldiers is told in the Gospel of Matthew, but here it is almost an occasion for the scenery. The painter grew his wide panoramas out of the backgrounds of earlier religious pictures and gave landscape its first period of glory in the Low Countries. Steep imaginary rocks tower over ordinary village life. It is in the museum in Antwerp.""",[
sp(.37,.88,.12,"Mother and donkey","Mary rides with the child while Joseph goes beside them. Their small size stresses the length and danger of the journey. They have left the village road for the open country."),
sp(.25,.3,.2,"Fantastic crags","Sharp pinnacles rise unlike anything in the flat Netherlands. Such rocks became a signature of the painter and his followers. They rise abruptly and dwarf the travellers passing below."),
sp(.68,.62,.15,"Village life","Cottages and fields go on as usual, giving the sacred story a setting that viewers would recognise. Tiny figures can be found going about their tasks."),
sp(.75,.3,.2,"Blue distance","Forms turn cooler and paler toward the horizon, an early and effective use of colour to suggest great space. Mountains and water dissolve into one another far away.")])

A('Q3224308','en:Marriage of the Virgin (Perugino)',"""In a broad paved square before a domed temple, a priest joins the hands of Mary and Joseph as he places the ring, with their attendants ranged on either side.
The painting is usually given to Perugino, though some attribute it to his pupil Lo Spagna. The work was first commissioned from Pinturicchio for the cathedral of Perugia, where the ring of the Virgin was venerated, and Perugino took it over around the start of the sixteenth century. The calm symmetry strongly influenced the young Raphael. It is now in the fine arts museum of Caen.""",[
sp(.5,.66,.1,"The ring","The priest holds the couple's hands at the exact centre as Joseph offers the ring, the relic that gave the altarpiece its purpose. Each figure turns quietly toward this small gesture."),
sp(.5,.25,.22,"Domed temple","The many-sided building rises on the central axis. It represents the temple of Jerusalem in the ideal form favoured by Renaissance architects. Its doors open to the sky."),
sp(.5,.5,.18,"Open square","The patterned pavement and small figures create deep, orderly space between the ceremony and the architecture. Strolling people, very small, show the size of the space."),
sp(.18,.75,.17,"Disappointed suitors","Young men stand on Joseph's side. According to legend, their rods stayed bare while his flowered, marking him as chosen. One bends his rod across his knee in disappointment.")])

A('Q673112','en:Apollo and Daphnis',"""A graceful nude Apollo leans on a staff and watches a seated youth playing pipes, in a clear landscape with a bridge, hills and birds.
Perugino painted this small panel around 1483 to 1490s for Lorenzo de' Medici. The player was long taken to be Marsyas, the satyr who rashly challenged the god, but he is now generally identified as the shepherd Daphnis. In the nineteenth century the picture was believed to be by Raphael. The poised figures reflect the Florentine court's love of classical poetry and ancient sculpture. The Louvre bought it in 1883.""",[
sp(.7,.45,.2,"Apollo","The god stands in a relaxed, swaying pose modelled on ancient statues. His long hair and ideal proportions mark him as divine. His pale body stands out against the darker ground."),
sp(.25,.62,.18,"The piper","The youth bends over his instrument, absorbed in the melody. His pastoral music suits the quiet countryside around him. He sits on a bank, naked like the god who listens."),
sp(.62,.85,.11,"The lyre","The god's instrument rests between the two figures. It recalls that Apollo was the patron of music and poetry. It stands upright on the ground, silent for the moment."),
sp(.4,.3,.2,"Umbrian distance","Slender trees, a bridge and soft blue hills form the airy background for which Perugino was widely imitated. Birds cross the sky, adding movement to the calm scene.")])

A('Q945250','en:Portrait of Francesco delle Opere',"""A man with bushy hair and a black cap rests his hands on a ledge and looks directly out, with a tranquil landscape behind him.
Perugino painted the portrait in 1494. The sitter, Francesco delle Opere, was a Florentine craftsman whose name is recorded on the back of the panel. He holds a scroll with Latin words meaning fear God, the opening of a sermon by the preacher Savonarola, then at the height of his influence. The clear view and sharp detail owe much to Netherlandish portraits. The work is in the Uffizi.""",[
sp(.45,.3,.2,"Steady look","The firm mouth and level eyes give a strong sense of character. Nothing softens the direct encounter with the viewer. Such frankness was highly valued in Florentine portraiture."),
sp(.22,.88,.11,"The scroll","The rolled paper bears a short religious warning. It links the sitter with the moral fervour that was sweeping Florence. His other hand rests beside it on the painted ledge."),
sp(.5,.72,.2,"Black and red","The dark gown opens on a red doublet, a bold vertical that leads the eye up to the face. The simple black cap crowns the composition."),
sp(.82,.45,.18,"Calm landscape","Water, slender trees and blue hills stretch behind the shoulder, painted with the soft light typical of the artist. The distant view opens the space around the sitter.")])

A('Q867678','en:Antea (Parmigianino)',"""A young woman in a golden satin dress stands facing us, a marten fur over one shoulder, one gloved hand holding a chain at her breast.
Parmigianino painted the portrait in the mid 1530s. The name Antea was attached to it later, and the sitter's identity has been much debated, with proposals ranging from a courtesan to a noble bride or an ideal of beauty. It was recorded in the Farnese collections in Parma in 1671. Elongated proportions and a porcelain smoothness are typical of Mannerism. The canvas is in the Capodimonte museum in Naples.""",[
sp(.52,.2,.13,"Fixed gaze","The oval face and wide eyes look straight out with unusual stillness. This directness is a large part of the picture's fascination. Her hair is braided and set with a small jewel."),
sp(.33,.45,.18,"Marten fur","The animal pelt with its small head was a costly accessory, sometimes linked with hopes of childbirth. Wearing one over the shoulder was a fashion among wealthy women."),
sp(.72,.48,.1,"Hand and chain","The bare hand toys with a gold chain over her heart, a delicate gesture that draws the eye. The other hand is covered by a glove."),
sp(.56,.75,.2,"Shimmering dress","Gold satin and a fine striped apron are painted with a sheen that competes with the face for attention. The long skirt stretches the figure into an elegant column.")])

A('Q3275305','en:The Vision of Saint Jerome (Parmigianino)',"""John the Baptist kneels and points upward to the Virgin and Child enthroned on a crescent moon, while Saint Jerome sleeps on the ground behind.
The altarpiece was commissioned in Rome in January 1526 by Maria Bufalini to decorate her family chapel in San Salvatore in Lauro. Parmigianino was still at work when imperial troops sacked the city in 1527; according to Vasari, soldiers found him painting. The tall, narrow format and twisting, elongated figures show Mannerism in full flower. The panel is now in the National Gallery in London.""",[
sp(.5,.62,.14,"Pointing Baptist","John twists toward the viewer and throws his arm upward in a bold foreshortening, directing all eyes to the vision. His lean body and reed cross are painted with great energy."),
sp(.5,.18,.2,"Virgin in glory","Mary sits high in a burst of light with the Child standing between her knees, remote and radiant. The crescent moon beneath recalls the woman of the Apocalypse."),
sp(.75,.82,.14,"Sleeping Jerome","The saint lies in the shadowed wilderness. The apparition above may be what he sees in his dream. His red cloth glows faintly amid the dark plants."),
sp(.5,.45,.13,"The Child","The infant steps forward with a lively pose that recalls works by Michelangelo, which the painter studied in Rome. He leans against his mother's knees, looking out.")])

A('Q4791095','en:Aristotle with a Book',"""An old man in a worn brown cloak leafs through a great volume beside loose papers, lit sharply against a dark background.
Jusepe de Ribera, a Spaniard who worked in Naples, painted this Aristotle in 1637. It belongs to a set of six ancient philosophers commissioned by the Prince of Liechtenstein in 1636. Ribera followed a popular seventeenth-century idea of showing great thinkers as ragged beggars, rich in learning and poor in goods. The strong light and dark, learned from Caravaggio, gives rough cloth and weathered skin great presence. It belongs to the museum in Indianapolis.""",[
sp(.55,.27,.15,"Lowered head","The thinker is seen in profile, intent on the page. His seriousness makes the humble model into a figure of wisdom. Light strikes his brow and the bridge of his nose."),
sp(.27,.69,.14,"Great book","The thick volume stands for the philosopher's vast writings. His hand holds it open with practised familiarity. The page edges and binding are painted with real weight."),
sp(.3,.89,.17,"Loose papers","Curling sheets lie in the light, painted with such care that their edges seem to stand out from the canvas. They are a reminder that study was his daily labour."),
sp(.75,.5,.18,"Torn cloak","The split and patched garment announces poverty. Its broad, textured paint is a pleasure in itself. Warm browns and ochres bring it out from the shadow.")])

A('Q18170716','en:Democritus (Ribera)',"""A lean, laughing man in a dark, ragged coat holds a pen and compasses or instruments, with books and papers on the table before him.
Ribera painted the canvas in 1630. The figure was long called Archimedes because of the geometrical papers, but the smile has led scholars to identify him as Democritus, the Greek thinker known as the laughing philosopher, who found human folly comic. Ribera gives him the face of a man of the people from the Naples of his own time. The work hangs in the Prado.""",[
sp(.5,.25,.14,"The smile","The toothy, knowing grin meets the viewer directly. It is the chief clue to the philosopher's identity. Wrinkles around the eyes make the laughter convincing."),
sp(.5,.62,.11,"Pen in hand","The bony hand holds a writing tool, suggesting work just interrupted by a visitor. The painter records each knuckle and vein with care. He seems amused at us."),
sp(.35,.9,.18,"Books and papers","A sheet with figures and thick volumes make up a still life of learning, painted with strong texture. Their worn corners and crumpled pages suggest constant use."),
sp(.62,.52,.18,"Ragged coat","The dark, open garment shows that wisdom here has nothing to do with wealth or rank. His thin chest shows where the cloth falls open.")])

A('Q315716','en:Stuppach Madonna',"""The Virgin, seated in a garden beneath a rainbow, smiles at her child and offers him a fruit, surrounded by flowers, a church and a wide landscape.
Grünewald painted the panel between about 1514 and 1519. With the Isenheim Altarpiece it counts among his chief works, and it is thought to belong to an altar he made for Aschaffenburg. The setting is filled with symbols of Mary, drawn from devotional writings such as the visions of Saint Bridget. It now hangs in the parish church of Stuppach near Bad Mergentheim, from which it takes its name.""",[
sp(.52,.45,.13,"Tender exchange","Mother and child look at each other with playful warmth, a contrast with the anguish of the painter's Crucifixion scenes. The child wears a string of red beads, a common protective charm."),
sp(.5,.3,.2,"Rainbow","The arc behind the Virgin's head is a sign of reconciliation between heaven and earth, and serves as a halo. Its glowing colours spread across the sky behind her."),
sp(.75,.83,.13,"White lilies","The tall flowers in a vase stand for purity. Grünewald paints them and the nearby plants with botanical care. A crystal or pottery vessel holds some of the flowers."),
sp(.82,.22,.18,"The church","The great red sandstone building resembles Strasbourg cathedral and evokes Mary as an image of the Church. Its tracery and rose window are painted in close detail.")])

A('Q878981','en:The Mocking of Christ (Grünewald)',"""Christ sits blindfolded and bound on a low wall while his tormentors pull the rope, raise their fists and beat a drum around him.
Grünewald painted this panel between 1503 and 1505, one of his earliest known works. The Gospels tell how the guards covered the prisoner's eyes, struck him and taunted him to name who had done it. The crowded, shallow space and clashing colours press the violence close to the viewer. It may have been made in memory of a woman of a noble family. The work is in the Alte Pinakothek.""",[
sp(.27,.65,.17,"Blindfolded Christ","Seated low and unresisting, with a white cloth over his eyes, he is the still centre of a turmoil of limbs. His bound hands rest helplessly in his lap."),
sp(.66,.72,.18,"Torturer with rope","Seen from behind, the man in bright hose strains on the cord. His twisting stance drives the whole composition. His striped and coloured costume was that of German soldiers of the painter's day."),
sp(.22,.2,.14,"Drum and pipe","Musicians add noise to the mockery, turning cruelty into a grotesque entertainment. The drum and flute were instruments of fairs and marches, out of place beside such suffering and painted with a sharp, unsettling energy."),
sp(.75,.3,.15,"Onlooker in white","The plump man appears to speak calmly with another figure, perhaps urging mercy or simply watching. His calm, round face and light clothing set him apart from the violence around him.")])

A('Q9018766','en:Nativity (Christus)',"""Mary, Joseph and small angels kneel around the newborn under a wooden shed, seen through a painted stone arch, with hills and a town beyond.
Petrus Christus painted the panel in the mid 1450s. A follower of Jan van Eyck and Rogier van der Weyden, he became the leading painter in Bruges. The carved arch in grey tells the story of Adam and Eve and their sons, reminding the viewer of the sin from which the child has come to save humanity. Joseph has removed his wooden pattens, as on holy ground. It is in Washington.""",[
sp(.45,.82,.13,"The newborn","The tiny child lies bare on the ground, as described in the visions of Saint Bridget, while everyone adores him. Small angels in coloured robes kneel on either side of him."),
sp(.5,.08,.25,"Carved arch","Small sculpted scenes and figures frame the view. They set out the Fall of mankind as a prologue to the birth. The painter imitates stone so well that it seems carved."),
sp(.7,.65,.14,"Joseph","The old man in red and green bows with uncovered head. His pattens set aside show reverence. His staff and hat are set aside as he bows."),
sp(.65,.38,.18,"Distant town","A sunlit valley with buildings opens behind the shed, standing for the world that does not yet know what has happened. Travellers and fields appear in careful miniature.")])

A('Q9019496','de:Die Schachpartie (Lucas van Leyden)',"""A woman makes a move on a chessboard while her opponent ponders and a crowd of onlookers leans in, exchanging glances and advice.
Lucas van Leyden painted the small panel around 1508, when he was still very young. The game played is an old variant with a larger board than modern chess. The scene is one of the earliest genre pictures in Netherlandish art, and it has also been read as a contest between the sexes, or a game of courtship. It has belonged to the Berlin Gemäldegalerie since 1874.""",[
sp(.73,.67,.11,"The winning move","The woman's hand reaches calmly to the pieces. Her confidence has drawn everyone's attention to the board. Her red and white costume also makes her stand out."),
sp(.65,.43,.12,"Troubled player","The man opposite bends forward in a fur-collared coat, apparently aware that the game is turning against him. His knitted brow suggests he is searching for a way out."),
sp(.48,.2,.14,"Advisers","A bystander leans over and points, offering counsel. Each face is given its own reaction. The crowded heads press forward into a shallow space."),
sp(.5,.84,.2,"The board","Red and pale squares and small wooden pieces are set out precisely, the fixed centre of a crowded composition. It tilts toward us so that the position can be seen.")])

A('Q6119716','en:Saint Sebastian Tended by Irene (ter Brugghen)',"""Two women lower the wounded Sebastian from the tree, one cutting the cord at his wrist while the other draws an arrow gently from his side.
Hendrick ter Brugghen painted the canvas in 1625 in Utrecht. He had worked in Italy and was among the Dutch followers of Caravaggio. According to legend, Sebastian survived the archers, and Irene of Rome and her maid nursed him back to health. The subject was popular in times of plague, when the saint was called on for protection. This masterpiece belongs to the Allen Memorial Art Museum at Oberlin College.""",[
sp(.57,.35,.15,"Irene","With a calm, attentive face under a white headcloth, she works to remove the arrow. Care, not martyrdom, is the subject. Her white headdress is the brightest passage in the painting."),
sp(.72,.45,.13,"Slumped head","The saint's head drops against her, grey-green with pain and loss of blood, yet still alive. The painter does not spare the signs of his suffering, yet keeps them quiet."),
sp(.12,.1,.14,"Bound wrist","The maid unties the arm that is still fixed to the tree, releasing the body into her mistress's care. Her fingers work carefully at the knot above his head."),
sp(.18,.75,.18,"Armour and cloth","A rich red and gold garment lies beside him, a reminder that Sebastian was an officer in the Roman guard. The rich brocade is painted with loose, glowing strokes.")])

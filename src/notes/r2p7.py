import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q3955636','en:The Separation of Light from Darkness',"""A powerful bearded figure in a rose coloured robe twists upward with both arms raised, pushing apart masses of pale light and shadow.
Michelangelo painted this on the ceiling of the Sistine Chapel, probably in the summer of 1512, in the last year of the work. In the order of the story it is the first of nine scenes from the Book of Genesis, showing the very first act of creation. The figure was painted with great speed and freedom. The fresco remains in the Vatican.""",[
sp(.5,.12,.2,"Raised arms","Both arms reach over the head as though wrestling with something that has weight. The effort makes an invisible act, the division of light from dark, into a physical struggle that we can feel."),
sp(.52,.4,.15,"The foreshortened head","Seen steeply from below, the face is tipped back so that the beard and chin come forward. This daring angle was designed for viewers standing on the chapel floor far beneath."),
sp(.62,.2,.18,"Swirling light","Pale, cloud like rings spin around the head and hands, while darker tones gather at the other side. Nothing solid yet exists apart from the Creator in this first moment."),
sp(.45,.78,.24,"Rose robe","The heavy garment winds round the body in broad folds that echo its turning movement. Simple, strong colour keeps the form clear even when it is seen from a great distance.")])

A('Q4009159','en:The Old Woman (Giorgione)',"""An elderly woman with a white cloth on her head looks out over a stone ledge, her mouth slightly open, and points to herself while holding a slip of paper.
Giorgione painted this around 1506, and it still has its original frame. The words on the paper mean with time, so that she appears to warn the viewer that age will come to everyone. Unusually for the period, the signs of age are shown without mockery or idealisation. It is in the Accademia in Venice.""",[
sp(.47,.3,.16,"The face","Wrinkles, thinning brows, parted lips and missing teeth are recorded frankly. Yet the eyes remain alert and direct, so that she seems to be on the point of speaking to whoever stands before her."),
sp(.37,.73,.15,"Scroll","The curling strip bears an Italian phrase meaning with time. It turns a portrait into a lesson about the passing of beauty and the fate that the viewer shares."),
sp(.45,.77,.11,"Pointing hand","She lays her fingers on her own breast as if to say look at me. The gesture joins the written words to her body, which is the evidence for them."),
sp(.75,.45,.18,"White cloth","A cap and a fringed shawl are painted with soft, broad strokes that glow against the black background and frame the warm, weathered tones of the skin.")])

A('Q4110167','en:Evening in Ukraine',"""White cottages on a hillside catch the last pink light of sunset, while trees and the valley below sink into deep shadow.
Arkhip Kuindzhi painted this in 1878 and reworked it in part in 1901. It was first shown with the Itinerants, the Russian society of travelling exhibitions. Kuindzhi was famous for intense effects of light, achieved by setting a few glowing passages against large simple masses of dark. The painting is in the Russian Museum in Saint Petersburg. The quiet village seems to glow.""",[
sp(.47,.55,.14,"Lit cottages","The whitewashed walls under thatched roofs take on a warm, almost luminous colour. They are the brightest point in the lower half and draw the eye at once across the dim ground."),
sp(.25,.14,.2,"Sunset sky","Pink and pale green bands fade upward into blue. The painter graded these tones with great care so that the sky seems to give off its own light."),
sp(.3,.35,.18,"Dark trees","Rounded crowns form solid silhouettes against the sky. With little detail inside them, they act as a foil that makes the glow behind and below appear stronger."),
sp(.45,.82,.24,"Shadowed valley","The foreground is nearly black with traces of red earth and a path. Small figures and shapes are only gradually made out as the eye grows used to the dusk.")])

A('Q4164441','en:The Long Engagement (painting)',"""A young man in clerical black and a young woman in a violet cloak stand close together under a tree in a thick green wood.
Arthur Hughes worked on this from 1854 to 1859, first intending a subject from Shakespeare and calling it Orlando. The title it now bears refers to the custom by which a couple waited, sometimes for years, until the man could afford to marry. A poor curate might wait a very long time. It is in the Birmingham Museums. The detail is astonishingly fine.""",[
sp(.4,.17,.14,"The curate","His eyes are turned upward and his face is pale and worn. He seems to look beyond the present moment, weighed down by the long delay and the lack of means."),
sp(.62,.22,.13,"The fiancée","With fair hair loose and face turned up towards him, she holds his hand in both of hers. Her expression mixes devotion, patience and a trace of anxiety about time passing."),
sp(.2,.35,.17,"Carved name on the trunk","Ivy creeps over letters cut into the bark, the name Amy. The growth that is covering them shows how long ago they were carved and how long the wait has been."),
sp(.5,.85,.22,"Ferns and dog","Leaves, ferns and wild flowers are painted one by one in the Pre-Raphaelite way, and a dog waits patiently at their feet among the greenery.")])

A('Q4197021','en:Gather Ye Rosebuds While Ye May (1909 painting)',"""Two young women in long gowns stoop and pick flowers in a meadow, with tall pines and water behind them.
John William Waterhouse painted this in 1909. It is the second of two pictures that he based on a poem by Robert Herrick, written in the seventeenth century, which urges the young to seize the moment because youth and blossom soon fade. The painting was lost to view for nearly a century before it was located again. It is privately owned. The colours are fresh and soft.""",[
sp(.45,.42,.15,"The girl in pink","Bare shouldered, she bends deeply to reach a bloom while holding others in her dress. The flowing curve of her body is the chief movement of the whole composition."),
sp(.2,.42,.14,"The girl in blue","With red hair tied up, she holds a gathering of roses close and leans down beside her companion. Together they make a quiet, absorbed pair."),
sp(.5,.82,.22,"Meadow flowers","Small blossoms are scattered through the grass. They are the rosebuds of the title, lovely and short lived, and give the poem's advice a visible form."),
sp(.82,.18,.15,"Distant figure","Far back among the pines another woman walks alone. She has been placed where the eye finds her late, a small echo of the two in front.")])

A('Q4410569',"en:Nero's Torches","""On the steps of a palace a crowd of richly dressed Romans watches as figures wrapped and bound to tall posts are about to be set on fire.
Henryk Siemiradzki finished this enormous canvas in 1876. It shows the persecution of the early Christians, whom Nero blamed for the great fire of Rome. The painter gave the picture to the city of Kraków, and it became the founding work of the National Museum there. The scale of the scene and the wealth of detail are overwhelming.""",[
sp(.82,.5,.14,"The victims","Raised on poles and swathed in cloth and garlands, the condemned face death quietly. Their stillness stands against the chatter and luxury of the spectators across from them."),
sp(.45,.25,.14,"Imperial litter","The emperor is borne aloft in a gilded conveyance among attendants. He is small in the whole scene, yet he is the cause of everything that is about to happen."),
sp(.2,.65,.2,"Revellers","Men and women lounge and drink on the steps in bright garments, some curious and some indifferent. Their pleasure makes the cruelty seem all the more shocking."),
sp(.2,.2,.18,"Palace architecture","White marble columns, reliefs and stairs are painted in careful detail, the product of study in Italy and a setting of great splendour. It rises in tiers behind the crowd.")])

A('Q6025684','fr:Garçon avec un chien',"""A smiling boy in worn clothes, holding a basket with a jug in it, looks down playfully at a dog beside him.
Bartolomé Esteban Murillo painted this around 1655 to 1660 in Seville. He made a number of pictures of poor children at play or at ease, shown with warmth and humour, which were especially popular with foreign collectors. The soft light and relaxed brushwork are typical of his manner. It is in the Hermitage. The mood is cheerful and natural, without any sentimental appeal.""",[
sp(.4,.22,.17,"Laughing face","With eyes lowered and a broad, easy grin, the boy seems to be teasing the animal. Painters had rarely given such unforced good humour to a child of the streets."),
sp(.82,.62,.16,"Basket and jug","He carries a woven basket with an earthen vessel, as if sent on an errand. Its rough textures are painted with as much care as the face itself."),
sp(.12,.85,.14,"The dog","Only the head and part of the body appear at the lower corner, looking up eagerly. The boy's hand and gaze are turned in its direction."),
sp(.45,.55,.2,"Worn clothing","A brown leather jerkin, white shirt and patched sleeves show poverty plainly but without misery, in warm earthy colours against a pale sky. It hangs loosely on him.")])

A('Q6980131','en:Nativity at Night',"""The newborn child lies glowing in a manger and lights the faces of his mother and a group of small angels in a dark stable.
Geertgen tot Sint Jans painted this small oak panel around 1490; it has since been cut down on all sides. Saint Bridget of Sweden had described in a vision how the light of the infant outshone every earthly flame, and the painter follows that idea. It is one of the earliest convincing night scenes. It is in the National Gallery, London. The effect is hushed and intimate.""",[
sp(.48,.77,.13,"The shining child","Tiny and naked on a bed of straw in a stone trough, the infant is himself the source of light. Everything else is visible only by the glow that comes from him."),
sp(.62,.38,.14,"Mary","Her face and hands are smooth and simply shaped by the light from below. She bends in quiet adoration, hands together, in complete stillness."),
sp(.14,.7,.14,"Adoring angels","A cluster of small angels crowd close with bright faces and raised hands, their curiosity and wonder painted with childlike directness. Their wings are barely visible."),
sp(.38,.13,.13,"Angel and shepherds","Through the opening, on a dark hill, an angel appears in a burst of light to shepherds round their fire, a second source of radiance in the night.")])

A('Q9068409','en:Portrait of Procurator Jacopo Soranzo',"""An old man with a white beard sits wrapped in a heavy red velvet robe and black cap, looking out from a dim setting.
Tintoretto painted this around 1550. Jacopo Soranzo was a procurator of Saint Mark's, one of the highest offices in the Venetian state, and the painter's success with such officials helped to make his name. A larger portrait of Soranzo with his family also survives in parts. This canvas is in the Accademia in Venice. The mood is grave and dignified. The pose is formal.""",[
sp(.5,.3,.15,"The old face","Deep set eyes, a lined brow and a full white beard give an impression of long experience. The head is the clearest and most finely observed part of the picture."),
sp(.45,.65,.24,"Crimson velvet","The robe of office falls in wide folds with rapid highlights along their ridges. This quick, confident handling of rich cloth is typical of the painter."),
sp(.55,.85,.17,"Hands","His hands rest heavily in front of him, pale against the dark red. They are sketched with a few strokes and suggest age and repose."),
sp(.45,.04,.14,"Inscription","Lettering along the top names the sitter and his dignity, fixing his identity and office for those who came after. They are very thin.")])

A('Q9281692','en:Adam and Eve (Tintoretto)',"""A nude man seen from behind sits on a stone bank while a woman beside him leans against a tree and holds out a fruit.
Tintoretto painted this around 1550 to 1553 as part of a series on Genesis for a Venetian brotherhood. The story is the temptation from the third chapter of that book. The two bodies form opposing diagonals, one in shadow and one in light, against a lush landscape. The painting is in the Accademia in Venice. The contrast is striking and dramatic.""",[
sp(.47,.34,.12,"The offered fruit","Eve holds the fruit towards Adam in an easy, natural gesture. This is the pivot of the picture and of the story, the moment before the choice is made."),
sp(.2,.6,.19,"Adam","His strong back is turned to us as he draws away a little on his seat. The twisting pose shows the painter's study of powerful anatomy."),
sp(.65,.55,.2,"Eve","Stretched in full light with one arm round the trunk, she forms a long pale curve that answers the darker figure of her companion."),
sp(.88,.3,.16,"Garden landscape","Foliage, hills and sky in cool tones recede on one side. In the far distance the scene of what follows, the expulsion, is painted very small.")])

A('Q11694421','en:The Good Shepherd (Murillo)',"""A young boy sits among ancient ruins holding a staff, with one hand resting on a sheep beside him.
Bartolomé Esteban Murillo painted this around 1660. The child is Christ shown as the Good Shepherd of the Gospel of John, who knows his sheep and lays down his life for them. The subject was meant to appeal to the affections, and the soft, hazy painting suits it. The canvas is in the Prado. The soft colours and gentle light made such images widely loved. The mood is tender.""",[
sp(.38,.42,.15,"The child's gaze","Large dark eyes look calmly and directly out. The sweetness of the face is joined with a seriousness that sets him apart from an ordinary shepherd boy."),
sp(.65,.48,.16,"The sheep","The animal stands quietly under his hand and turns its head. It stands for the lost sheep of the parable and for those who follow him."),
sp(.5,.8,.2,"Staff and bare feet","He holds a long crook slanting across the lower part, and sits with simple bare feet, emblems of humility and care. It spreads across the foreground."),
sp(.18,.3,.2,"Broken columns","Fragments of classical stonework rise behind him, often understood as the old pagan world giving way before the new faith. They frame him. Grey sky shows behind.")])

A('Q15943274','en:Saint Elizabeth of Portugal (Zurbarán)',"""A crowned woman in gold, blue and red stands against a dark ground, gathering roses in the folds of her skirt and turning towards us.
Francisco de Zurbarán painted this around 1630 to 1635. Elizabeth, daughter of the king of Aragon and queen of Portugal, was known for her generosity. By legend, when she was carrying bread to the poor in secret and was questioned, the loaves were found to be roses. It is in the Prado. The colours glow against the darkness in a striking way.""",[
sp(.53,.18,.14,"The queen","A small crown and a calm, steady look identify a royal saint. Her turn of the head catches us as though she had been stopped on her way."),
sp(.62,.6,.14,"Roses","The flowers in her gathered skirt are the sign of the miracle. They are painted simply and clearly so that the story can be recognised at once."),
sp(.3,.3,.18,"Golden cloak","A great sweep of yellow satin falls from her shoulder, its sharp folds lit from one side against the black background. It trails down behind her."),
sp(.45,.82,.22,"Rich skirts","Layers of blue, red and russet show the fashion of the painter's own time more than that of the queen's, a common practice in his pictures of female saints.")])

A('Q18573172','en:Dancing Fairies (painting)',"""A ribbon of pale, misty forms curls over dark water in a meadow at twilight, under a low moon.
The Swedish painter August Malmström made this in 1866. It takes up the old Nordic idea of elves or fairies who dance in the mist on summer evenings. One of the figures bends to look at her reflection in the water. The painting joins exact landscape with folklore and is one of the best loved works in the Nationalmuseum in Stockholm. The mood is dreamlike and hushed.""",[
sp(.62,.55,.2,"The dancing troop","Half figure and half vapour, the fairies are linked hand in hand in a looping chain. It is hard to say where the mist ends and the dancers begin."),
sp(.26,.42,.09,"Moon","A small bright disc hangs in the hazy sky. Its soft light fills the whole scene with a dim gold colour and lends the dance its enchantment."),
sp(.45,.75,.2,"Still water","The stream mirrors the pale shapes and the sky. The reflection doubles the dancers and adds to the uncertainty between what is solid and what is not."),
sp(.82,.25,.2,"Trees and meadow","Dark, feathery trees and reeds stand along the banks, painted as the real Swedish countryside in which the legend could be imagined. Mist drifts between them.")])

A('Q18600103','en:The Town (Strindberg painting)',"""A vast grey and white sky presses down on a dark sea, with a tiny lit town on the horizon between them.
August Strindberg, better known as a playwright, painted this in 1903. He had no training as a painter and worked only at certain periods of his life, mostly on seascapes with dramatic weather. The paint is laid on thickly and freely, so that sky and water seem almost abstract. It is in the Nationalmuseum in Stockholm. The effect is powerful and very modern.""",[
sp(.45,.71,.08,"The town","A few touches of yellow and white stand for buildings and towers far off. This small gleam is the only sign of human life in the whole picture."),
sp(.5,.3,.3,"Storm clouds","Masses of white, grey and blue black are pushed and scraped across the canvas. Their turbulence has been seen as an expression of the writer's own restless mind."),
sp(.5,.82,.22,"Dark sea","Thick ridges of black and brown paint suggest rough water or rocks near the shore. The surface is as physical as the thing it represents."),
sp(.8,.72,.15,"Horizon","A narrow pale line separates the two great areas of weather and water. It holds the composition together and leads the eye to the distant lights.")])

A('Q20056406','en:The Wrestlers (Etty)',"""Two powerful men, one Black and one white, lock together in a wrestling hold under a strong light.
William Etty painted this around 1840 on millboard. He attended life classes throughout his career and was fascinated by the human body, and here he studies muscle under strain with the warm colour he admired in Venetian painting. Little is certain about the occasion that led to the work. It is in the York Art Gallery. The result is direct, vivid and intensely physical in its effect.""",[
sp(.35,.45,.18,"The crouching wrestler","Bent low with his arms around his opponent's waist, he drives upward with back and legs. The play of light on his skin models every muscle."),
sp(.62,.18,.14,"The standing wrestler","Bearded and frowning with concentration, he grips from above and tries to hold his ground. His face gives the contest its sense of effort."),
sp(.55,.55,.14,"Interlocked arms","Hands and forearms cross at the centre in a knot that is hard to untangle, the point at which the two forces meet and balance."),
sp(.18,.9,.14,"Red cloth","A crumpled crimson drapery lies on the ground at one corner. It adds a sharp accent of colour against the dark green and brown background.")])

A('Q20128133','en:The World Before the Flood',"""A band of richly coloured dancers whirls across an open landscape, while other figures recline at the edges and a storm darkens the distance.
William Etty exhibited this in 1828. It takes its subject from Milton's Paradise Lost, in which Adam is shown visions of the future, among them the carefree pleasures of humanity just before God sends the Flood. The gathering clouds warn of what the revellers do not heed. It is in the Southampton City Art Gallery. The colour is brilliant and the movement lively.""",[
sp(.45,.65,.18,"The dance","Women and men link and leap in a rush of flying drapery. Their abandon is painted with obvious enjoyment, even though the story condemns it."),
sp(.72,.2,.18,"Gathering storm","Deep blue and black clouds mass over the far horizon. They are the first sign of the deluge that is about to end this world."),
sp(.1,.7,.14,"Onlookers","Figures seated and standing at the side watch or drink, forming a frame around the moving centre of the composition. Some turn away. Others lie down."),
sp(.55,.18,.15,"Slender tree","A tall tree with sparse autumn leaves rises behind the dancers. It breaks the line of the sky and lends height to the low frieze of figures.")])

A('Q20668651','en:A Meat Stall with the Holy Family Giving Alms',"""A butcher's stall heaped with joints, sausages, fish and poultry fills the foreground, while small figures pass through the countryside behind.
Pieter Aertsen painted this in 1551. Hidden in the distance is the Holy Family on the flight into Egypt, with the Virgin giving bread to a child. The contrast between the abundance in front and the act of charity behind has been read as a choice between bodily appetite and spiritual food. It is in the North Carolina Museum of Art. The variety of textures is astonishing.""",[
sp(.4,.62,.13,"Ox head","The flayed head with its staring eye confronts the viewer directly. Such frank realism in a large painting was very new and set a pattern for later still life."),
sp(.17,.35,.18,"Hanging carcass","Great sides of meat and ropes of sausages hang from the frame of the stall, painted with close attention to fat, sinew and skin."),
sp(.37,.35,.11,"Holy Family","Far off, a woman on a donkey reaches down to give alms. The sacred event is so small that a hurried viewer may miss it altogether."),
sp(.87,.08,.1,"Painted notice","A board nailed up at the corner advertises land for sale, a piece of everyday business that belongs to the busy modern world of the market.")])

A('Q18749374','en:Sappho and Alcaeus',"""On a curved marble bench by the sea, a woman leans on a stand and listens intently to a man who plays the lyre.
Lawrence Alma-Tadema painted this on panel in 1881. It imagines a performance on the island of Lesbos around the late seventh century before Christ, with the poet Alcaeus playing and Sappho among her companions. The marble, carved with names, and the brilliant sea show the painter's skill with surfaces. It is in the Walters Art Museum in Baltimore. The mood is calm, attentive and full of light.""",[
sp(.31,.45,.12,"Sappho","Chin resting on her hands, she gives the music her whole attention. The laurel wreath on the stand before her marks the world of poetry. She wears a soft flowing gown."),
sp(.77,.55,.14,"Alcaeus","Seated in a chair with his instrument, the visiting poet bends over the strings as he performs for his small audience. His robe is pale."),
sp(.55,.6,.18,"Marble seats","The curving tiers are painted with their veins, stains and inscriptions. Such convincing stone was what made the artist famous. They rise behind the listeners."),
sp(.68,.25,.2,"Sea and pines","A band of deep blue water and dark twisted branches lies beyond the white terrace and gives the scene its Mediterranean light. Small boats of light seem far away.")])

A('Q19573080','it:Motra Tone',"""A woman in white traditional dress, with a veil over her head, looks to one side and raises her fingers to her lips.
Kolë Idromeno painted this in 1883. The sitter is usually identified as the painter's elder sister, and the picture is often called the Albanian Mona Lisa. It is regarded as one of the most important works of Albanian painting. The careful rendering of costume and jewellery sets the figure firmly in the life of Shkodër. It is in the National Art Gallery in Tirana.""",[
sp(.53,.33,.15,"Sidelong glance","Her dark eyes turn away from the viewer with a thoughtful, slightly guarded look. This reserve is what has invited the comparison with Leonardo's famous portrait."),
sp(.55,.4,.1,"Fingers at the lips","The delicate gesture touches the edge of her veil and mouth. It suggests modesty, hesitation or a secret, without settling which. Her ringed hand is finely drawn."),
sp(.47,.62,.14,"Jewellery and embroidery","Rows of ornaments and stitched patterns cover the front of her dress, painted closely as a record of regional costume. The metal catches small points of light."),
sp(.62,.12,.18,"White veil","The pale fabric falls from the head over the shoulders in soft folds and frames the face against the dark ground. Its edge is drawn across her chin.")])

A('Q19574577','en:The Conversion of Mary Magdalene (Veronese)',"""A richly dressed woman sinks to her knees before Christ on a crowded temple porch, while onlookers lean in from both sides.
Paolo Veronese painted this around 1545 to 1548, when he was still in his teens. It was probably commissioned by a nobleman for a chapel. The precise subject has been debated, but it is generally seen as the moment when Mary Magdalene turns from her former life. The painting is in the National Gallery, London. The colours are bright and the gestures dramatic and expressive.""",[
sp(.48,.55,.13,"Mary Magdalene","Swooning forward with her hand at her breast, she is supported by a woman behind. Her pose expresses the force of a sudden change of heart."),
sp(.36,.3,.13,"Christ","In rose and blue he stands slightly above her and looks down calmly, the still point to which the whole crowd's movement responds. He gestures gently."),
sp(.82,.35,.18,"Onlookers","Bearded men and attendants bend, whisper and point. Their reactions range from surprise to doubt and fill one side with motion. Their robes are richly coloured."),
sp(.1,.2,.18,"Columns","Pale pillars rise behind the figures, giving a grand architectural setting of the kind the painter would later make his speciality. Their pale shafts contrast with the bright clothes.")])

A('Q24011','en:Portrait of Mademoiselle Rivière',"""A young girl in a white muslin dress, with long pale gloves and a fur boa, stands before a river landscape under a clear sky.
Jean-Auguste-Dominique Ingres painted this in 1806, the third of three portraits of the Rivière family made that year. Caroline's father was an official of the imperial court. She died the following year, still very young. The smooth, pure outlines were criticised at first and are now much admired. It is in the Louvre. The calm pose and cool clear colours give her great presence.""",[
sp(.48,.2,.15,"The face","A perfect oval with large dark eyes and sleek parted hair is drawn with extraordinary clarity. She looks out quietly, with a gravity beyond her years."),
sp(.5,.68,.18,"Gloves","The long yellow kid gloves wrinkle along her arms. Their warm colour is one of the few strong notes in a picture built on white and pale blue."),
sp(.45,.85,.22,"Fur boa","The soft white fur winds round her arms and hangs down, its texture set against the fine pleats of the muslin. It forms a long sweeping curve."),
sp(.22,.5,.18,"River view","A calm stretch of water, a village and a church lie behind, painted in cool light and placed low so that she stands against the sky.")])

A('Q580853','en:Madonna and Child with an Angel (Botticelli)',"""The Virgin supports the Child, who reaches up towards her, while a young angel helps to hold him from below, under a painted arch.
Sandro Botticelli painted this around 1465 to 1467, when he was about twenty. It is one of his earliest known works and shows how close he still was to his master Filippo Lippi, whose designs it follows. The panel belongs to the Hospital of the Innocents, the foundling home in Florence. The colours are soft and the outlines graceful and clear throughout.""",[
sp(.45,.25,.15,"The Virgin","In profile with lowered eyes and a fine veil, she has the delicate, pensive beauty that the young painter learned in Lippi's workshop. A thin halo marks her."),
sp(.62,.4,.14,"The Child","Twisting upward with arms outstretched, the infant seeks his mother. The lively movement gives warmth to a formal devotional subject. His round body is solidly shaded."),
sp(.75,.72,.14,"Angel","A youthful attendant looks up as he takes the child's weight, turning slightly towards the viewer's space. The angel's hair falls in soft curls."),
sp(.45,.12,.25,"Arched niche","A curved frame and blue sky behind the group recall sculpted reliefs and set the figures forward in shallow depth. The frame is painted to look carved.")])

A('Q688870','en:Adoration of the Trinity',"""Above a wide landscape, God the Father holds the crucified Christ, with the dove over them, and great ranks of saints and faithful adore them among the clouds.
Albrecht Dürer painted this in 1511 for Matthäus Landauer, a rich merchant of Nuremberg, for the chapel of an almshouse he had founded. The donor appears among the worshippers, and the painter stands alone on the earth below. It is in the Kunsthistorisches Museum in Vienna. Its brilliant colour and ordered crowds make it one of his grandest works.""",[
sp(.5,.25,.13,"The Trinity","The Father, crowned and robed, supports the cross, while the dove of the Holy Spirit hovers in light above. All the circles of figures turn towards them."),
sp(.5,.75,.24,"The company of the faithful","Popes, emperors, knights and ordinary people kneel together on the clouds, each face and costume drawn with great exactness. Their robes glow in red and gold."),
sp(.86,.9,.09,"The painter","A tiny figure beside a large tablet with an inscription is Dürer himself, proudly signing from the earthly landscape. He wears a long fur trimmed coat."),
sp(.5,.95,.22,"Landscape below","A lake with shores and distant hills stretches under the heavenly assembly, reminding us of the world from which the worshippers have come. It is painted with great delicacy.")])

A('Q941416','en:Jupiter and Thetis',"""A huge enthroned god faces the viewer with a sceptre in his hand, while a slender woman kneels against his side and reaches up to touch his chin.
Jean-Auguste-Dominique Ingres painted this in 1811. The subject comes from Homer's Iliad: the sea nymph Thetis begs Jupiter to favour the Trojans so that her son Achilles may be honoured. The painter contrasts massive male power with flowing female grace. It is in the Musée Granet in Aix-en-Provence. The smooth paint and clear outlines give the scene a strange stillness.""",[
sp(.55,.25,.15,"Jupiter","Broad chested and impassive, he stares straight ahead like an ancient cult statue. Nothing shows whether he will grant the plea made to him."),
sp(.3,.65,.18,"Thetis","Her long neck, arched back and curving arm bend in ways that depart from strict anatomy, in order to make one continuous pleading line."),
sp(.38,.38,.09,"Hand at his chin","The fingers touching the beard are the ancient gesture of supplication described by the poet, small but placed where the eye must go. Her arm is raised."),
sp(.82,.55,.12,"Eagle","The god's bird perches at the side of the throne among the clouds, his attribute and a silent witness to the request. Its dark plumage stands out.")])

A('Q949323','en:Portrait of Fray Hortensio Félix Paravicino',"""A friar in a white habit and black cloak sits in a chair and looks keenly out, holding books on his knee.
El Greco painted this in 1609. Hortensio Félix Paravicino was a member of the Trinitarian order, a celebrated preacher and poet and a close friend of the artist, who wrote verses in praise of him. The quick brushwork and nervous elegance give a strong sense of a living intelligence. The portrait is in Boston. The restricted colours make the face stand out with great force.""",[
sp(.5,.22,.14,"Keen face","Dark eyes, thin beard and slightly raised brows give an alert, restless expression, that of a man about to take up an argument. His short hair is very dark."),
sp(.82,.65,.13,"Books","A large volume with a smaller one rests under his hand, his fingers marking a place. They declare him a scholar and writer. They have warm brown covers."),
sp(.45,.72,.2,"White habit","The order's robe with its red and blue cross is painted in broad, rapid strokes that leave the movement of the brush visible. The cross is sewn on the chest."),
sp(.3,.45,.2,"Black cloak","A great dark shape falls from his shoulders and sets off the pale face and habit with stark contrast. It merges with the chair behind.")])

A('Q1114913','en:Adoration of the Shepherds (El Greco, Madrid)',"""Shepherds and the Holy Family gather round a newborn child whose light flickers across their tall figures, while angels swirl overhead.
El Greco painted this between about 1612 and 1614, at the very end of his life, to hang above his own tomb in a convent church in Toledo. The elongated bodies, flickering colour and unreal space show his late style at its most intense. It is now in the Prado. The restless brushwork makes the whole scene seem to flicker with light from within.""",[
sp(.38,.55,.13,"The child","The small body on a white cloth is the source of the light that models every face around it, as though the figures were standing round a flame."),
sp(.48,.85,.18,"Kneeling shepherd","An old man on his knees, often thought to represent the painter himself, joins his hands in worship nearest to the viewer. His bare legs catch the glow."),
sp(.45,.14,.2,"Angels","Winged figures tumble and turn above, holding a banner with words of praise, their forms as restless as flames. Their wings flash with cold light."),
sp(.75,.45,.16,"Standing shepherd","A tall figure in yellow and blue raises his hands in wonder, his stretched proportions adding to the upward movement of the canvas. He leans in towards the child.")])

A('Q1115514','en:The Story of Lucretia (Botticelli)',"""In a square surrounded by classical buildings, armed men crowd around the body of a woman laid out below a tall column, with other scenes at either side.
Sandro Botticelli painted this around 1500 on a wide panel meant to decorate a room. It tells the Roman story of Lucretia, violated by the king's son, who took her own life; the uprising that followed drove out the kings and founded the republic. It is in Isabella Stewart Gardner's museum in Boston. The colours are bright and every figure is drawn with great clarity.""",[
sp(.5,.75,.14,"The body and the oath","Lucretia lies on a bier while Brutus above her calls the soldiers to revolt. Their raised swords turn private grief into a public rising."),
sp(.08,.55,.11,"The threat","Under a doorway at one side, Tarquin, sword in hand, confronts Lucretia. This is the beginning of the story, placed apart from its outcome."),
sp(.9,.55,.11,"The collapse","At the other side her family supports her as she sinks after the fatal blow, the middle episode of the tale. Men in armour hurry towards her."),
sp(.5,.2,.14,"Triumphal architecture","An arch, a column with a statue and carved friezes of ancient heroes frame the action and comment on courage and liberty. Each is painted to look like gilded or carved stone.")])

A('Q1232131','en:The Beaneater',"""A labourer in a straw hat pauses with a spoonful of beans halfway to his mouth and looks up, as if interrupted at his meal.
Annibale Carracci painted this in the 1580s, probably around 1583 to 1584, in Bologna. At a time when elegant and artificial styles were in favour, he painted an ordinary man eating, with direct observation and vigorous brushwork. It is one of the landmarks of Italian genre painting. It hangs in the Palazzo Colonna in Rome. The homely subject is treated with complete seriousness.""",[
sp(.45,.27,.17,"Startled look","His eyes turn to the viewer and his mouth is open for the spoon. The instant is caught so sharply that we seem to have walked in on him."),
sp(.45,.68,.13,"Bowl of beans","A plain dish of pale beans sits in the middle of the table. The humble food is painted thickly and with real appetite. A spoon rises from it."),
sp(.85,.75,.16,"Jug and glass","A ceramic pitcher and a glass partly filled with wine catch the light, a small still life of great freshness. The glass is thin and clear."),
sp(.2,.85,.18,"Bread and onions","Rolls, spring onions and a pie lie within reach on the white cloth. The other hand keeps a firm hold on a piece of bread.")])

A('Q1698794','en:Saint John Altarpiece (van der Weyden)',"""Three painted stone arches frame scenes from the life of John the Baptist: his naming, his baptism of Christ and his beheading.
Rogier van der Weyden painted this triptych on oak around 1455. Each arch is carved with small grey scenes that add to the story, so that the panels resemble the portals of a church. Deep views open behind the main figures. The altarpiece is in the Gemäldegalerie in Berlin. The colours are clear and bright, and every detail is sharply observed throughout. The design is orderly.""",[
sp(.14,.7,.14,"The naming","The Virgin holds the newborn John before his father Zacharias, who has been struck dumb and writes the child's name. A red canopied bed stands behind them."),
sp(.5,.55,.13,"Baptism of Christ","Christ stands in the Jordan while John pours water and an angel holds his garment. God the Father appears above in red. The river winds far into the distance."),
sp(.86,.72,.13,"The beheading","The executioner places the severed head on a dish held by Salome, who turns her face away from it. A banquet is visible in the room beyond."),
sp(.5,.14,.15,"Sculpted archway","Figures and little reliefs in imitation stone run round each opening, linking the three events with other episodes. They are painted to resemble carved stone.")])

A('Q1747282','en:Fight with Cudgels',"""Two men, sunk to their knees in the ground, swing heavy sticks at each other under a wide, cloudy sky.
Francisco Goya painted this around 1820 to 1823 on a wall of his country house, one of the Black Paintings, to which he gave no titles. Neither fighter can retreat. The picture has often been seen as an image of civil strife in Spain. It was later moved to canvas and is in the Prado. The mood is bleak and harsh, with no spectators to intervene.""",[
sp(.17,.38,.14,"One fighter","With arm raised to shield his face and club swung back, he braces for the next blow. Blood can be seen on his head."),
sp(.42,.4,.14,"The other","He twists to deliver his stroke, his face half hidden. Neither man is shown as right or wrong, only as locked in the struggle."),
sp(.3,.7,.2,"Buried legs","The lower legs vanish into the earth, so that flight is impossible. X-ray study has raised questions about how much this comes from later damage."),
sp(.75,.55,.2,"Open hills","A broad, calm landscape with a reddish hill stretches away, utterly indifferent to the violence in front of it. Clouds move overhead in blue and ochre.")])

A('Q2254945','en:The Loves of Paris and Helen',"""A young man seated with a lyre draws a woman in pale drapery towards him, in a chamber hung with blue curtains.
Jacques-Louis David painted this in 1788 for the Count of Artois, brother of the king. It shows Paris, prince of Troy, and Helen, whose elopement began the Trojan War. The refined, sensual mood differs from the painter's severe patriotic subjects of the same years. It is in the Louvre. The colours are delicate, and the finish is smooth and very precise throughout. The mood is quiet.""",[
sp(.48,.45,.12,"Helen","With head lowered and eyes down, she leans against him, yet seems thoughtful and hesitant, as if aware of what will follow. Her long robe falls to the floor."),
sp(.6,.58,.14,"Paris","Nude but for sandals and a red cap, he turns up his face to her and pauses in his playing. His fair curls fall beneath the cap."),
sp(.7,.6,.08,"The lyre","The instrument marks him as a lover of music and ease, more at home in the bedchamber than on the battlefield. He rests it beside his knee."),
sp(.75,.25,.2,"Caryatid gallery","Behind the curtain, columns carved as women support a balcony, a setting based on study of ancient and Renaissance architecture. The soft light flattens them into a calm backdrop.")])

A('Q2604155','en:Lamentation of Christ (van der Weyden)',"""The dead Christ is held upright before the dark mouth of a rock tomb, his arms spread by his mother and Saint John, while the Magdalene kneels in front.
Rogier van der Weyden painted this around 1460 to 1463. The body is supported from behind by the men who bury it. The arrangement, with arms held out, recalls the Crucifixion, and seems to owe something to Italian models seen on the painter's journey south. It is in the Uffizi. The sharp detail and calm arrangement invite long, prayerful looking.""",[
sp(.53,.45,.14,"Christ","Presented frontally to the worshipper with the wounds visible, the pale body seems almost to stand, offered for contemplation. A white cloth winds about the hips."),
sp(.22,.45,.12,"The Virgin","In a white head cloth and dark mantle, she takes her son's hand and bends to it with restrained, intense grief. Her tears are painted with care."),
sp(.75,.5,.13,"Saint John","Robed in red, he holds the other arm and bows his head, balancing the figure of Mary across the body. His face is lined with sorrow."),
sp(.38,.78,.14,"Mary Magdalene","Kneeling with her back half turned and arms open, she leads the viewer's eye into the scene from the foreground. A small jar stands on the ground nearby.")])

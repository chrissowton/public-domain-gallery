N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def add(i,about,*spots):
    N['MET%d'%i]=dict(src=[["The Metropolitan Museum of Art: object %d"%i,"https://www.metmuseum.org/art/collection/search/%d"%i]],about=about,spots=list(spots))

add(453274,"This page of calligraphy is dated to 1664 or 1665. Swooping curves and loops of white ink, enriched with blue dots, stand out against rich brown paper with such beauty that the words, which are hard to decipher, can seem almost secondary.\nThe somewhat larger first line acknowledges benefits and kindnesses received from someone, and smaller lines follow below. The writer overlaps and stretches the letters so that the text becomes a rhythmic design, meant to be admired as much as read.",
sp(.5,.3,.35,"Enlarged first line","The opening line is written larger than the rest, with long sweeping strokes. It carries the acknowledgement of kindnesses received and sets the graceful tone of the whole page."),
sp(.5,.62,.3,"Smaller lines","Below, the writing grows small and dense, stacking in gentle curves. The change of scale creates a sense of depth and rewards the reader who brings the page close."),
sp(.3,.33,.08,"Blue dots","Touches of blue are placed among the white letters. Some mark the points that distinguish one letter from another, while also adding colour to a restrained and elegant harmony."),
sp(.85,.85,.15,"Brown paper","The warm, mottled ground is itself carefully prepared. Its deep tone gives the white ink unusual brilliance, reversing the familiar arrangement of dark writing on a pale sheet."))

add(454362,"This lavishly illuminated binding and opening belong to a copy of the Language of the Birds, the mystical poem of Farid al-Din Attar, written by the celebrated calligrapher Sultan Ali al-Mashhadi and adorned around 1600.\nThe manuscript's frontispiece contains the first lines of prayer within panels that give the title and the author's name. Here the richly decorated cover and its flap show the same taste for interlaced medallions, flowers and borders worked in gold, orange and deep blue.",
sp(.78,.5,.18,"Central field","Interlocking medallions in orange, blue and gold fill the middle of the cover. Their mirrored arrangement gives a calm order to an extremely busy surface of tiny flowers."),
sp(.78,.1,.18,"Borders","Several bands of different widths frame the central field. Each has its own repeating pattern, so that the eye moves inward step by step toward the heart of the design."),
sp(.16,.5,.15,"Pointed flap","The shaped flap folds over the edges of the pages when the book is closed. It protected the leaves and was decorated as carefully as the covers themselves."),
sp(.4,.6,.15,"Blank leaf","A plain sheet of polished paper lies between the decorated parts. Its quiet surface offers a moment of rest before the splendour of the illuminated pages inside."))

add(454429,"Sita Ram, to whom this view is attributed, was hired to record the travels of Francis Rawdon, governor general of Bengal between 1814 and 1821. It shows the palace complex of Sang-i Dalan at Motijhil, which the party visited in 1817.\nThe artist worked in the picturesque manner then admired by the British, choosing to show the site with a ruined gateway, a domed mosque, grazing animals and elephants beneath a broad, cloudy sky, rendered in soft washes.",
sp(.76,.6,.15,"Ruined gateway","A great arch crowned with plants rises on one side. Its broken masonry was just the sort of romantic feature that travellers in the picturesque taste liked to record."),
sp(.2,.6,.13,"Domed mosque","A pale building with rounded domes stands across the open ground. Its delicate outline provides a calm counterweight to the dark, weathered mass of the arch."),
sp(.88,.88,.09,"Elephants","An elephant walks at the lower edge, and others appear farther off. These animals carried the baggage and people of official journeys across the countryside."),
sp(.5,.18,.3,"Cloudy sky","Soft clouds in grey and cream take up much of the sheet. Painted in thin washes, they create the hazy, moist atmosphere of the river plains of Bengal."))

add(454608,"This prayer book contains two chapters of the Qur'an, Surat al-Yasin and Surat al-Fath, copied in 1719 to 1720 by Ahmad Nairizi, the celebrated master of a revived naskh script, with illumination attributed to Muhammad Hadi.\nIt reflects the fusion of Indian and Iranian styles of manuscript decoration in the eighteenth century. The open pages mirror one another, with lobed medallions of text set on golden flowers within fine ruled borders and margins.",
sp(.27,.5,.11,"Text medallion","Lines of prayer are written within a lobed shape at the centre of the page. The clear, rounded script of Nairizi was widely admired and imitated long after."),
sp(.73,.5,.11,"Facing medallion","The opposite page repeats the form exactly, so that the two sides answer one another. This symmetry gives the opening a sense of balance and solemnity."),
sp(.27,.28,.06,"Small cartouches","Little shaped panels above and below carry words in red. They act like pendants to the central medallion and lead the eye along a vertical axis."),
sp(.86,.82,.14,"Golden flowers","Blossoms and leaves drawn in gold cover the pale ground around the writing. They glimmer as the page is turned, without competing with the sacred text."))

add(454718,"This study of about 1804 most likely shows a Bengal tongue sole, a flat fish named for its unusual shape. The artist has drawn the same creature twice, from above and from below, on paper in pencil and watercolour with traces of gilding.\nThe mottled, scaly surface is described with great care. Studies like this were made in India for people who wished to record the animals and plants of the region with scientific accuracy.",
sp(.5,.24,.3,"Upper side","The dark side of the fish is covered in tiny, closely drawn scales. A flat fish of this kind rests on the riverbed with this coloured side turned upward."),
sp(.5,.72,.3,"Under side","The lower view is much paler, a soft silvery grey. Setting the two views one above the other allows an easy comparison of colour and form."),
sp(.16,.24,.07,"Head and mouth","At the rounded end are the small mouth and features of the head. Their odd placing is typical of flat fish and was recorded with patient exactness."),
sp(.85,.72,.09,"Tapering tail","The body narrows to a fine point fringed by a continuous fin. Delicate parallel strokes render each ray, showing the skill of a trained miniature painter."))

add(455041,"This splendid page comes from a manuscript of the Persian poet Nizami's five poems, commissioned by the Timurid prince Baisunghur of Herat, one of the greatest book lovers of his age. The copy was written in 1431 to 1432 by Jafar Baisunghuri.\nIt shows the young Laila and Majnun at school, where their love began. A tall mosque building with a golden dome, minaret and tiled walls encloses the class in a jewelled setting.",
sp(.67,.75,.14,"The schoolroom","Pupils sit with books and tablets around their teacher on patterned floors. Among them are the two children whose attachment would become one of the most famous love stories."),
sp(.68,.15,.12,"Golden dome","A rounded dome of gold rises above the building. It breaks through the top of the composition and gives the page a splendid and sacred character."),
sp(.3,.2,.1,"Minaret","A slender tower covered in blue tilework stands to one side. Its height balances the dome and frames the large area of plain gold paper."),
sp(.17,.82,.1,"Doorway","A small figure stands at a second entrance beside an orange wall. Such a detail suggests the everyday coming and going around the school."))

add(455064,"This panel formed part of the lining of a tent. It was decorated in the early eighteenth century with kalamkari, a traditional technique of dyeing and painting cloth, associated with the city of Burhanpur, which became a centre for such textiles.\nThe designs of Burhanpur show the strong influence of nearby Mughal taste, favouring flowers within cusped frames. A great rosette of concentric rings is surrounded by smaller discs on a deep red ground, above a floral border.",
sp(.47,.42,.12,"Central rosette","Rings of flowers spread from a single blossom at the middle. Seen overhead inside a tent, such a design would have felt like a blooming canopy."),
sp(.47,.42,.4,"Great medallion","A wide circle filled with scrolling stems dominates the panel. The flowers are drawn individually, showing the patience needed for the many stages of resisting and dyeing."),
sp(.84,.1,.12,"Corner discs","Partial circles appear at the corners and edges. They imply that the pattern continued on neighbouring panels joined together to form a large and sumptuous interior."),
sp(.5,.93,.35,"Floral border","A band of upright flowering plants runs along the base. It provides a firm lower edge and recalls the garden borders loved in Mughal art."))

add(455249,"This is an elaborate example of the most common type of Safavid bookbinding, made around 1600 for a copy of the Language of the Birds by Farid al-Din Attar. It follows the style of the earlier Timurid period.\nA central medallion, corner quadrants and a border of panels make up the design. The pattern of the field was created by stamping moulds into the surface of a cover made of leather and paper, then gilding it.",
sp(.5,.48,.18,"Central medallion","A large lobed shape filled with scrolling ornament sits at the heart of the cover. Its crisp edges show how precisely the mould was pressed into the material."),
sp(.3,.22,.12,"Corner quadrant","A quarter of a similar shape fills each corner. Together the four suggest that the same pattern continues endlessly beyond the frame of the book."),
sp(.12,.5,.1,"Border panels","A series of shaped compartments runs around the edge. Alternating long and short forms give a steady rhythm that contains the richness of the centre."),
sp(.62,.68,.16,"Gilded ground","Gold covers the stamped surface and picks out every raised leaf and tendril. Even after long use the cover still catches and returns the light."))

add(466190,"Illuminated Beatus manuscripts bring to life a vision of the end of the world, as recorded in the Book of Revelation and interpreted by Beatus of Liébana, an eighth-century monk of northern Spain. This leaf was painted around 1180.\nThe Lamb stands at the foot of a great golden cross, flanked by two angels. From the arms of the cross hang the letters alpha and omega, the beginning and the end. Flat fields of blue and green set off the figures.",
sp(.49,.3,.15,"Golden cross","A tall cross fills the upper field of deep blue. It is shown as a jewelled sign of victory rather than an instrument of suffering."),
sp(.49,.4,.14,"Alpha and omega","The first and last Greek letters hang from the arms. They proclaim that the whole of time, from start to finish, is held in the divine presence."),
sp(.48,.8,.09,"Lamb","A small woolly lamb with a halo stands at the base. In the Apocalypse it is the central image of Christ, sacrificed and triumphant."),
sp(.75,.67,.11,"Angel","A winged figure in flowing robes turns toward the centre with a gesture of reverence. The firm outlines and patterned folds are typical of Romanesque painting in Spain."))

add(466202,"This leaf comes from a Beatus manuscript, a richly illustrated commentary on the Book of Revelation filtered through the writing of an eighth-century monk of northern Spain. It was made around 1180.\nIt shows angels holding back the four winds while another ascends from the rising sun, bearing the seal of God. A broad blue band encircles the earth, where a tree and ranks of the faithful stand, and columns of Latin text run above.",
sp(.53,.33,.07,"Rising sun","A red and gold disc breaks the top of the blue ring. From it comes the angel who orders the others to do no harm until the faithful are marked."),
sp(.45,.57,.2,"Tree and crowd","Rows of figures gather around a spreading tree at the centre. They represent the people under divine protection, set safely apart from the coming destruction."),
sp(.22,.72,.1,"Angel of the winds","At the corners angels restrain heads or forms that stand for the winds. Their firm grip expresses the pause before the next events of the vision."),
sp(.35,.15,.25,"Latin text","Two columns of script with red headings explain the passage. Readers moved between word and image, meditating on the meaning of each scene."))

add(468539,"Placing the four authors of the Gospels in a row at the start of a Gospel book is an early Christian tradition that survived in some parts of Armenia into the medieval period. This leaf dates from between 1290 and 1330.\nThe evangelists stand frontally within a patterned frame. Their colourful, boldly decorated garments may reflect the dress of Armenian clergy of the time, and the clear outlines and flat shapes give the figures a direct presence.",
sp(.4,.45,.12,"Patterned robe","One evangelist wears a garment covered with circles and ornament. Such lively patterns are a delight of this style and help to tell the four figures apart."),
sp(.75,.3,.09,"Halo","Large discs ring the heads of the standing figures. Each is coloured or decorated differently, marking the holiness of the writers while adding variety to the row."),
sp(.22,.35,.11,"Smaller scene","At one side smaller figures sit and stand near a raised seat. Their reduced scale sets them apart from the tall evangelists who dominate the page."),
sp(.5,.86,.35,"Decorated frame","A band of interlocking shapes encloses the whole group. Leafy sprigs at the corners turn the page into a ceremonial entrance to the text that follows."))

add(469047,"This leaf comes from a gradual, a book of chants for the Mass, and was illuminated by Mariano del Buono in Florence in the second half of the fifteenth century. The large letter T holds a scene of the dedication of a church.\nThe chant proclaims that this place is awesome, the house of God and gate of heaven. Rich red vestments suggest solemn ceremony, while the painter added charming figures who whisper and peek.",
sp(.32,.63,.13,"Historiated initial","The great letter frames a small painting with clergy and onlookers in architecture. It marks the start of the chant and helps singers to find the feast."),
sp(.5,.15,.3,"Musical notes","Square black notes are set on red staves across the page. The writing is large so that several singers could read from one book at once."),
sp(.09,.5,.08,"Floral border","A trail of leaves, blossoms and golden dots runs down the margin. Florentine illuminators were famous for borders of this bright and graceful kind."),
sp(.45,.92,.25,"Words of the chant","The Latin text runs in large letters below the music. Its opening praises the sacred character of the building that has just been consecrated."))

add(469892,"This panel comes from an altarpiece devoted to the life of Saint Clare, made around 1360 for a convent of the Poor Clares in either Nuremberg or Bamberg. Her order was founded in 1212 with the help of Saint Francis of Assisi, shown at one side.\nThe bishop offers Clare a palm branch at the altar. The figures stand out against a delicately tooled gold ground, and their animated gestures and bright colours tell the story clearly.",
sp(.43,.2,.1,"Bishop","Wearing a tall mitre and a red vestment, the bishop turns from the altar. His gesture of giving a palm singled Clare out before she left the world."),
sp(.8,.55,.1,"Saint Clare","A young woman with a crown and halo kneels and reaches for the branch. Her rich gown will soon be exchanged for the plain habit of her order."),
sp(.13,.3,.11,"Saint Francis","The holy man with a shaven crown stands behind the altar. His presence reminds the nuns that their founder took up the life of poverty under his guidance."),
sp(.7,.12,.25,"Tooled gold","Fine leafy patterns are punched and incised into the background. The shining surface lifts the scene out of ordinary space and into a holy one."))

add(471869,"The Book of Revelation was believed in medieval Europe to have been written by John the Evangelist during his exile on the island of Patmos. This French manuscript of about 1330 illustrates it in a long series of pictures with Latin text below.\nThe page shows the war in heaven, where Michael and his angels strike down the dragon. Clear outlines, delicate tinted colour and patterned grounds make the vision vivid and easy to follow.",
sp(.55,.2,.1,"Saint Michael","The winged archangel holds a shield with a cross and drives a long lance downward. His calm face contrasts with the fury of the beasts beneath him."),
sp(.55,.45,.18,"Dragon","A many headed red creature writhes along the bottom of the picture. In the text it stands for the devil, cast out of heaven with his followers."),
sp(.37,.62,.15,"Latin text","Two columns of compact script sit under the image. The reader could compare each detail of the painting with the words of the vision."),
sp(.28,.82,.09,"Marginal creature","A small drawn beast and flourishes appear in the lower margin. Such playful additions were a common pleasure of manuscript pages in this period."))

add(471883,"Coats of arms repeated in this tiny prayer book show that it was made for Bonne of Luxembourg, a Bohemian princess who married John, duke of Normandy, in 1332. She died of plague in 1349, and her husband later became king of France.\nThe pictures are attributed to Jean Le Noir and are notable for the use of grisaille, painting in shades of grey. This page shows the wound in the side of Christ, set among the instruments of the Passion.",
sp(.43,.37,.13,"Side wound","A large red almond shape is presented on its own as an object of devotion. Readers meditated on it as a sign of love and a refuge for the soul."),
sp(.25,.35,.09,"Instruments","The cross, column and other objects of the Passion surround the wound. They recall the whole story of suffering in a compact, symbolic form."),
sp(.45,.77,.12,"Arms and figures","Two kneeling figures flank a shield at the foot of the page. They identify the owners and place them at prayer before the holy image."),
sp(.78,.4,.13,"Ivy border","Fine stems with leaves, birds and animals wind around the text. This lively margin is a delicate delight that contrasts with the solemn subject within."))

add(471906,"A hermitage was built at San Baudelio de Berlanga, on the frontier between Islamic and Christian lands in Spain, in the first half of the eleventh century. About a century later its interior was covered with paintings, possibly between 1129 and 1134.\nThis camel is one of the striking images from the lower walls. Drawn in simple outline and filled with warm ochre against a pale ground, it stands beneath a border of roundels with great dignity and presence.",
sp(.78,.5,.11,"Head","The long neck curves round to a small head with a gentle expression. A few firm lines are enough to give the animal a lively character."),
sp(.45,.5,.18,"Body and hump","The back rises in a smooth hump above the sturdy body. The painter simplified the shape boldly, so that it reads at once from across the room."),
sp(.45,.82,.2,"Legs and feet","Slender legs with rounded feet step along the base. Their spacing gives the figure a slow, measured movement, like an animal walking in a caravan."),
sp(.64,.13,.18,"Roundels","Circular frames with animals or ornament run above. Such designs resemble those on precious silks, which travelled widely around the Mediterranean in that age."))

add(471907,"The eleventh-century church of San Baudelio de Berlanga in Spain was transformed in the early twelfth century, when painters from Catalonia were engaged to cover its whole interior with frescoes. The upper walls showed scenes from the life of Jesus.\nThis section depicts the temptations of Christ. The devil confronts him more than once, including on the pinnacle of the temple, and angels then come to minister to him, all told in bold outlines and earthy colours.",
sp(.53,.3,.11,"Christ on the temple","Christ appears above a small building with a golden halo and raised hand. He refuses the challenge to throw himself down and prove his power."),
sp(.12,.62,.1,"Devil","A clawed, animal-like creature stands at one end of the wall. Its strange shape made the nature of the tempter unmistakable to every visitor."),
sp(.77,.35,.14,"Angels","Winged figures approach from the other side. According to the Gospels they came to serve Christ once the devil had left him."),
sp(.53,.8,.13,"Temple building","Stacked arches and masonry stand for the temple in Jerusalem. The painter shrinks it to a symbol, so that the figure above towers over it."))

add(472381,"In this Catalan fresco of around 1100, attributed to the Master of Pedret, the Magi approach the Virgin and Child, who are not in a stable but enthroned in majesty in the company of archangels.\nIt decorates the half dome of an apse from Fuentidueña now displayed at The Cloisters, although the painting came from a different church, that of the Virgin near Tredòs in the Pyrenees. Strong outlines and solemn frontal figures command the whole space.",
sp(.5,.45,.11,"Virgin and Child","Mary sits frontally with the child on her lap inside a pointed oval of glory. She serves as a living throne for the divine wisdom."),
sp(.26,.45,.09,"Archangel","A great winged figure stands to one side holding a banner or staff. These guardians give the image the formality of an imperial court."),
sp(.66,.5,.07,"Magus","A smaller figure kneels and offers a gift. The kings of the east represent all the peoples of the world coming to pay homage."),
sp(.5,.82,.2,"Stone apse","Carved capitals, columns and a narrow window lie below the painting. The architecture shows how such images looked down on worshippers from above the altar."))

add(474236,"Psalters were among the most popular religious books of the Middle Ages. All Christian communities used them in worship, and in the Orthodox world they also contained the Odes and the Magnificat of the Virgin. This Byzantine example dates from the late 1100s.\nThey served daily prayer and also as primers for learning to read. The open book shows a decorated panel with a central holy face within a grid of ornament, above an elaborate initial and Greek text.",
sp(.71,.36,.08,"Holy face","A haloed bust sits in a medallion at the centre of the headpiece. It greets the reader at the opening of the sacred songs."),
sp(.71,.4,.18,"Ornamented panel","A square of repeated roundels and leaf forms in red, blue and gold surrounds the figure. The design resembles precious enamel work set into a page."),
sp(.71,.12,.11,"Birds","Small birds perch above the panel on either side. Such creatures often appear in Byzantine manuscripts, suggesting the joyful praise of creation."),
sp(.57,.73,.09,"Decorated initial","A large letter built from ornament or figures begins the text. It marks the start clearly and helped readers to find their place."))

add(478665,"Illuminated manuscripts are among the finest works of Armenian art, for the written Word has been central to the veneration of the Armenian Church since its founding in the fourth century. These Gospels were completed in 1434 or 1435.\nIn the region of Khizan, near Lake Van, under Mongol rule, artists developed a dramatic narrative style. The open pages show the Nativity and another scene from the infancy of Christ in bright, flat colour with expressive figures.",
sp(.33,.58,.12,"Nativity","The mother reclines on a red bed that curves around her, with attendants and animals nearby. The composition follows a long established eastern tradition."),
sp(.33,.2,.11,"Star and angels","A golden star shines in a dark sky while angels look down. It announces the event to heaven and guides those who come to worship."),
sp(.72,.6,.13,"Facing scene","On the opposite page tall figures meet before a building with a red curtain. Their gestures and large eyes convey the story with great directness."),
sp(.72,.16,.14,"Architectural canopy","Domes and patterned walls in pink rise above the figures. These decorative forms stand for a sacred building without attempting real depth."))

add(479791,"After Prague became the capital of Bohemia and the seat of a new archbishopric in the middle of the fourteenth century, its artists were often asked to portray the heroic saints of the realm. This panel, meant for private prayer, dates from about 1340 to 1350.\nIt shows Procopius, the Slavic abbot, and Adalbert, the first bishop of Prague. The two stand against gold within a red frame, one in a dark monastic habit, the other in splendid vestments.",
sp(.28,.4,.12,"Procopius","The abbot wears the dark habit of a monk and holds a book and staff. He was honoured for his holy life and his use of Slavonic worship."),
sp(.66,.4,.12,"Adalbert","The bishop wears a mitre and red vestments lined with blue, and raises a hand. He was a missionary who died for his faith in the tenth century."),
sp(.65,.17,.09,"Tooled halos","Patterns are punched into the gold around each head. The craft makes the halos sparkle differently from the flat ground around them."),
sp(.5,.93,.35,"Red frame","A painted red border surrounds the sunken field of gold. Its worn surface shows that the small panel was handled and used over centuries."))

add(773026,"Jews in medieval Spain referred to the Bible as the Sanctuary of God, a sacred stand-in for the lost and longed-for Temple of Jerusalem. Hebrew Bibles were therefore splendidly adorned, in a manner worthy of that holiest of places.\nThis manuscript, made in the first half of the fourteenth century, contains the whole Bible with vowel points, accents and critical notes. The open pages show text framed by bands of colour and lines of fine lettering.",
sp(.4,.47,.11,"Framed panel","A block of small writing sits inside a frame of blue and rose. The layout turns reference material into something resembling a doorway or a sacred enclosure."),
sp(.66,.47,.11,"Ornamented frame","The facing page has a border of scrolling patterns and roundels. The two designs are related but not identical, keeping the eye interested."),
sp(.35,.2,.14,"Large lettering","Bigger Hebrew letters run around the outer edge of the frames. They often quote verses that comment on the value of the sacred text."),
sp(.12,.5,.1,"Thick book","The stack of leaves at the side shows the size of the volume. Copying the entire Bible with all its notes was a long and exacting labour."))

add(544518,"This painter's palette was carved from a single piece of ivory in the New Kingdom of Egypt, around 1386 to 1347 BCE. Six oval wells hold cakes of pigment, including blue, green, yellow, red and black, with another that appears brown.\nAn oval cartouche at one end encircles the throne name of the pharaoh Amenhotep III, Nebmaatre, with the epithet beloved of Re. It is a rare and intimate link with the act of painting in antiquity.",
sp(.79,.27,.08,"Royal cartouche","Carved signs within an oval ring give the king's throne name. The inscription suggests that the palette belonged to someone working within the royal household."),
sp(.6,.4,.07,"Green and blue","Cakes of bright mineral colour remain in the wells. These hues were prized in Egypt, where they were linked with growth, water and the sky."),
sp(.3,.62,.08,"Dark pigment","A well at the other end holds black paint, used for outlines and details. Its worn hollow shows where a brush was dipped again and again."),
sp(.45,.68,.2,"Ivory block","The long, smooth slab is warm in colour and neatly squared. Ivory was a costly imported material, which made this working tool a precious possession."))

Y='''453274|It is a fine example of the playful virtuosity that later calligraphers enjoyed.
454362|The whole object was designed to honour the poem that it contains and protects.
454429|The scene combines careful record with a gentle mood of age and quiet.
454608|The effect is rich yet orderly, suited to a book made for regular devotion and study.
454718|The result is both a scientific record and an elegant composition on the page.
455041|The story of the two lovers inspired painters across the Persian world for centuries.
455064|The work shows the great skill of Indian dyers and their feeling for pattern.
455249|The result is rich, orderly and typical of the fine craftsmanship of its age.
466190|The image is simple, symbolic and intensely bright, made to aid meditation.
466202|The painting turns a dramatic text into an ordered and memorable design of great clarity.
468539|The page shows how Armenian painters made sacred authority vivid and approachable.
469047|The page unites music, script and painting in a single act of celebration.
469892|The panel is a clear and graceful piece of storytelling for a community of women.
471869|It is one of the most engaging illustrated accounts of the last things made in that century.
471883|Its small size made it a very personal companion for prayer.
471906|The image remains one of the most memorable survivals of medieval Spanish painting.
471907|The scenes were meant to instruct and to move those who gathered inside.
472381|It is an impressive survival of Romanesque church decoration from the mountains.
474236|Such a book could serve its owner through a whole lifetime of worship.
478665|The paintings give the sacred story warmth, colour and immediacy for the reader.
479791|It is a fine and early example of the art that flourished in Bohemia.
773026|Such books were treasured by families and communities alike.
544518|Objects like this bring us close to the hands of ancient artists.'''
for line in Y.split('\n'):
    i,t=line.split('|'); N['MET'+i]['about']+=' '+t
X='''466202 3|The red headings help the eye.
471907 2|Their wings glow warmly.
474236 2|Their profiles face each other.
474236 3|It is richly coloured.
478665 3|The effect is festive and bright.
479791 2|Both saints gain dignity.
773026 1|Both reward close study.'''
for line in X.split('\n'):
    a,t=line.split('|'); i,k=a.split()
    N['MET'+i]['spots'][int(k)]['d']+=' '+t
N['MET466202']['spots'][0].update({'x': 0.43})
N['MET544518']['spots'][0].update({'x': 0.74, 'y': 0.3})
N['MET469047']['spots'][0].update({'y': 0.51})
N['MET469047']['spots'][3].update({'y': 0.74})

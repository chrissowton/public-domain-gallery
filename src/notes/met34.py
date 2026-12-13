N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def add(i,about,*spots):
    N['MET%d'%i]=dict(src=[["The Metropolitan Museum of Art: object %d"%i,"https://www.metmuseum.org/art/collection/search/%d"%i]],about=about,spots=list(spots))

add(11053,"Martin Johnson Heade painted this New England salt marsh in the later 1870s, showing dark rain clouds giving way to shafts of sunlight that lay bands of light and shade across the flat land.\nSalt marshes are rich and complex places. They shelter wildlife, supply salt and fish, filter pollution and protect the coast from erosion, and farmers long cut hay on them. Haystacks dot the meadow here, set out in a very wide format that stresses the level horizon and the great expanse of sky.",
sp(.23,.73,.09,"Haystack","A rounded stack of salt hay stands on the flat meadow. Heade returned to these forms many times. They record a working landscape and give the eye a measure of distance."),
sp(.4,.3,.2,"Sun rays","Pale beams slant down through a break in the cloud. The effect is observed with care and repeated nowhere else in the view. It suggests that the storm is passing."),
sp(.18,.2,.22,"Rain cloud","A dark grey mass with falling rain fills one side of the sky. Its weight contrasts with the bright clouds opposite, and the changing weather gives the quiet scene its drama."),
sp(.8,.73,.08,"Distant stack","A second stack appears farther away, smaller and softer. By placing such shapes at different depths, the painter leads us steadily back across the marsh to the wooded hills."))

add(11116,"Winslow Homer painted this scene in 1877, evoking both the dislocation and the endurance of African American culture in the legacy of slavery. It refers to the Jonkonnu festival, rooted in the British West Indies and once celebrated by enslaved people in Virginia and North Carolina.\nAfter the Civil War some of its customs became part of Independence Day. A man is being sewn into a bright costume while women work around him and children look on, holding small flags.",
sp(.46,.4,.14,"Festival costume","A yellow and red garment made of many strips of cloth is being fitted. Its colour is the most brilliant in the picture. It marks the wearer as the centre of the celebration."),
sp(.57,.35,.1,"Woman sewing","A woman raises needle and thread to finish the costume. Her concentration gives the preparation a serious, almost ceremonial character. Skill and care pass into the making of the festival."),
sp(.78,.65,.14,"Watching children","A group of young people stands close by in simple clothes. They observe the adults closely, suggesting a tradition handed from one generation to the next."),
sp(.1,.62,.1,"Girl apart","A small child stands alone near the wooden gate. Her position at the edge of the yard draws the eye and provides a quiet counterpoint to the busy group."))

add(11130,"Winslow Homer first showed this winter storm at Prouts Neck, Maine, in 1895, with two figures crouching on the rocks. By 1900 he had painted them out and enlarged the spray from the breaking waves.\nWhen the altered picture was exhibited in New York in 1901, a critic admired its emphasis on the elements alone. Dark ledges, a rolling green sea and a towering burst of white water under a grey sky make a direct image of natural force.",
sp(.2,.25,.18,"Burst of spray","A huge column of foam leaps high above the rocks. Homer enlarged it when he reworked the canvas. Its dense white paint is the most dramatic passage in the picture."),
sp(.65,.47,.2,"Rolling wave","A long swell rises and begins to curl, showing green where light passes through. The painter had watched such waves for years from his home on the coast."),
sp(.25,.85,.22,"Dark ledge","Black and rust coloured rocks cut diagonally across the lower corner. Their solid mass resists the water and gives the composition its firm, simple structure."),
sp(.75,.15,.22,"Leaden sky","A nearly uniform grey covers the upper part. It throws the white spray into relief and conveys the cold, heavy air of a northeasterly storm."))

add(11133,"Homer painted this work in New York after the Civil War. It was inspired by his friend Francis Channing Barlow, a Union general who captured a division of Confederate soldiers at Spotsylvania, Virginia, in 1864.\nThe artist condensed that event into a quiet confrontation against a ruined Southern landscape. The officer faces three prisoners of different ages and bearing, implying differences of class and attitude, and the painting quickly became one of the most admired images of the war.",
sp(.8,.4,.11,"Union officer","A young general in a dark blue coat and hat stands upright with his sword. His composed stance expresses authority without any display of triumph or contempt."),
sp(.47,.35,.1,"Defiant soldier","The central prisoner stands with a hand on his hip and head held high. His proud posture suggests a spirit that defeat has not yet broken."),
sp(.36,.36,.09,"Old man","A white bearded prisoner looks worn and weary beside his companions. His presence shows how the war drew in men well past the age of youth."),
sp(.5,.87,.3,"Ground and weapons","Surrendered rifles lie on the torn earth among stumps and broken branches. This devastated foreground speaks of the cost of the fighting."))

add(11137,"Homer family stories say that this dramatic painting, left unfinished in the artist's studio at his death, was inspired by a particularly dangerous run down the rapids of the Saguenay River in remote Quebec.\nThe frightened passenger gripping the sides of the canoe is said to be the artist's older brother Charles, who was often his companion on fishing trips. Guides work the paddle as white water surges behind, and the broad, sketchy passages keep the energy of the moment.",
sp(.4,.5,.12,"Paddler","A figure in blue bends to steer the craft through the current. His effort and balance are all that keep the boat clear of the rocks."),
sp(.9,.45,.11,"Passenger","A man in a hat sits tense at one end, holding on. The family identified him as Charles Homer, sharing the thrill and fear of the descent."),
sp(.3,.25,.18,"Breaking water","A high crest of foam towers over the canoe. Painted with rapid, loaded strokes, it conveys the noise and violence of the rapids."),
sp(.6,.68,.25,"Birchbark canoe","The long curved hull rides low across the dark water. Its slight form looks fragile against the force of the river."))

add(11140,"Snap the Whip celebrates the pleasures of childhood in a rough and tumbling game. Homer painted it in 1872, showing barefoot boys racing hand in hand across a meadow before a red schoolhouse.\nTheir determination and high spirits made them a hopeful symbol of the nation's future after the Civil War, a popular theme as the centennial of independence approached. The game depends on teamwork and coordination, qualities thought essential for bringing the country together again.",
sp(.82,.45,.12,"Anchor boys","At one end the biggest players brace to hold the line. Their strain is what will send the others tumbling. The success of the game depends on their grip."),
sp(.34,.47,.14,"Running boys","The line bends as its members sprint and stumble. Homer catches each pose at a different instant. Together they create a wave of movement across the canvas."),
sp(.68,.33,.14,"Red schoolhouse","A small wooden building stands behind the players. The country school was a cherished national image, recalling simpler rural days that were already passing."),
sp(.3,.9,.3,"Wildflowers","Grass, stones and small blooms are dotted across the foreground. These details give the meadow a fresh summer character and set off the bare feet."))

add(11232,"George Inness completed this large canvas towards the end of the Civil War. He intended it as a challenge to the grand, literal landscapes of painters such as Frederic Church and Albert Bierstadt.\nInstead of exotic places and sharp detail, it shows fertile farmland at harvest, with a broad golden sky, dark clumps of trees, a winding river and fields where sheaves lie gathered. The title expresses the hope that the end of conflict would bring a time of peace and abundance.",
sp(.3,.45,.16,"Clump of trees","Two or three rounded trees rise as dark masses against the light. Inness simplifies them into broad shapes. They anchor the composition and deepen the glow behind."),
sp(.6,.2,.3,"Evening sky","Bands of cloud are tinged with gold and grey. The soft, unified colour sets the mood. It shows the painter's interest in feeling more than topography."),
sp(.6,.88,.25,"Harvest field","Sheaves of grain lie across the near ground. They are the sign of plenty named in the title and of labour resumed after years of war."),
sp(.68,.6,.2,"River and valley","Water and meadows recede toward low hills. The gentle, cultivated country offers an image of calm that contrasts with recent destruction."))

add(11234,"George Inness moved away from the topographical views favoured by many contemporaries toward a more personal kind of landscape. He was inspired by the French Barbizon painters and by the spiritual philosophy of the Swedish thinker Emanuel Swedenborg.\nIn this late work of about 1891, painted in Montclair, New Jersey, where he lived, blossoming trees dissolve into a hazy blue sky above a green meadow. A small figure stands in the grass, and every edge is softened into harmony.",
sp(.65,.25,.14,"Blossom","A cloud of white and pink flowers crowns a tree. Inness dabs and rubs the paint so that petals seem to merge with the air around them."),
sp(.42,.66,.06,"Small figure","A single person stands in the meadow, barely more than a few touches. The tiny form suggests a quiet communion between human beings and nature."),
sp(.3,.2,.2,"Hazy sky","Pale blue with faint clouds occupies the upper part. Its softness unites distance and foreground, giving the scene the quality of a memory."),
sp(.5,.87,.3,"Green meadow","A broad field of deep green spreads across the lower half, crossed by a faint path. Its simplicity balances the delicate flowering above."))

add(11265,"During the 1870s Eastman Johnson found subjects at his summer home on Nantucket, the island off Massachusetts whose once wealthy whaling port, with its handsome houses and modest cottages, drew artists looking for scenes of a simpler time.\nIn this work of 1876 a young woman tries on a new bonnet before another, while an old man sits by the fire in the plain whitewashed kitchen, apparently absorbed in his own task. Youthful fashion and settled habit share one room.",
sp(.73,.3,.1,"Trying the bonnet","A young woman raises her arms to adjust her hat. The gesture is lively and natural. It gives the picture its title and its moment of pleasure."),
sp(.29,.55,.14,"Old man","Seated on a chair in a tall hat, he bends over something in his hands. His quiet occupation forms a calm contrast with the excitement across the room."),
sp(.17,.83,.09,"Fire","A small blaze glows on the hearth near the floor. Its warm light strengthens the sense of an old household with traditional ways."),
sp(.45,.2,.22,"Shelves and objects","Bottles, tools and utensils crowd the walls. Johnson records these details to evoke the character of an island home and the life lived in it."))

add(11269,"Joshua Johnson, born to an enslaved Black woman and a white man, is the first known African American artist to earn a living as a professional portrait painter. He worked in Baltimore from about 1789 to 1825, painting sea captains, shopkeepers, merchants and their families, most of them white.\nThis double portrait of about 1805 shows Edward and Sarah Rutter standing side by side, with fruit and a red bird. Clear outlines, frontal poses and careful details of dress are typical of his manner.",
sp(.34,.17,.12,"Edward","The boy stands taller, in a dark suit with a wide ruffled collar. His steady gaze and formal pose present him as the elder and protector."),
sp(.63,.43,.11,"Sarah","The little girl wears a light dress and a necklace of coral coloured beads. Such beads were often given to young children in the belief that they protected health."),
sp(.08,.68,.08,"Red bird","A bright bird perches on a stand at the side. It adds a vivid accent. Pet birds often appear in portraits of children."),
sp(.65,.72,.09,"Fruit","A sprig of ripe fruit hangs from the girl's hand, and a basket is held between the pair. These details suggest sweetness, growth and family prosperity."))

add(11302,"On 16 October 1794 President George Washington called upon the militia gathered at Fort Cumberland, Maryland, to put down a rebellion in western Pennsylvania. The trouble had begun with a tax on distilled spirits, resented by settlers for whom whiskey was important to the local economy.\nThis painting, attributed to Frederick Kemmelmeyer and made after 1795, shows Washington on a white horse reviewing long ranks of soldiers before blue mountains. Its crisp, flat style gives the event the clarity of a chronicle.",
sp(.45,.45,.12,"Washington","Mounted on a white horse, the president is the largest and brightest figure. The artist singles him out so that no viewer can mistake the commander."),
sp(.18,.45,.2,"Ranks of soldiers","Lines of small, identical figures stretch across the field. Their regular pattern suggests discipline and the strength of the new federal government."),
sp(.75,.55,.15,"Officers","A group of riders in dark uniforms follows on brown horses. Their attentive poses frame the leader and complete the formal procession."),
sp(.5,.22,.3,"Mountains","Rounded blue hills close the distance under a pale sky. They set the scene in the western country toward which the troops were to march."))

add(11310,"With his usual attention to light and atmosphere, John Frederick Kensett gave this view of 1857 a tranquil stillness that hides the busy traffic of the Hudson River. It looks from near West Point, where steep hills frame the glassy water in glowing sunlight.\nThe Indigenous name for the river, Muhheacannituck, means the river that flows both ways, a reference to its tides. Small white sails dot the surface, while rocks and woods fill the shaded foreground.",
sp(.55,.6,.14,"Glassy river","The water lies smooth and bright between the hills, with a few sails upon it. Kensett used thin, even paint to create its mirror-like calm."),
sp(.12,.3,.16,"Wooded mountain","A steep slope rises at one side in deep greens. Its dark bulk frames the luminous centre and gives the view a sense of height."),
sp(.75,.33,.2,"Hazy heights","Far ridges fade into a warm mist. The gradual loss of detail is the main means by which the painter conveys distance and air."),
sp(.35,.88,.25,"Rocky foreground","Boulders, grass and trees are described with firmer touches. This near ground provides a place from which to look out over the river."))

add(11323,"Kensett's peaceful view of 1870 shows Conesus Lake, the westernmost of the eleven Finger Lakes of New York State, as a setting for polite society to go boating, picnicking and strolling.\nThe surroundings had been transformed over a century of settlement and industry, during which the Indigenous Seneca people were forced from their lands. Nothing of that history disturbs the calm here. Tall trees shelter the shore, and pale water and sky fill most of the canvas in a delicate harmony.",
sp(.27,.3,.18,"Tall trees","A group of dense trees rises on the near shore. Their dark shapes provide the strongest contrast in the picture and offer shade to the visitors below."),
sp(.18,.78,.14,"Picnickers","Small figures sit and walk on the grass. A few touches of white and red suggest fashionable clothes. Their leisure defines the mood of a summer day."),
sp(.57,.83,.08,"Rowing boat","A small boat lies at the water's edge with people in it. It links the land to the lake and invites thoughts of a gentle excursion."),
sp(.75,.4,.3,"Open sky","A wide expanse of soft, pale cloud meets the still water. Kensett allows this emptiness to dominate, creating a sense of space and quiet."))

add(11325,"Kensett painted this striking view in the summer of 1872, probably from Contentment Island near Darien, Connecticut. The setting sun turns the sky into a range of yellow, orange, pink and lavender, with an almost meditative effect.\nThere is no shoreline, boat or figure. The sparse composition is simply a band of sea beneath a great expanse of air, and it shows how much the artist could express with colour and light alone. It belongs to his final and most daring group of works.",
sp(.5,.55,.2,"Glowing horizon","The warmest orange gathers in a broad zone above the water. The sun itself is scarcely defined, so that light seems to come from the whole sky."),
sp(.5,.9,.2,"Path of reflections","Small broken strokes of gold shimmer on the darker sea. They provide the only texture in the lower part and lead the eye toward the distance."),
sp(.5,.12,.35,"Upper clouds","Cooler blue and grey flecks drift across the top. Their delicate tones set off the heat of the colour below."),
sp(.12,.7,.12,"Sea line","A straight, soft edge divides water from air. Its level simplicity gives the picture a feeling of great calm and endless width."))

add(11396,"Fitz Henry Lane, a native of the fishing town of Gloucester, Massachusetts, is admired for spare compositions that concentrate on natural effects more than on detail of place. He painted this view in 1862.\nAcross the calm harbour lies Stage Fort, an overgrown relic of the English settlement of the seventeenth century, on an arm of rocky land. A glowing sky fills most of the canvas, while boats rest on the still water and stones lie along the shore.",
sp(.27,.68,.09,"Sailing vessel","A two-masted boat stands almost motionless with its sails up. Lane, who knew ships well, draws its rigging with precision against the glowing sky."),
sp(.7,.66,.2,"Stage Fort","A low green point with mounds stretches across the water. This quiet headland preserves the memory of the town's early colonial history."),
sp(.17,.9,.12,"Beached rowing boat","A small boat lies on the sand with a figure nearby. It gives a human scale to the broad view and suggests the daily work of the harbour."),
sp(.5,.3,.35,"Radiant sky","Smooth gradations move from violet blue to warm yellow. The brushwork is nearly invisible, so that the light appears still and clear."))

add(11448,"Henry Augustus Loop, best known as a portrait painter, was a popular choice among artists who, on being elected associates of the National Academy of Design, had to provide a portrait of themselves.\nThe realist sculptor John Quincy Adams Ward, born in 1830, was elected an associate in 1862 and a full academician the following year, and Loop painted him in 1863. Ward turns his head in three-quarter view, with a long reddish beard and dark coat against a warm brown ground.",
sp(.45,.3,.13,"Face","The sculptor looks off to one side with a serious, searching expression. The turned pose suggests an artist considering something beyond the frame."),
sp(.45,.48,.13,"Beard","A full red-gold beard is painted with soft, separate strokes. It is the richest note of colour and gives the head great presence."),
sp(.35,.75,.1,"White shirt","A narrow strip of white shows within the dark clothing. It leads the eye upward to the face and breaks the broad mass of the coat."),
sp(.75,.2,.2,"Warm background","The plain ground is brushed in shifting browns. Without any tools or setting, attention falls entirely on the sitter's character."))

add(11722,"Richard Thomas, the third of that name, lived from 1744 to 1832. He served in the Pennsylvania Assembly and in the United States Congress, and for his service during the Revolutionary War he was known as the Fighting Quaker.\nJames Peale painted this miniature in 1796. Set in an oval case with a small loop for wearing or hanging, it shows him with powdered hair, a dark coat, pale green striped waistcoat and white cravat against a deep green ground.",
sp(.5,.43,.13,"Face","Direct eyes and firm lips give a lively sense of character within a very small space. Such detail was built up with tiny touches of watercolour."),
sp(.5,.7,.11,"Striped waistcoat","Fine pale green lines and small buttons are drawn with great precision. The garment adds a fresh colour against the dark coat."),
sp(.52,.57,.08,"White cravat","The soft folds of linen at the throat brighten the portrait. They separate the face from the sombre clothing below."),
sp(.5,.14,.08,"Hanging loop","A gold ring at the top of the case shows that the portrait was a personal keepsake, to be carried or hung close by."))

add(11745,"Robert Peckham, a Congregationalist deacon, became a prolific self-taught painter in central Massachusetts, meeting the demand of a rising middle class for portraits. His forthright approach gives many details of a scene equal emphasis.\nThis double portrait of about 1838 shows the siblings of the Raymond family standing on a patterned carpet, one in a yellow dress holding a doll, the other in a dark jacket and white trousers. Furnishings and toys record the comforts of their home.",
sp(.66,.25,.11,"Elder child","The taller of the two looks straight out with a serious face and smoothly parted hair. The clear drawing is typical of the painter."),
sp(.66,.5,.1,"Doll","A doll in a pale dress is held carefully in the arms. It is painted with the same attention as the children themselves."),
sp(.31,.4,.12,"Younger child","In a dark jacket with a frilled white collar, the little one holds a cord. The costume was usual for young boys of the period."),
sp(.82,.87,.09,"Pull toy","A small wheeled toy with figures of animals stands on the carpet. Such playthings help to show the pleasures of childhood in the household."))

add(11797,"Matthew Pratt painted The American School in 1765 in the London studio of Benjamin West, who is generally agreed to be the man standing at the left. Comparison with self-portraits suggests that Pratt is the figure at the easel.\nThe others are not securely identified but are younger, and the picture shows them learning by drawing and discussion. It records how American artists gathered around West in England, and it proudly presents painting as a serious, polite and learned profession.",
sp(.18,.3,.14,"Teacher","A standing figure in a green coat bends to comment on a drawing. His posture and attention show the role of a master guiding students."),
sp(.38,.4,.14,"Student with drawing","A seated young man holds up a sheet for criticism. Drawing was regarded as the foundation of an artist's training."),
sp(.8,.38,.14,"Painter at easel","Holding palette and brushes, this figure sits before a large canvas. Pratt probably includes himself here as a practising and accomplished painter."),
sp(.62,.33,.08,"Bust","A small sculpted head stands on the table among papers. Copying casts and busts was a regular exercise in the studio."))

add(11867,"The American soldier in the West was one of Frederic Remington's favourite themes. He wrote that the soldier's heroism is called duty, and probably is. In this painting of 1907, troopers led by a scout in buckskin thunder across the plain toward an enemy out of sight.\nThe artist called it Cavalry in Sixties in his diary, although the details of dress and weapons do not all match that decade. High viewpoint, dust and broken colour convey speed and heat.",
sp(.43,.45,.14,"Scout","A rider in fringed buckskin leads the charge on a chestnut horse. He knows the country, and the soldiers depend on his guidance."),
sp(.75,.3,.2,"Cavalrymen","Mounted troopers in blue press forward in a long rank. Their repeated shapes build a sense of weight and momentum."),
sp(.45,.68,.2,"Blue shadows","Short strokes of violet and blue lie on the yellow ground. Remington had learned from Impressionism how to suggest strong sunlight."),
sp(.57,.86,.1,"Skull","A bleached animal skull lies on the dry earth. It is a familiar emblem of the harshness of the plains."))

add(11934,"Theodore Robinson, trained in Paris, became the earliest and most important American follower of Claude Monet. In 1887 he settled in the artists' colony at Giverny, where he was a neighbour and close friend of the French painter.\nThis view of 1889 looks down over the village from a hillside. Roofs, walls, orchards and the fields of the Seine valley are built from small touches of muted colour, keeping a clear structure while capturing the soft, changing light.",
sp(.3,.6,.18,"Village roofs","Clustered houses with pale walls and tiled roofs form the heart of the composition. Their angles give a firm order to the loose brushwork."),
sp(.5,.3,.35,"Valley fields","Flat meadows and rows of trees stretch away in bands of grey-green. The high viewpoint flattens them into a pattern."),
sp(.3,.88,.3,"Near slope","A diagonal of fresh green grass with a path crosses the foreground. It places the viewer on the hill above the village."),
sp(.7,.1,.3,"Misty horizon","Far hills dissolve into pale blue. Robinson observed how moisture in the air softens colour with distance."))

add(12052,"John Singer Sargent combined many studies made on the spot into this picture of 1911, which shows the exhausting work at the historic marble quarries of Carrara in Italy, carried out without modern machines.\nHe suggests the vast scale by placing workers at opposite ends of the ropes used to lower heavy blocks down the mountain. Broken white and ochre stone fills nearly the whole canvas, and the men seem almost to merge with the rubble under the bright light.",
sp(.68,.6,.11,"Quarryman","A man in a hat braces himself among the blocks. His body is painted in the same broad strokes as the rocks around him."),
sp(.6,.42,.2,"Ropes","Long straight lines cross the slope diagonally. They control the descent of the marble and lead the eye through the confusion of stone."),
sp(.3,.77,.22,"Broken marble","Jagged pieces heap the foreground, built up with thick, fresh paint. The painter delighted in the play of light and shadow on their faces."),
sp(.12,.08,.14,"Patch of sky","A small area of deep blue and a sunlit peak appear at the top corner. It is the only relief from the wall of rock."))

add(12074,"After receiving a commission to paint murals for the Boston Public Library, Sargent chose an epic subject, the history of religion, and travelled to the lands of the Bible for inspiration. In Egypt in 1890 to 1891 he sought scenes of daily life that seemed to recall the distant past.\nHere men raise water from the Nile with a long pole, a method of great antiquity. Loose, brilliant strokes capture blue water, strong sun and the movement of the workers.",
sp(.72,.33,.11,"Man with pole","A figure in pale clothes grips the upright pole of the lifting device. His raised arms express the repeated effort of the task."),
sp(.45,.2,.2,"Long pole","A slender shaft rises toward the top of the canvas. It is part of the lever by which buckets are swung from river to fields."),
sp(.3,.45,.14,"Seated figure","A person in dark blue sits close to the work. The deep colour forms a strong accent against the sand and pale water."),
sp(.45,.75,.25,"Palm fronds","Dry leaves are dashed in with swift, pale strokes. This free handling keeps the freshness of work done directly before the subject."))

add(12600,"Francis Brinley was born in England in 1690 and moved to Newport, Rhode Island, in 1710 at his grandfather's request. He later settled in Boston, married Deborah Lyde, and in 1719 inherited a large tract of land in Roxbury, where he built an elaborate house.\nJohn Smibert, a Scottish-born painter newly arrived in the colonies, portrayed him in 1729. Seated in a carved chair in a full wig and rust coloured coat, with a distant town behind, he presents an image of prosperity.",
sp(.45,.18,.11,"Wig and face","A long powdered wig frames a full, confident face. Such wigs were a clear mark of a gentleman's standing at the time."),
sp(.66,.64,.1,"Folded hands","The hands rest clasped across the body below white cuffs. This settled gesture conveys composure and ease."),
sp(.82,.48,.14,"Distant view","A landscape with a town and spires opens at one side. It is thought to evoke the Boston region where the sitter held property."),
sp(.45,.5,.2,"Rust coloured coat","A broad coat with a row of buttons fills the centre. Smibert's solid modelling of cloth set a new standard in New England."))

add(12670,"Josef de Jáudenes y Nebot was born in Valencia in 1764 and came to New York in 1785, serving first as assistant to the Spanish minister and later as the chargé d'affaires of Spain. After marrying Matilda Stoughton of New York in 1794, he asked Gilbert Stuart for a pair of portraits.\nHe sits at a table with pen and paper, in a splendid red and black uniform with silver embroidery, a coat of arms above. It is an emphatic display of rank.",
sp(.66,.32,.1,"Face","Under powdered hair, the young diplomat turns to look out with a cool, assured gaze. Stuart paints the flesh with fresh, translucent colour."),
sp(.67,.6,.14,"Embroidered coat","Sprays of silver thread cover the dark facings and red cuffs. They are touched in with quick strokes that sparkle at a distance."),
sp(.22,.69,.09,"Hand and document","One hand rests with a pen on a sheet of paper. It refers to the official duties of a man of affairs."),
sp(.92,.07,.08,"Coat of arms","A crested shield appears in the upper corner. The heraldry asserts the sitter's family and social position."))

add(12674,"Matilda Stoughton, daughter of a New England merchant, was sixteen when Gilbert Stuart painted this portrait in 1794 to celebrate her marriage in New York to the Spanish official Josef de Jáudenes.\nSeated before a freely painted sweep of red curtain and sky, she wears a fashionable pale silk dress sprigged with small flowers, with pearls and jewels, and holds a fan. A tall headdress with feathers and a coat of arms complete a portrait designed to show wealth and status.",
sp(.33,.32,.1,"Face","A youthful face with dark eyes looks toward the viewer with a composed expression. It is set off by the powdered hair around it."),
sp(.35,.15,.13,"Feathered headdress","Tall plumes and ornaments rise above her hair. This elaborate fashion adds height and ceremony to the figure."),
sp(.4,.77,.2,"Silk dress","The pale fabric is scattered with tiny motifs and catches the light in broad folds. Stuart's fluid brush suggests its sheen."),
sp(.8,.66,.13,"Books on the table","Volumes rest on a red cloth beside her. They imply education and balance the composition on that side."))

add(12693,"Thomas Sully painted this grand portrait in 1840, showing his daughter Jane Cooper Sully Darley and her son Francis. It is rich in allegory and has drawn many readings, the most ambitious of which sees mother and son as Penelope, the ideal wife of Odysseus, and their boy Telemachus.\nShe leans her head on her hand in thought while he stands close against her. A large urn, an open sea and sky and a resting dog surround them.",
sp(.5,.25,.1,"Pensive mother","Her cheek rests on her hand and her eyes look away. This traditional pose of reflection invites the comparison with a wife waiting for news."),
sp(.74,.34,.1,"Son","The boy turns a bright face toward the viewer. His alertness balances his mother's inward mood and keeps the group close and affectionate."),
sp(.68,.93,.12,"Dog","A dog lies at their feet with head low. It is a familiar emblem of loyalty and domestic faithfulness."),
sp(.85,.12,.13,"Stone urn","A carved vessel rises behind the pair. Its antique form strengthens the classical associations of the portrait."))

add(12800,"Jerome Thompson travelled widely in New England in the 1850s and was known for pictures that join broad landscapes with storytelling detail. This work of 1858 is one of several set on Mount Mansfield, the highest peak in Vermont.\nA party of day trippers has lingered late. Some admire the view from the summit rocks while others rest and talk, unaware, as the title suggests, of the hour. The low light over ridge after ridge warns that evening is near.",
sp(.36,.55,.1,"Standing man","A figure in a hat stands on the rock and gazes toward the light. He leads our eye into the great distance."),
sp(.5,.77,.14,"Resting companions","Several people sit close together among the boulders. Their relaxed talk suggests that they have not yet thought about the way down."),
sp(.77,.3,.16,"Summit","A rugged peak rises above the party. Thompson records its rocky profile as a recognisable and much visited Vermont landmark."),
sp(.3,.25,.25,"Evening sky","Soft clouds glow with the light of the low sun. The hour it marks gives the pleasant outing a note of gentle urgency."))

add(12822,"John Trumbull painted this portrait of George Washington in 1780, working from memory while studying in London. He had served on Washington's staff early in the Revolutionary War.\nThe general stands above the Hudson River in uniform with a document in his hand. Behind him waits a Black man, thought to be William Lee, who was enslaved by Washington and served him as valet, groom and military aide. It was among the first authentic likenesses of the leader seen in Europe.",
sp(.49,.2,.09,"Washington","The calm face is set against the brightest part of the sky. The pose and light present a resolute and dignified commander."),
sp(.87,.28,.11,"William Lee","Wearing a red turban, he stands in shadow with a horse behind the general. He had a long and close part in Washington's wartime life."),
sp(.35,.43,.09,"Document","A paper is held in one hand. It suggests the correspondence and decisions that occupied the commander in the field."),
sp(.2,.73,.16,"Hudson landscape","Below the figures are water and rocky heights with distant buildings. The setting refers to the strategic river defences of the war."))

add(12828,"This painting of 1789 shows the night of 26 November 1781, when British troops, long besieged at Gibraltar by Spanish forces, made a sudden attack on the advancing enemy batteries.\nTrumbull gives the centre to the death of the Spanish officer Don José de Barboza, who, abandoned by his men, refused aid from the British. Red coats, smoke and a glowing sky heighten the theatrical effect of an action presented as a meeting of courage and honour on both sides.",
sp(.42,.7,.13,"Fallen officer","The wounded Spaniard lies in the foreground, half raised from the ground. The artist presents him as a figure of dignity and resolve."),
sp(.68,.55,.14,"British officers","A group in red coats stands upright and watches. One leans toward the fallen man in an offer of help."),
sp(.45,.25,.25,"Smoke and fire","Clouds lit orange and red roll across the sky. They convey the burning batteries and give the whole scene its urgency."),
sp(.18,.4,.14,"Battery works","A mass of broken timbers and struggling figures rises at one side. It marks the siege works that the sortie set out to destroy."))

add(12842,"John Henry Twachtman studied and travelled in Europe before settling at Cos Cob in Connecticut. This is one of several large canvases made during two years in France, developed from an oil sketch painted out of doors.\nIt shows the river landscape at Arques-la-Bataille, a town near Dieppe in Normandy. Tall reeds in the foreground, smooth water and flat fields under a pale sky are reduced to broad, quiet zones of grey and green, close to the tonal harmonies admired by Whistler.",
sp(.5,.73,.2,"Reeds","Slender blades and grasses rise in dark green strokes. They are the sharpest forms in the picture and set the near plane."),
sp(.8,.83,.2,"Still water","A smooth, pale surface reflects the sky. Twachtman thinned his paint so that the weave and ground help create a soft effect."),
sp(.3,.32,.2,"Far bank","A low line of trees and fields marks the distance. Its muted tones melt into one another in the damp air."),
sp(.65,.2,.3,"Pale sky","Soft white clouds float in grey light. The restraint of colour creates a mood of silence that was new in the artist's work."))

add(12929,"In the early years of the American republic, growing confidence inspired countless images celebrating the ideal of liberty. This one, made in China around 1800 for the American market, shows Liberty as the goddess of youth giving support to the bald eagle.\nIt is painted in reverse on glass and follows an engraving of 1796. A young woman in white holds up a cup to the great bird, with the flag and a liberty cap above and symbols of royal power trampled at her feet.",
sp(.3,.14,.18,"Bald eagle","The bird spreads dark wings and bends to the raised cup. As the national emblem, it receives nourishment from youthful liberty."),
sp(.55,.45,.16,"Liberty","She wears a flowing white gown with a garland across it. Her graceful step and classical dress follow the taste of the period."),
sp(.66,.12,.09,"Flag and cap","A striped flag with stars flies on a pole topped by a red cap. The cap was an old sign of freedom."),
sp(.5,.93,.2,"Trampled emblems","Small objects lie beneath her feet. They stand for tyranny and royal honours, rejected by the new nation."))

add(13052,"John Vanderlyn painted this circular panorama of the palace and gardens of Versailles at Kingston and New York City in 1818 and 1819, using many sketches that he had made at Versailles in 1814. He carefully adjusted the perspective to fit the round shape.\nDisplayed in a specially built rotunda, such panoramas let paying visitors feel that they were standing in a distant place. This one shows formal parterres, pools, clipped trees, statues and strolling figures under a wide sky.",
sp(.5,.5,.12,"Central vista","A long axis runs from the near terrace past a round basin into the distance. It displays the strict order for which the gardens are famous."),
sp(.22,.52,.1,"Visitors","Small figures walk and talk on the gravel. Vanderlyn includes them to give scale and to make the viewer feel part of the company."),
sp(.8,.48,.12,"Trees and hedges","Clipped greenery and woodland close one side of the view. Their dense shapes contrast with the open flower beds."),
sp(.35,.4,.25,"Continuous sky","Pale clouds run the whole length of the canvas. In the rotunda, light falling from above strengthened the illusion of open air."))

add(13070,"In Greek mythology the Pleiades were the seven daughters of Atlas and Pleione. Elihu Vedder first drew them for his celebrated illustrated edition of the Rubáiyát of Omar Khayyám, published in 1884, for which he made fifty-six full-page designs to accompany Edward FitzGerald's translation.\nThis painting of 1885 develops one of those designs. The sisters move in a dancing row, joined by looping threads of light that tie them to their stars, while swirling drapery and cloud carry a rhythmic line across the canvas.",
sp(.45,.4,.13,"Central sister","One figure faces forward at the middle of the group. Her upright pose provides an axis around which the others sway."),
sp(.8,.2,.14,"Threads of light","Fine loops pass from hand to hand above their heads. They suggest the bond that holds the constellation together."),
sp(.12,.18,.14,"Swirling sky","Spiral clouds curl around the upper edge. Such flowing lines are a signature of Vedder's decorative style."),
sp(.92,.9,.07,"Star","A bright point shines near the lower corner. It recalls that these dancers are also lights in the night sky."))

add(13184,"When Julian Alden Weir saw the Impressionist exhibition of 1877 in Paris, he called it worse than a chamber of horrors. Twenty years later, working in the Connecticut countryside, he had embraced its methods under the influence of friends such as Theodore Robinson.\nInspired too by Japanese woodblock prints, he took a modern subject, a newly built iron bridge with its red priming still showing, and glimpsed it through a screen of branches above the water, in soft broken colour.",
sp(.45,.2,.22,"Red truss","The criss-crossed iron framework glows orange red against the greens. A piece of engineering becomes the main source of colour and pattern."),
sp(.55,.42,.1,"Stone pier","A pale upright support carries the span. Its solid shape steadies the shimmering surface around it."),
sp(.15,.6,.18,"Screen of trees","Slender trunks and leaves cross the foreground. This framing device reflects the artist's study of Japanese design."),
sp(.55,.78,.22,"River","Reflections of bridge and foliage are broken into small strokes. Water and air are painted with the same delicate touch."))

add(13211,"Théodore Duret, a Paris collector and critic born in 1838, was an early champion of Courbet, Manet and the Impressionists. He posed for this portrait in Whistler's London studio in 1883.\nHe asked to be painted in formal evening dress, and the artist suggested that he also hold a pink domino, a masquerade cloak, over his arm. The title presents the work as an arrangement of flesh colour and black, placing harmony of tones on a level with likeness.",
sp(.45,.14,.1,"Head","The bearded face is painted with restraint and looks directly out. It is the darkest and firmest accent at the top of the figure."),
sp(.62,.55,.16,"Pink domino","The soft cloak hangs in loose folds from his arm. It supplies the flesh colour of the title and breaks the severity of the black suit."),
sp(.57,.42,.07,"Red fan","A closed fan makes a small stroke of bright red. It is the sharpest colour in an otherwise muted scheme."),
sp(.3,.57,.09,"Top hat","A black hat is held low in the other hand. It completes the formal dress and balances the pale cloak opposite."))

add(13223,"Whistler, a progressive American painter living abroad, is linked with the idea of art for art's sake, which set form above story. Yet his subjects could be as daring as his subtle harmonies of colour.\nThis picture, painted between about 1870 and 1880, shows Cremorne Gardens, a public pleasure ground near his home and studio in Chelsea that was popular for evening entertainment. Figures in fashionable dress drift and gather in a long, dim frieze, suggested rather than described.",
sp(.36,.65,.09,"Woman in dark dress","One figure with a pale train stands out near the centre left. A few strokes catch her posture among the crowd."),
sp(.57,.62,.12,"Gathering","A cluster of visitors stands close together. Their forms overlap and dissolve, as they would in failing light."),
sp(.3,.2,.25,"Foliage","A broad band of muted green runs across the top. It sets the scene in a garden with very little detail."),
sp(.7,.87,.3,"Open ground","A wide, warm expanse lies in front of the figures. The thinly applied paint leaves this area almost empty."))

add(14472,"Seymour Joseph Guy, born in England, settled in New York in 1854. The financier Robert Gordon, a founding trustee of the Metropolitan Museum, commissioned this lively picture of his family in their dining room in 1866.\nThree children compete for a small bunch of flowers held high, while a fourth seeks comfort in the mother's lap. The room around them, with its chandelier, carved furniture and walls crowded with gilt frames, records the taste of a prosperous collector.",
sp(.34,.55,.13,"The contest","An older boy holds the flowers out of reach as the others stretch for them. The raised arms make the focus of the whole scene."),
sp(.63,.68,.11,"Mother and child","Seated by the table, the mother holds the youngest close. This calm pair offers a tender contrast to the noisy game."),
sp(.87,.3,.16,"Picture wall","Gilded frames cover the wall from floor to cornice. They display the family's collection and cultivated interests."),
sp(.47,.3,.12,"Chandelier","A large lamp hangs above the table with antlers mounted beyond. Such furnishings are painted with exact and patient detail."))

add(14826,"Thomas Sully, established in Philadelphia as one of the finest portrait painters in the United States, made this portrait in 1838 of the young Queen Victoria at the time of her coronation. It is regarded as the high point of his career.\nThe queen mounts the steps toward the throne and turns to look back over her shoulder. The crown, bare shoulders, heavy robe and rich red setting combine royal ceremony with the freshness and grace of a young woman.",
sp(.55,.23,.08,"Backward glance","She turns her head to meet the viewer's eye with a calm, direct look. The pose gives an official portrait unusual intimacy and movement."),
sp(.56,.2,.05,"Diadem","A small jewelled crown glitters on her dark hair. It identifies her rank at once without any heavy display."),
sp(.3,.65,.18,"Robe","A long mantle trails down the steps in deep shadow and red. Its great sweep makes the slight figure seem stately."),
sp(.75,.55,.14,"Throne","A gilded seat stands above the steps in the dim interior. She is shown in the act of ascending to it."))

add(14931,"The subject of this portrait of 1907 is Rebecca Whelen, daughter of a trustee of the Pennsylvania Academy of the Fine Arts, where Thomas Anshutz taught for more than thirty years.\nThe elegant woman at leisure, often linked with a fragile flower, was a familiar theme of late nineteenth-century art. Anshutz draws on it but gives his sitter a thoughtful presence. Leaning back in a great sweep of rose pink silk against a dark interior, she herself becomes the rose.",
sp(.66,.15,.11,"Face","She rests her head against her hand and looks outward with a serious, self-possessed air. There is intelligence here as well as grace."),
sp(.35,.62,.28,"Pink gown","Layers of ruffled silk cascade to the floor in vivid, confident strokes. Their flower-like fullness explains the title."),
sp(.62,.48,.08,"Hands","Her hand lies in her lap amid the folds. The relaxed gesture contrasts with the tension of the slanting pose."),
sp(.3,.9,.25,"Patterned carpet","A rich rug lies beneath the hem. Its broken colours support the gown without competing with it."))

add(15986,"This miniature shows Rebecca Brewton, born in 1737, who in 1758 became the second wife of Jacob Motte of South Carolina. It was painted about that time by Jeremiah Theus, the leading portrait painter of colonial Charleston.\nThe sitter had long been identified as Motte's first wife. In its oval gold mount, the small likeness shows her with dark hair dressed with ornaments, a long curl on the shoulder, and a blue gown with white lace against a grey-green ground.",
sp(.45,.34,.14,"Face","Fine stippled touches model a smooth, pale complexion and dark eyes. The delicate handling suits a picture meant to be held close."),
sp(.52,.17,.14,"Hair ornaments","Small jewels or flowers are set along the dark hair. They suggest that she is dressed for a special occasion."),
sp(.62,.8,.15,"Blue gown","A deep blue dress edged with white lace wraps the shoulders. It provides the strongest colour in the miniature."),
sp(.5,.04,.12,"Gold mount","A pierced gold rim surrounds the oval. The loops at the sides show that it could be worn as a piece of jewellery."))

add(16687,"Rembrandt Peale painted his children Michael Angelo and Emma Clara around 1826. Studies of French Neoclassical painting during a stay in Paris from 1808 to 1810 had helped him to move beyond the British manner that he had learned from his father, the portraitist Charles Willson Peale.\nThe result shows in the brilliant colour, warm flesh and controlled light. The brother leans protectively over his seated sister, and their two heads form a graceful diagonal against a soft, dark background.",
sp(.42,.27,.13,"Brother","With tumbled dark curls and a wide white collar, he tilts his head toward us. The pose gives the group its gentle movement."),
sp(.62,.55,.12,"Sister","She sits upright and looks out with large, thoughtful eyes. The light falls most clearly on her face."),
sp(.55,.84,.16,"Red drapery","A glowing red velvet lies across her lap. Its sheen shows the painter's delight in rich materials."),
sp(.9,.66,.09,"Resting hand","The boy's hand rests on the back of the chair. It encircles the pair and suggests affection and care."))

X='''11133 3|Homer contrasts his exhaustion with the upright bearing of the others.
11137 2|The spray rises as a pale wall behind the small group of travellers.
11137 3|Homer knew such craft well from his own trips into the Canadian wilds.
11232 3|The broad distance gives a feeling of space and settled order.
11234 2|The pale tones are applied thinly and allowed to blend into one another.
11234 3|It gives the eye a calm place to rest below the flowering trees.
11265 2|Its glow is the warmest accent in this corner of the room.
11269 2|Its brilliant colour stands out sharply against the dark background of the room.
11302 1|The crowd of figures stretches far back toward the foot of the hills.
11302 2|Their horses prance and turn, adding movement to an orderly scene.
11310 3|The details here reward a close and leisurely look from the viewer.
11325 2|They break the smooth gradation and give the sky a sense of depth.
11325 3|Below it the water stretches away without any sign of human life.
11396 1|The shoreline curves gently and leads the eye toward the open sea.
11396 3|The mood is one of complete stillness at the close of a day.
11448 0|The light falls strongly on the brow, nose and cheek.
11448 1|Its warmth links the head with the brown tones of the ground behind.
11448 3|The simplicity of the setting was well suited to a portrait for colleagues.
11722 1|The colour is delicate and fresh even on such a tiny surface.
11722 2|Its crisp folds are picked out with fine touches of white.
11745 1|The calm, level gaze gives the child an unexpectedly grown-up manner.
11797 1|The exercise of showing and correcting work is at the heart of the scene.
11797 2|The canvas before the painter shows only faint beginnings of a design.
11797 3|It reminds us of the classical learning that artists were expected to acquire.
11867 0|His pale clothing stands out against the blue of the uniforms behind.
11867 1|The line of riders fills the upper part of the canvas from side to side.
11867 2|They give the ground a vivid, shimmering quality under the fierce sun.
11867 3|It lies in the path of the horses, a silent reminder of danger.
11934 1|Hedges and lines of poplars divide the land into quiet horizontal strips.
11934 2|The fresh colour brings the nearest part of the view sharply forward.
11934 3|The high placing of the horizon leaves most of the canvas to the land.
12052 1|They also give a sense of the great weight that must be held back.
12074 0|The effort is shared, in a rhythm that had changed little over the centuries.
12074 2|Its shape anchors one side of a composition full of movement.
12074 3|They lie across the foreground and almost dissolve into pure brushwork.
12600 0|The face is solidly modelled and gives a convincing sense of individual presence.
12600 1|The fingers are interlaced, a detail that is drawn with evident care and attention.
12600 3|The warm colour dominates the portrait and sets off the white linen.
12670 0|The powdered wig and lace complete an appearance of courtly refinement.
12670 1|The portrait was meant to impress and to commemorate an important occasion.
12670 2|The pen is poised as if the sitter has just paused to look up.
12670 3|It was common in portraits of men of rank to include such a sign of ancestry.
12674 1|The great plumes reflect the height of fashion in the seventeen-nineties and catch the eye at once.
12674 2|The floral sprigs are dabbed on with lively and economical touches.
12674 3|Their warm brown bindings contrast with the pale silk of the gown.
12693 1|The sweetness of his expression was much admired by those who saw the portrait.
12693 2|The animal's dark coat also provides a strong base for the group.
12693 3|It was a type of object often found in grand portraits of the period.
12800 0|His dark shape stands out clearly against the pale sky behind him.
12800 1|Their bright clothing forms a lively accent among the grey rocks.
12800 2|Hikers were drawn there in growing numbers during the painter's lifetime.
12800 3|The delicate tones show the painter's close attention to effects of light.
12822 0|Trumbull relied on his own memory of the man from their time together.
12822 2|It adds a sense of action and purpose to the standing pose.
12822 3|The distant view gives the figure a commanding height above the landscape.
12828 0|His companions have fled, and he faces his attackers almost alone.
12828 1|Their gesture of compassion was central to the story the painter wished to tell.
12828 2|The bright glare throws the figures into strong relief against the night.
12842 0|Their upright strokes break the long horizontals of water and land.
12842 1|The reflections are barely indicated and add to the feeling of calm.
12842 2|Nothing disturbs the gentle succession of level bands across the canvas.
12842 3|The high horizon leaves only a modest strip for this soft northern sky.
12929 0|Its great size in the upper corner gives the composition a strong diagonal.
12929 1|She is the calm and elegant centre of this patriotic allegory.
12929 2|Both were familiar symbols to American buyers of the period.
12929 3|The idea was borrowed directly from the print on which the painting is based.
13052 2|Their ordered ranks show the taste for symmetry of the French royal garden.
13052 3|The soft light over the scene unites the many separate details.
13070 0|Her gaze is turned upward, and her drapery falls in long straight folds.
13070 1|The lines also link the separate figures into one continuous and graceful design.
13070 2|The curving shapes echo the movement of the dancers and their flying garments below them.
13070 3|The small touch of light balances the glow at the top of the picture.
13184 0|The bright underpaint interested the artist more than the finished grey coat would have done.
13184 1|Its pale stone is one of the few firm and solid vertical shapes to be seen in the picture.
13184 2|The leaves and branches are so freely painted that they almost veil the subject beyond them.
13184 3|The high viewpoint removes the sky and fills the canvas with colour.
13211 2|Whistler balanced this dark shape carefully against the pale background and floor.
13211 3|Its small size belies its importance to the whole arrangement of tones.
13223 0|She moves alone, apart from the closer groups on either side.
13223 1|Faces are left vague, so that the mood of the evening matters more than any individual.
13223 2|The dim green suggests the leafy setting of an outdoor resort at dusk.
13223 3|The empty space throws the line of figures into relief.
14472 1|Her relaxed pose suggests that such lively games were a familiar part of family life.
14472 2|The pictures reflect the growing enthusiasm of wealthy New Yorkers for collecting works of art.
14472 3|The painter took evident pleasure in every gleam of glass and metal.
14826 1|The jewels are painted with a few bright touches that catch the light against the dim background.
14826 2|The deep colour and soft handling show the influence of British portrait painting.
14826 3|The setting gives the sense of a great ceremonial moment about to unfold.
14931 0|The pale light on her features draws the eye across the dark room.
14931 1|The long diagonal of the body gives the composition its unusual energy and poise.
14931 2|The painter renders them with much the same care as the face.
14931 3|The warm reds and browns of the weave echo the colour of the silk.
15986 0|The painter gives her a calm and dignified air suited to a new bride.
15986 1|The careful arrangement was in keeping with the fashion of prosperous colonial society.
15986 2|The soft fabric is suggested with loose, liquid strokes of watercolour.
15986 3|Such settings turned a portrait into a treasured personal keepsake.
16687 0|His direct gaze is one of the most striking features of the picture.
16687 1|Her calm, upright pose provides a still centre for the composition of the two children.
16687 2|The strong red sets off the white of her dress and the dark ground behind.
16687 3|The gesture draws the two children together into one compact and balanced shape.'''
for line in X.split('\n'):
    a,t=line.split('|'); i,k=a.split()
    N['MET'+i]['spots'][int(k)]['d']+=' '+t
Y='''11116|Homer paints the occasion with dignity and sober attention.
11130|It is now counted among the finest of his late seascapes.
11133|Its plain honesty set it apart from scenes of battle glory.
11137|The result feels immediate, dangerous and intensely observed.
11140|The scene is bright, energetic and full of movement.
11232|It is a landscape of reassurance after years of loss.
11234|The result is closer to reverie than to description.
11265|It is an affectionate picture of ordinary island life.
11269|The portrait is direct, gentle and full of quiet charm.
11302|It celebrates the authority of the young republic.
11310|The result is one of the calmest images of a famous river.
11323|It is a gentle picture of summer leisure.
11325|Few works of its time are so simple or so bold.
11396|It is among the most serene of his harbour scenes.
11448|The likeness is frank and unpretentious.
11722|It is a fine example of the Peale family's skill in small portraiture.
11745|The picture is bright, orderly and precise.
11797|It is a landmark in the history of American art.
11867|The scene is vivid and full of dust and motion.
11934|It is both a record of a place and a study of atmosphere.
12052|It is a remarkable image of labour and light.
12074|The canvas has the freshness of a moment seen.
12600|It set a new standard for portraiture in New England.
12670|It is one of the most colourful works of Stuart's American years.
12674|The companion portraits make a brilliant pair.
12693|The painting is both a likeness and an ideal of family devotion.
12800|The mood is at once cheerful and faintly uneasy.
12822|It remains a memorable image of the Revolution.
12828|The artist regarded such heroic history as his highest ambition.
12842|The effect is hushed and subtle.
13052|It offered a journey abroad without leaving home.
13070|The effect is airy, rhythmic and dreamlike.
13184|The painting marks a fresh start in his art.
13211|The result is elegant, spare and quietly witty.
13223|The mood is that of a warm evening half remembered.
14472|It is a vivid glimpse of family life in a wealthy home.
14826|It is one of the most graceful royal portraits painted by an American.
14931|The painting is at once elegant and searching.
15986|It is a refined example of a rare form in Theus's work.
16687|The picture shows a father's affection and a painter's ambition.'''
for line in Y.split('\n'):
    i,t=line.split('|'); N['MET'+i]['about']+=' '+t

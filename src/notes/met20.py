N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def add(i,about,*spots):
    N['MET%d'%i]=dict(src=[["The Metropolitan Museum of Art: object %d"%i,"https://www.metmuseum.org/art/collection/search/%d"%i]],about=about,spots=list(spots))

add(37913,"Bishen Singh is shown here as a young man, standing on a strip of grass against a plain blue-grey sky. The portrait was painted in Rajasthan around 1780, with an inscription naming the sitter along the red upper border.\nHe holds a flower near his face and rests the other hand on a tall staff, in the formal profile used for princely likenesses. The most striking feature is the full, transparent white robe that spreads around his legs and shows the coloured garment beneath, painted with very fine white lines.",
sp(.5,.4,.08,"Profile and turban","The face is drawn in strict side view beneath an orange turban. This formula gave a clear and dignified likeness and had been used by Indian court painters for generations."),
sp(.45,.68,.16,"Transparent robe","The muslin skirt fans out in a wide cone. Very fine cotton of this kind was a celebrated Indian luxury, and painters delighted in showing it."),
sp(.55,.42,.06,"Flower","A small blossom held to the nose signals taste and refinement. The gesture appears in countless portraits of rulers and nobles in India."),
sp(.73,.24,.09,"Doves","White birds flutter in the upper corner above a band of rolled clouds. They enliven the broad empty sky that isolates the figure."))

add(74673,"This late eighteenth-century Indian sheet shows lovers returning to a palace. It is largely a drawing, with only patches of colour laid in, and so reveals how a painter planned a composition before finishing it.\nDomes, balconies and a long flight of steps are ruled out in line, while the couple appear near the bottom. Such unfinished works are valuable for what they show: the architecture was often constructed first, and colours were tried or noted in places before the whole surface was painted.",
sp(.3,.66,.11,"The couple","The two figures walk close together at the foot of the buildings. Their linked movement carries the story within the carefully drawn setting."),
sp(.55,.3,.18,"Domes and pavilions","Rounded roofs and arched openings are sketched one behind another. They describe a large palace and give the artist a framework for the colour."),
sp(.66,.72,.15,"Stairway","Diagonal lines form steps rising into the building. The strong slant leads the eye from the lovers towards their destination."),
sp(.35,.25,.09,"Colour tests","A yellow disc and scattered washes interrupt the drawing. Painters noted colours in this way to guide the finishing of the work."))

add(37811,"In this late seventeenth-century Indian painting two demons struggle over the limb of an animal in the foreground, while elegantly dressed people stand among rocks and trees behind them.\nDemons in Indian painting are given horns, wild hair, tusks and vivid skin, in deliberate contrast to the composed profiles of gods and heroes. The scene probably comes from an illustrated story. The landscape of lilac boulders, dense foliage and a narrow sky shows the influence of Mughal painting on the courts that commissioned such work.",
sp(.42,.72,.12,"Orange demon","The horned creature grips one end and leans back. Its twisting pose gives the fight an energy missing from the still figures above."),
sp(.77,.72,.12,"Blue demon","A dark blue opponent with a mane of spikes pulls the other way. Painters enjoyed inventing such monsters, with features drawn from several animals."),
sp(.55,.4,.18,"Onlookers","Richly dressed figures stand calmly in the middle distance. Their poise sets off the violence and suggests they are central to the tale."),
sp(.5,.17,.2,"Rocks and groves","Rounded stones and leafy trees are packed up to a high horizon. Small white birds and buildings add depth."))

add(37934,"This leaf from a Mahabharata, the great Sanskrit epic, was painted in the first half of the nineteenth century. It shows a royal hunt, with a tiger, elephants and other creatures tumbling across the page among hunters and riders.\nThe bold outlines, flat red and ochre colour and crowded surface belong to a popular narrative style used for series that could be shown while a story was recited. In the epic, kings' hunts often lead to unforeseen meetings or curses that set later events in motion.",
sp(.8,.55,.15,"The tiger","A great striped animal rears across the right side. Its size and bright pattern make it the climax of the composition."),
sp(.3,.55,.13,"Elephants","Grey elephants with waving trunks crowd into the action. They served as mounts and beaters in royal hunting parties."),
sp(.55,.68,.11,"Hunters","Figures in patterned clothing grapple with the animals at close range. The overlapping bodies leave hardly any empty space."),
sp(.8,.14,.13,"Mounted archer","A dark-skinned figure above takes aim from on high. The placing of the rider frames the upper edge of the struggle."))

add(39894,"Amar Singh II, ruler of Mewar, stands with the women of his household outside a picture hall at Rajnagar. The work of about 1707 to 1708 is attributed to the Stipple Master, who had served him since he was a prince.\nThe artist was named for his delicate technique of building form with tiny dots. In many of his paintings the ruler appears bare to the waist. Here walls, gardens of cypresses and a foreground with birds and dogs are arranged in clear horizontal bands.",
sp(.48,.7,.09,"Ruler and companions","Small elegant figures meet in the open court. The painter keeps them light and fine against the warm ground, so that posture becomes their main expression."),
sp(.35,.3,.14,"Cypress garden","Tall dark trees alternate with fences and figures. The formal garden was a setting for leisure within the protected quarters of the palace."),
sp(.87,.86,.1,"Peacock","A peacock spreads its tail in the corner, with other birds nearby. Peacocks are common in Rajput painting as signs of beauty and the rainy season."),
sp(.12,.87,.11,"Dogs","Slender hounds rest at the lower left. The royal animals are observed with the same patience as the architecture."))

add(37880,"This drawing of about 1660, perhaps from Aurangabad in the Deccan, shows an encampment of yogis. Ascetics with long matted hair and beards sit and recline in a loose circle, with bowls, pots and staffs about them.\nIndian and Mughal artists were fascinated by holy men who had renounced ordinary life, and drew them with close attention to lean bodies and individual faces. Delicate line with only slight colour lets each figure be read clearly, like a gathering of separate studies on one sheet.",
sp(.52,.22,.14,"Central ascetic","A bearded figure with piled hair sits cross-legged facing us. The frontal pose and position suggest a teacher among disciples."),
sp(.18,.4,.14,"Companions","Another elder turns in profile, absorbed in talk or thought. Each face is given its own character rather than a repeated type."),
sp(.5,.55,.16,"Fire tongs and vessels","Long implements and pots lie on the ground. They are the few belongings of wanderers who keep a sacred fire."),
sp(.4,.75,.14,"Young follower","A small figure sits among the elders. Boys were received into such groups and trained by senior members."))

add(58451,"A raja sits smoking a hookah on a terrace in this painting from the Punjab Hills made around 1690 to 1710. He leans against a striped bolster on a bright yellow flowered carpet, holding the long pipe.\nPortraits of rulers at their ease were a favourite subject of the hill courts. The composition is divided into simple bands of carpet, balustrade, pale green ground and a sky with curling clouds, so that the figure and the looping tube of the hookah stand out with great clarity.",
sp(.46,.45,.11,"The raja","The profile face with beard and turban is modelled delicately. The relaxed but upright posture conveys authority without any throne or weapon."),
sp(.7,.5,.13,"Hookah pipe","The long flexible tube curves from the mouthpiece down to the vessel. It draws the eye and links the sitter to the objects beside him."),
sp(.73,.77,.09,"Water vessel","The base of the pipe rests in a red dish. Smoke is cooled by passing through water, and fine vessels were valued possessions."),
sp(.45,.75,.18,"Flowered carpet","A rich yellow textile with a regular floral pattern fills the floor. It is seen as if from above to show its design fully."))

add(37837,"This is a leaf from a Kalpasutra, a sacred book of the Jains that tells the lives of the Tirthankaras, the teachers who show the way to liberation. It was made around 1490 in western India.\nBlocks of text are written on a red ground, and the margins and central band are filled with small performers, dancers and musicians, among flowering ornament. Wealthy Jain patrons commissioned lavish copies as acts of merit and gave them to temple libraries, where many survived.",
sp(.25,.5,.18,"Written text","Lines of script on deep red fill the panels. Precious colours turned the copying of scripture into an offering as well as a means of reading."),
sp(.48,.5,.07,"Dancer in the band","A small figure moves within the narrow central strip. Celestial performers celebrate the great events in a Tirthankara's life."),
sp(.05,.5,.08,"Margin figure","Another performer stands at the edge of the page. These lively poses show the artist's knowledge of dance."),
sp(.6,.12,.14,"Floral border","A repeated pattern of leaves and blossoms runs along the top and bottom. Such ornament was influenced by imported textiles and manuscripts."))

add(74985,"This folio from a fifteenth-century Kalpasutra made in Gujarat shows the birth of Mahavira, the twenty-fourth Tirthankara of the Jains. Queen Trisala reclines on a jewelled bed with the baby in her arm while a handmaid fans them.\nThe scene appears in every illustrated copy of the book. Above, in the canopy, is a smokeless fire or sun, an emblem of purity and one of the auspicious signs that had foretold the birth. Flat colour and sharp profiles are typical of western Indian painting.",
sp(.3,.48,.17,"Mother and child","The queen rests on her side and curves around the newborn. The sweeping line of her body is the largest shape on the page."),
sp(.82,.4,.1,"Handmaid","An attendant waves a fan from the foot of the bed. Her smaller size keeps attention on the mother and child."),
sp(.5,.15,.15,"Canopy","Tiled bands and a central emblem roof the chamber. The architecture shows the birth taking place in a royal house."),
sp(.82,.35,.07,"Projecting eye","In faces seen from the side, the far eye extends beyond the outline. This striking convention identifies the style at once."))

add(74997,"This folio from a fifteenth-century Kalpasutra shows twenty of the Tirthankaras, the Jain teachers who have crossed the stream of rebirth and shown others the way. They sit in rows, one like another, in the posture of meditation.\nThe repetition is deliberate. Each has attained the same perfect detachment, so the painter does not give them individual character. Gold-toned bodies, red and blue grounds and ornaments arranged with regularity turn the page into an object of devotion as much as an illustration.",
sp(.5,.12,.2,"Top row","Four seated figures face forward with hands resting in the lap. Stillness and symmetry express a mind free from attachment."),
sp(.5,.5,.2,"Matching figures","Nearly identical bodies are repeated in the middle rows. Tirthankaras are often told apart only by emblems or inscriptions."),
sp(.3,.67,.1,"Ornaments","Crowns, earrings and necklaces adorn the figures, as images in some Jain temples are dressed for worship."),
sp(.5,.86,.2,"Ruled rows","Horizontal bands separate the groups like shelves. The strict order helps the eye count and contemplate them."))

add(74980,"This folio from a fifteenth-century Kalpasutra shows King Siddhartha, father of Mahavira, bathing. The Jain text describes the king's daily exercise, bath and dressing before he holds court and hears the meaning of his queen's dreams.\nHe sits while a servant attends him beneath a fringed canopy. The figures are drawn with the conventions of western Indian painting: broad chests, narrow waists, sharp noses and the far eye projecting from the profile, all in gold, red and blue.",
sp(.3,.55,.17,"The king","The bearded ruler sits with loose hair and one arm raised. His large size and central weight mark him as the principal person."),
sp(.72,.55,.15,"Attendant","A figure in patterned cloth stands close and tends to him. Courtly ritual is shown as orderly and dignified."),
sp(.5,.2,.22,"Fringed canopy","Rows of hanging tassels and a patterned band stretch overhead. They indicate a royal interior without drawing walls or floor."),
sp(.42,.88,.14,"Vessels","Pots and a stand are placed below the seat. They provide the water and ointments needed for the bath."))

add(819646,"This folio from a Bhagavata Purana series was painted in Nepal between about 1775 and 1800. The Purana recounts the life of Krishna and is one of the most loved sacred books of Hinduism.\nA walled city with tiered temple roofs, red palaces and crowded courts stands beside water on which boats carry passengers. The painter presents it from a high viewpoint so that many events can be seen together, and the architecture recalls the towns of the Kathmandu valley. Text in Devanagari runs along the upper border.",
sp(.5,.38,.22,"The city","Shrines, halls and houses are packed within zigzag walls. The dense buildings express the splendour of a divine capital through forms the artist knew."),
sp(.5,.55,.12,"Gathering","A crowd sits together in a courtyard. Narrative series of this kind move from episode to episode within one continuous setting."),
sp(.5,.82,.2,"Boats","Small craft with canopies travel along the water at the bottom. Rippling lines indicate the current around them."),
sp(.5,.07,.2,"Script","Lines of text identify the passage being illustrated, so that the page could accompany reading or recitation of the story."))

add(819647,"This page belongs to the same kind of Nepalese Bhagavata Purana series, painted in the last quarter of the eighteenth century. A procession leaves a city on the left while, on the right, a mass of rocks and trees rises beside a wide expanse of water.\nHorses, a wheeled chariot and walkers move along the lower edge. The mountains are built up from rounded, patterned shapes, an imaginative way of painting rock that developed from Indian and Tibetan traditions and gives the landscape a life of its own.",
sp(.2,.5,.14,"City edge","Tall white and red buildings with balconies mark the point of departure. Faces and figures appear at the openings."),
sp(.3,.77,.18,"Chariot and horses","The travellers move in a close line with wheels and prancing animals. Krishna's journeys by chariot are among the key moments of the Purana."),
sp(.75,.6,.2,"Patterned mountains","Boulders in several colours pile up like bubbles, with trees among them. Each is filled with fine strokes."),
sp(.37,.25,.11,"Two great trees","A pair of rounded trees stands alone against the water. Their scale makes them a landmark between town and wilderness."))

add(37848,"This page comes from a famous dispersed manuscript of the Bhagavata Purana painted around 1520 to 1530, a landmark of early Indian painting before the Mughal period. It shows Nanda, Krishna's foster father, and Vasudeva, his true father, in conversation among companions.\nThe scene is divided into registers: men seated and standing above, a great curving cart or frame in the middle, and a strip of water with lotuses and birds below. Flat red and green grounds and sharp profiles give it great energy.",
sp(.3,.25,.16,"The meeting","Figures with white turbans face each other and gesture. Speech is shown by poses and hands, since the faces follow one strong type."),
sp(.75,.25,.18,"Companions","Further men stand against green and red grounds under a wavy sky line. Colour blocks separate the groups like panels."),
sp(.5,.62,.22,"Curving forms","Long red and yellow shapes cross a dark ground filled with flowers. Such bold design makes objects into ornament."),
sp(.5,.9,.22,"Lotus water","A border of lotus blooms and birds runs along the foot. It may stand for the river that figures in the story."))

add(37946,"The Bhagavata Purana tells how the hundred-headed serpent Kaliya poisoned the river Yamuna. Krishna was at first caught in its coils, then sprang free and trapped the snake beneath his foot until it submitted to him.\nThis page of about 1785, by a painter of the generation after Manaku and Nainsukh, shows the moment of victory. Kaliya's wives rise from the water to plead for their husband's life, while cowherds and villagers watch anxiously from the bank among trees.",
sp(.37,.5,.11,"Krishna","The blue god in a yellow garment dances lightly on the serpent. His ease contrasts with the fear around him and shows his divine power."),
sp(.18,.55,.13,"Serpent wives","Women with coiling tails surround him with joined hands. Their prayer moves Krishna to spare Kaliya and banish him to the ocean."),
sp(.77,.28,.15,"Villagers","A crowd on the shore leans forward with raised arms. Their alarm and wonder give the viewer a place in the scene."),
sp(.45,.3,.17,"Curving water","The river sweeps across the page in grey with fine ripples. Its dark expanse isolates the struggle from the green bank."))

add(37850,"This page from a Bhagavata Purana manuscript of about 1540 shows Bhima killing King Jarasandha. Jarasandha had been born in two halves that were joined together, and could only be destroyed by being separated again. Krishna, who accompanied Bhima, showed him how.\nThe story is told in two registers against red grounds, with the fighters repeated. The painting belongs to the vigorous early Rajput manner, with flat colour, patterned textiles and lively profiles, and a line of text across the top.",
sp(.6,.33,.14,"Wrestling","In the upper band the two opponents grapple. The patterned garments help to follow which figure is which through the episodes."),
sp(.83,.35,.1,"Krishna watching","A dark blue figure stands at the side. His presence and advice make the victory possible."),
sp(.55,.75,.17,"The final moment","The lower band repeats the combat at its end. Continuous narrative lets one page show both the struggle and its outcome."),
sp(.2,.3,.11,"Palace chamber","A green room with seated figures occupies the upper corner. It sets the contest within a royal city."))

add(858236,"Venkateshvara, the Lord of the Hill, is the form of Vishnu worshipped at Tirupati in southern Andhra Pradesh, where his temple stands on a ridge of seven hills. He is revered as the one who relieves suffering in the present age.\nThis painting of the late eighteenth century, from the local Tirupati school, shows him richly jewelled under a tall conical crown, flanked by two consorts including Lakshmi. Such images let pilgrims carry home the sight of the deity they had visited.",
sp(.5,.14,.12,"Tall crown","The towering jewelled headdress is a defining feature of this form. Gold ornament and raised details give it the look of the temple image."),
sp(.5,.45,.17,"Lord of the Hill","The blue god stands strictly frontal, holding his attributes. A direct exchange of sight between deity and worshipper is central to Hindu devotion."),
sp(.18,.68,.11,"Consort","One goddess stands at his side, turned towards him. Her smaller size expresses devotion and the order of the shrine."),
sp(.82,.68,.11,"Second consort","The other goddess balances the composition. The symmetry reflects the arrangement of figures in temple worship."))

add(858237,"Krishna as Rajagopalaswamy, king of the cowherds, is a form much worshipped in southern India. This late eighteenth-century painting comes from the Tirupati school, which made devotional images for pilgrims.\nThe god stands in a relaxed pose beneath a pointed arch, adorned with jewels, garlands and flowing cloth, with a small figure of a devotee or consort beside him. Strong outlines, deep reds and gilded ornament reflect the style of southern temple painting and of the bronze images carried in procession.",
sp(.47,.3,.12,"Youthful face","Large eyes look directly out of a calm face. The frontal gaze invites the worshipper to meet the god's glance."),
sp(.5,.6,.18,"Jewels and garlands","Layers of ornament and swinging cloth cover the body. Dressing images splendidly is part of temple service."),
sp(.22,.55,.1,"Flower and staff","Attributes held at the side help identify the form of the god, who in this aspect is a cowherd and a king together."),
sp(.83,.75,.11,"Small companion","A much smaller figure stands close by, ornamented in similar fashion. Difference in scale shows the order of holiness."))

add(38023,"This folk painting of 1725 shows a man seated cross-legged on a throne between two women. One offers small cups on a tray and the other holds a large curved object like a horn or fan.\nThe blue ground, firm black outlines and simple bright colours are quite unlike the refined court miniatures of the same century. Paintings of this direct kind were made for local patrons, often in series that accompanied stories, and a line of script across the top identifies the scene.",
sp(.55,.45,.13,"Seated man","He wears a ridged cap and patterned coat and raises one hand. The throne and frontal legs mark him as the person of honour."),
sp(.25,.45,.12,"Offering","The woman on one side presents cups. Serving refreshment to a lord or guest is a familiar act of hospitality."),
sp(.8,.4,.11,"Attendant","The second woman balances the composition, holding a tall curved form. Both figures turn their faces towards the centre."),
sp(.45,.1,.2,"Script","Writing along the upper edge labels the picture. It would have guided someone using the page to tell a story."))

add(37924,"This double-sided sheet of the mid to late nineteenth century carries, on this face, a standing man holding a leafy sprig. Small labels in Sanskrit are written beside him, and red dots are placed at points on his body.\nSuch marked figures were used to illustrate systems of knowledge, linking parts of the body with deities, sounds or powers in ritual and astrological practice. The drawing is in fine black outline on a yellow square, with the clarity of a diagram rather than a portrait.",
sp(.52,.45,.13,"Marked points","Red spots on chest, limbs and feet indicate particular places on the body. The labels nearby connect them with names."),
sp(.57,.26,.07,"Leafy branch","The figure holds up a sprig with pointed leaves. It may be an attribute that helps identify the subject."),
sp(.5,.13,.14,"Heading","A short line in Devanagari script above the figure gives the subject of the page, as in a manual."),
sp(.5,.65,.12,"Costume","A flared tunic and striped trousers follow the dress of the period. The outline is drawn with a steady, even line."))

add(898963,"Shiva sits on his bull Nandin in this Kalighat painting from Kolkata, made in the late nineteenth century. Kalighat painters worked near the temple of the goddess Kali and sold quick, inexpensive pictures to pilgrims.\nUsing watercolour on paper, they built forms with sweeping brushstrokes shaded along one edge, against a plain ground. Here the pale god with matted hair, snakes and a tiger skin fills the sheet, and the dark patches of the bull provide a lively support.",
sp(.5,.25,.12,"Matted hair","Coiled locks with a serpent mark Shiva as the great ascetic. The holy river Ganga is said to have been caught in his hair."),
sp(.5,.6,.14,"Tiger skin","The striped yellow pelt around the hips is his traditional garment, a sign of mastery over wild forces."),
sp(.3,.68,.14,"Nandin","The bull turns its head with a large eye. It is Shiva's mount and devoted attendant, often placed at the entrance of his temples."),
sp(.5,.45,.12,"Shaded brushwork","Soft tones deepen along the contours of chest and arms. This rapid modelling is the signature of the Kalighat manner."))

add(849485,"This early lithograph of 1856 by Becharam Das Dutta, a printmaker active in Kolkata, shows a passage from the Bhagavata Purana. Krishna and his brother Balarama are leaving their adopted village of Vrindavan for Mathura, where Krishna will kill the usurping king Kamsa.\nThe village women, who loved him dearly, lament his departure, some raising their arms and one lying before the chariot. The printed outlines were coloured by hand, bringing lively and affordable religious pictures to a wide public.",
sp(.17,.52,.11,"The departing brothers","The two sit in the chariot beneath a tall striped canopy. The blue skin of Krishna distinguishes him from his fair brother."),
sp(.77,.55,.15,"Grieving women","A group with raised hands and bowed heads stands beside the road. Their sorrow at parting became a great theme of devotional poetry."),
sp(.62,.87,.17,"Fallen woman","One lies on the ground before the wheels, as if to prevent the journey. It is the most dramatic gesture in the print."),
sp(.3,.25,.17,"Red roof and flags","The domed top of the chariot with streaming pennants rises high. Broad hand-applied colour makes it the brightest shape."))

add(898961,"Kalighat painters in Kolkata liked this story from the love of Radha and Krishna. Their meeting is about to be discovered by Radha's husband, Ayanaghosha. Unable to escape in time, Krishna turns himself into the goddess Kali, so that the husband finds his wife at worship.\nThe late nineteenth-century sheet shows the dark, many-armed form with a long garland, Radha kneeling before it and the onlookers at the side, set on bare paper with swift shaded strokes.",
sp(.5,.35,.14,"Krishna as Kali","The goddess has a crown, several arms and a protruding presence that fills the centre. The disguise turns a scene of secret love into devotion."),
sp(.3,.65,.11,"Radha","She kneels in a red sari with hands raised in worship. Her composure completes the deception."),
sp(.7,.62,.12,"Onlookers","The husband and a companion stand in reverent surprise. Seeing her apparently at prayer, they have no cause for suspicion."),
sp(.5,.5,.09,"Long garland","A looping string of red and yellow hangs down the body. Kalighat artists used it as a bold line to organise the figure."))

X={}
def x(i,*a): X[i]=list(a)
# about, spot0, spot1, spot2, spot3 ('' = none)
x(38020,'','','','','White birds also stand out crisply against the dark bank.')
x(37889,'It is a lively example.','','','','')
x(38010,'','','','Its cloth and harness add to the pageant.','Each walker has something of a separate character.')
x(72545,'','','The smoke also carries a sense of mourning.','','The land is calm after the violent events.')
x(75235,'','','Small towers and trees break the skyline.','Each is painted only a little taller than the reeds.','')
x(37956,'','','Their manner is serious and restrained.','Some lean out as if to catch a last sight.','')
x(38040,'It repays patient looking.','','Each group has its own small drama.','Their pale shapes scatter in every direction.','')
x(74653,'','','The lion is drawn with a few energetic lines.','Red is used sparingly for the wounds.','The faintness of these lines shows their early stage.')
x(37914,'It is an energetic record.','','','','The painter keeps every rider distinct.')
x(822852,'','','','','Its bearer stands behind the ruler throughout.')
x(38046,'','Their exchange looks easy and familiar.','His role was to praise and to remember.','','The boatless surface is very still.')
x(72752,'The image is calm and intent.','','It adds a second, softer outline.','Their round forms echo the curve of the face.','The gesture is quiet and graceful.')
x(74680,'','','','The hair is drawn strand by strand.','The sheet keeps them light and clear.')
x(65594,'','','The painter makes the sky glow behind them.','The grove seems to close around the pair.','Their white forms stand out at the water.')
x(37871,'It is small and intricate.','','Their instruments point towards the listener.','Their tiered shapes fill the upper half.','The sky sets off the white buildings.')
x(37913,'','','','Its white petals echo the robe.','Their wings are painted in pure white.')
x(74673,'It is a revealing sheet.','Their forms are only partly coloured.','','The steps are ruled with a straight hand.','Such notes are rarely left visible.')
x(37811,'','Its bright skin stands out.','','Their jewels and textiles are carefully painted.','The sky is crossed by flying birds.')
x(37934,'','Its open jaws face the hunters.','Their trunks curl into the fray.','The struggle is vigorous and confused.','The blue skin makes this figure prominent.')
x(39894,'','','Their pointed shapes set a steady rhythm.','','Their collars show them to be pets.')
x(37880,'It is a quiet and serious study.','His beard falls over the chest.','Their bodies are thin from austerity.','They are drawn with simple, sure lines.','The child watches the older men.')
x(58451,'','His gaze follows the pipe.','','The vessel is shaped with fine highlights.','')
x(37837,'It is a richly made page.','','Its pose is supple and animated.','The figure holds a graceful dancing stance.','The colours are blue, red and ochre.')
x(74985,'It is a joyful image.','','The fan is held high above the pair.','Its bands are painted in red, blue and gold.','It appears wherever a face is shown in profile.')
x(74997,'The page rewards quiet contemplation.','Each sits on a low seat within a niche.','Gold bodies stand out against the dark ground.','Each figure wears a similar set of jewels.','Each register holds the same number of seated figures.')
x(74980,'The page is full of courtly detail.','','The servant leans towards the king.','Their shapes fill the upper third of the page.','Each has its own simple outline.')
x(819646,'The view is crowded with detail.','','Their faces are turned toward one another.','Passengers sit beneath the awnings on the boats.','Small numbers also mark the sheet.')
x(819647,'The page is full of movement.','Red brick and white stucco alternate.','','Colours change from one rock to the next.','Their dark crowns are clearly outlined.')
x(37848,'It is a rare early survival.','Their robes are white with fine detail.','Their profiles are sharp and animated.','Gold edges make the shapes stand out.','Ducks swim among the flowers.')
x(37946,'It is a tender and dramatic picture.','','Their hair streams over the water.','Cattle and trees appear behind them.','The pale foam marks the struggle.')
x(37850,'The colour is strong and clear.','Their limbs are locked together.','He carries his usual attributes.','The repeated figures show the same fighters.','Its walls are painted in bright flat colour.')
x(858236,'It is a splendid devotional image.','','He is painted larger than all around him.','She holds her hands in a gesture of reverence.','Her ornaments match those of her companion.')
x(858237,'It is a devotional work of great finish.','His smile is faint and serene.','Flowing scarves add a sense of movement.','','The figure raises a hand in devotion.')
x(38023,'The mood is quietly ceremonious.','','Her striped skirt adds colour and rhythm.','Her dress echoes that of the other woman.','The letters are written in a quick hand.')
x(37924,'','Each spot is carefully placed.','It is drawn with a few clear lines.','It sits above the figure like a title.','The feet are turned outward.')
x(898963,'It is a bold and direct image.','','It is tied loosely about the waist.','','The effect is both solid and light.')
x(849485,'It is a lively early print.','Their crowns and garments are richly coloured.','Their yellow faces are drawn with care.','Her dark robe spreads across the foreground.','Its stripes are picked out in red.')
x(898961,'The mood is witty and devout.','','Her head is bowed toward the goddess.','Their gestures show reverence and surprise.','')
for i,a in X.items():
    n=N['MET%d'%i] if 'MET%d'%i in N else None
    if not n: continue
    if a[0] and len(n['about'].split())<85: n['about']+=' '+a[0]
    for k,t in enumerate(a[1:]):
        if t and len(n['spots'][k]['d'].split())<24: n['spots'][k]['d']+=' '+t
for (i,k),t in {(74980,0):' He looks calm.',(37850,1):' He stands apart.',(858236,3):' She faces inward.',(858237,2):' Each is clear.',(898961,1):' She looks up.',(898961,3):' It is very bold.'}.items():
    N['MET%d'%i]['spots'][k]['d']+=t
N['MET898961']['about']+=' Little else is shown.'

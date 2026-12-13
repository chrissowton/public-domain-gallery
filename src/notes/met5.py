N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def add(i,about,*spots):
    N['MET%d'%i]=dict(src=[["The Metropolitan Museum of Art: object %d"%i,"https://www.metmuseum.org/art/collection/search/%d"%i]],about=about,spots=list(spots))

add(446297,"""Two bears, drawn lightly in outline and studded with red dots for stars, mark out the constellations of the Great and Little Bear. The page comes from the Book of the Fixed Stars by the astronomer al-Sufi, which builds on the Greek scholar Ptolemy and describes forty-eight constellations.
In the astronomy of the time these stars occupied the eighth of nine spheres around the earth. The book shows each figure twice, in mirror image: once as seen in the sky and once as it would appear on a celestial globe seen from outside. This copy was made in the late fifteenth century.""",
sp(.45,.42,.15,"The Great Bear","Every star has its place on the animal's body, so that a reader could match the drawing to the night sky. Labels in small script identify individual stars."),
sp(.45,.7,.15,"The Little Bear","The smaller bear includes the Pole Star, around which the heavens appear to turn. Travellers and astronomers alike relied on it to find their bearings."),
sp(.5,.56,.1,"Red heading","Headings in red ink divide the figures and name them, a practical device that let users of a scientific manuscript find a constellation quickly."),
sp(.45,.17,.15,"Explanatory text","Al-Sufi compared Greek positions and brightnesses with his own observations and with Arabic star names, and his book stayed authoritative for centuries. The work was written in Arabic."))

add(446560,"""A king stands humbly before a mourning mother. While hunting he has accidentally killed her son, a shepherd, and now submits to justice. He offers her a choice: take his sword and cut off his head, which will fall into one golden dish, or accept a second dish filled with gold.
The leaf comes from the copy of Amir Khusrau's Khamsa, or five poems, made for the Mughal emperor Akbar in 1597–98. The painting is attributed to Miskin. It mixes Persian rock formations, figures of European inspiration and typically Mughal protagonists.""",
sp(.48,.62,.09,"The mother","Her outstretched posture draws the eye to the moment of decision. The story asks what a ruler owes to the humblest of his subjects."),
sp(.63,.6,.08,"The king","By offering his own head, the king acts as the ideal just ruler, a theme that mattered to Akbar, who presented himself as a fountain of justice."),
sp(.42,.78,.09,"The dead youth","The victim lies on the ground near the edge of a field. His death is shown quietly, so that attention stays on the exchange above."),
sp(.62,.25,.17,"Verses and hills","Text panels carry the poem across a deep landscape. Akbar's painters were learning to suggest distance, borrowing from European prints that reached the court."))

add(446562,"""The king Bahram Gur sits with Dilaram, whose music can lull animals to sleep or wake them again. All around them deer and other creatures lie drowsing among rocks and trees, while the royal horse waits below.
This page comes from the emperor Akbar's personal copy of the Khamsa of the Indian poet Amir Khusrau, made in 1597–98. About a century after the Persian poet Nizami, Amir Khusrau answered his famous five poems, keeping the framework and varying the stories. The painting is attributed to the court artist Miskin.""",
sp(.34,.43,.08,"Dilaram","The musician is a slave girl whose art gives her a power the king cannot match. The tale turns on his pride and her skill."),
sp(.63,.41,.09,"Bahram Gur","A legendary Persian king famed as a hunter, Bahram Gur appears throughout classical poetry. Here he watches his quarry fall under another's spell. His adventures filled many poems."),
sp(.25,.62,.12,"Sleeping deer","The animals are closely observed, each curled or sprawled differently. Miskin was especially admired at Akbar's court for his painting of animals. Some still raise their heads."),
sp(.3,.83,.1,"Waiting horse","The richly saddled mount reminds the viewer that this was a hunting party. Its lowered head seems caught by the same drowsiness. The groom is nowhere to be seen."))

add(446563,"""A Muslim on pilgrimage to Mecca meets a Brahman travelling to a Hindu temple by stretching himself flat on the ground again and again, advancing the length of his body each time. Struck by such devotion, the Muslim takes off his own shoes and goes on barefoot.
Painted by Basawan in 1597–98 for Akbar's copy of Amir Khusrau's five poems, with calligraphy by Muhammad Husain Kashmiri, the story is set in an Indian landscape. Its lesson of respect across faiths suited the emperor's interest in the religions of his realm.""",
sp(.63,.72,.09,"The prostrating Brahman","His whole body lies along the path. The extreme effort of his pilgrimage is what moves the other traveller to rethink his own. He measures the road with his body."),
sp(.45,.58,.08,"The pilgrim","Bending to remove his shoes or burdens, the Muslim learns piety from a man of another religion, which is the point Amir Khusrau draws."),
sp(.5,.25,.18,"Distant view","Misty buildings and hills recede far into the background. Basawan was a leader in adapting European methods of space and modelling to Mughal painting."),
sp(.27,.48,.12,"Great tree","The dense, dark foliage, built leaf by leaf, anchors the composition and shades the path between the two travellers and their destinations. Its trunk leans with the slope."))

add(446567,"""Under a canopy in a moonlit garden a young man sits with a fairy queen, while winged maidens play music and bring refreshments. The story is told to King Bahram Gur by the Princess of the Blue Pavilion, one of seven princesses who each relate a tale, about a youth who imagines meeting this queen every night. The whole scene glows against the dark.
Manohar painted the page in 1597–98 for Akbar's copy of Amir Khusrau's Khamsa, and Muhammad Husain Kashmiri wrote the verses that run across the sky.""",
sp(.5,.57,.09,"Youth and fairy queen","The pair sit close on a throne at the centre, the calm point of the picture. Whether the meeting is real or imagined is left open."),
sp(.3,.63,.11,"Winged musicians","Fairies with bright wings entertain the couple. Such beings in Mughal painting draw on both Persian angels and figures from European prints. One carries a stringed instrument."),
sp(.77,.13,.08,"Moon","A thin crescent and a starry deep blue sky set the hour. Painting night while keeping every detail legible was a particular challenge. Lamps add small points of light."),
sp(.58,.18,.09,"Flying figure","A figure swoops through the night above the garden, adding movement to the upper part and reinforcing the sense of an enchanted place. Such wonders belong to storytelling."))

add(446595,"""The stonemason Farhad has finished a channel that will carry milk from distant goat pastures to a pool below the palace of the princess Shirin, and she rides out to see him. A goat capers on the rocky height above against a golden sky.
The page belongs to a copy of Nizami's Khamsa dated 1524–25, one of the treasures of Persian painting. The story of Farhad's hopeless love for Shirin, who is promised to King Khusrau, became a favourite image of devotion expressed through labour.""",
sp(.66,.5,.09,"Shirin","The princess arrives on horseback, richly dressed, to admire the work. Her visit is the only reward the sculptor receives for his enormous task."),
sp(.38,.5,.08,"Farhad","The labouring lover stands beside his work with his tools nearby. His simple dress contrasts with the finery of the mounted lady. His pick has done its work."),
sp(.5,.63,.1,"The channel and pool","The stone conduit is drawn as a crisp geometric shape, running down the page. The flat design makes the engineering as clear as a plan."),
sp(.48,.25,.09,"Mountain goat","The goat at the top stands for the flock whose milk Shirin wanted. Painters of the period often let such details break above the frame of rocks."))

add(447071,"""Three bands of red hold the moon's visits to the signs of the zodiac. Gemini appears as two youths with entwined reptile-like tails, Cancer as a large scaly crab, and Leo as a lion beside which the seated moon rests. Around each band runs Persian verse.
The page comes from an anthology of poetry compiled by Muhammad ibn Badr al-Din Jajarmi and dated 1340–41. It illustrates a poem that follows the moon through all twelve houses, joining literature with the astrology that was widely consulted at the time.""",
sp(.3,.22,.13,"Gemini","The twins are linked below the waist by serpentine tails. Islamic painters often gave the signs vivid, personified forms inherited from older astrological imagery."),
sp(.37,.55,.11,"Cancer","The crab fills its compartment like a specimen. In traditional astrology Cancer is the moon's own house, the sign it rules. It is shown from above."),
sp(.3,.86,.14,"Leo","The lion paces beside the personified moon. Poems of this kind advised which undertakings were lucky while the moon stood in each sign. Planets had similar rules."),
sp(.75,.22,.1,"The moon","A seated figure holding the crescent around the face stands for the moon, the traveller who links the successive scenes of the poem. Its face is drawn in full."))

add(448281,"""Four lines of tall black script stride across a background entirely filled with scrolling leaves and large blossoms, so that the words stand out like letters on brocade. The writing is the eastern, or new style, kufic, with long upright strokes. In the second line two letters, alif and lam, bend to form a pointed oval.
The folio comes from a Qur'an of about 1180. Its script and ornament are related to a dated manuscript in Istanbul and to inscriptions on buildings and pottery of Iran and Iraq under the Seljuqs.""",
sp(.62,.38,.08,"Knotted letters","The linked alif and lam make a shape that catches the eye at once. Calligraphers treated such frequent pairs as opportunities for invention. The oval also breaks the march of uprights."),
sp(.4,.13,.06,"Marginal roundel","A round ornament marks a division in the text, helping the reader find a place while adding a small point of colour to the page."),
sp(.5,.62,.18,"Scrolling ground","Fine vines and flowers cover every space behind the letters. The contrast between pale tracery and heavy black script keeps the sacred words clear."),
sp(.5,.82,.17,"Vowel signs","Small coloured marks guide pronunciation. Accurate recitation was essential, so later Qur'ans supplied what the earliest manuscripts left to memory. They are far smaller than the letters."))

add(448282,"""Tall, slender letters rise through five lines of script over a ground of pale, scrolling ornament. Twice the letters lam and alif cross to form a pointed ellipse, and the upright strokes are stretched to an extreme height.
This folio from a dispersed Qur'an of about 1180 shows a great change in the Seljuq period. Qur'ans had once been written in angular kufic on parchment; now they were copied on paper in a new, more rounded style, whose mannered and slightly eccentric forms calligraphers had brought to perfection.""",
sp(.75,.14,.09,"Oval of lam and alif","The two strokes bow apart and meet again, turning ordinary letters into an ornament that punctuates the page with a repeating shape. No two are exactly alike."),
sp(.5,.47,.18,"Elongated uprights","Extending the vertical letters gives the lines a solemn, rhythmic height. The reader's eye is drawn from one tall stroke to the next. Spacing was carefully judged."),
sp(.3,.68,.14,"Background scrolls","A dense web of spirals and blossoms fills the space behind the words. It enriches the surface without competing with the dark script. The tone is kept deliberately pale."),
sp(.5,.9,.14,"Paper support","Paper, cheaper and easier to make than parchment, spread across the Islamic world from the east and encouraged new, fluid styles of writing. It takes ink readily."))

add(448369,"""Seven lines of broad black letters stretch across the parchment, some drawn out so far that a single stroke covers much of the line. Round letters appear as solid dots with a pinprick of light inside, softening the angular script. Small red and green dots mark the vowels.
The folio comes from a Qur'an of the late ninth or early tenth century. The horizontal stretching typical of early kufic Qur'ans is thought to answer the shape of the page, which was wider than it was tall.""",
sp(.42,.2,.17,"Stretched strokes","The long horizontal lines set a slow rhythm, like the drawn-out sounds of recitation. The scribe planned each line so that it would fill the space."),
sp(.82,.22,.08,"Round letters","Heavy circles with tiny openings are a signature of this script. They were built up with a broad reed pen held at a constant angle."),
sp(.17,.52,.06,"Verse marker","A small cluster of gold dots separates one verse from the next, a restrained form of ornament typical of early manuscripts. It does not interrupt the line."),
sp(.55,.72,.14,"Coloured dots","Red and green points show short vowels. They were added so that readers would not mistake the meaning of the consonant skeleton. Colour also lightens the page."))

add(449533,"""Three tall shafts, two great loops and a long sweeping tail make up the emblem of Sultan Suleiman the Magnificent. Scrolling vines and blossoms in gold and blue fill the spaces inside the bold blue outlines.
This tughra, made about 1555–60, headed official documents as a mark of the sovereign's authority. It spells out the ruler's name, his father's name, his title and the phrase meaning ever victorious. A court artist was appointed to draw it, and an illuminator added the decoration on important documents, making it hard to imitate.""",
sp(.34,.6,.14,"Great loops","The concentric ovals sweep to the left of the letters. Their swelling shape became the most recognisable feature of Ottoman royal calligraphy. Blue outlines hold the whole design together."),
sp(.62,.28,.11,"Three shafts","The upright strokes with waving banners rise like standards. Every sultan's tughra followed the pattern while differing in the letters it combined. Gold fills their upper parts."),
sp(.62,.74,.08,"Stacked names","Densely interwoven letters at the base carry the names and title. They were meant to be recognised more than read. The sultan's authority is condensed here."),
sp(.22,.82,.16,"Line of the decree","Below the emblem begins the text of the document in a flowing court script, written with rising line ends and touches of gold. The text would name the matter in hand."))

add(449534,"""A monumental signature spreads across the paper: three wavy upright strokes, a large double loop and a long tail running to the right, filled with gold and blue floral vines. It is the tughra, or royal cipher, of the Ottoman sultan Suleiman the Magnificent, made about 1555–60. It remains vivid.
Every royal edict carried such a mark. Suleiman's reign fixed its standard design, combining his name, his father's name, his title and the words ever victorious, so that an administrative device became a masterpiece of calligraphy.""",
sp(.32,.62,.15,"Filled loop","Inside the oval, tiny spiralling stems and naturalistic blossoms reward close inspection. Court illuminators brought the same motifs to textiles and ceramics. Each patch differs slightly."),
sp(.6,.3,.1,"Upright strokes","The three shafts give the composition height and balance the loops at the left, a structure that stayed in use until the end of the sultanate."),
sp(.82,.64,.13,"Long tail","The extending line carries the eye across the sheet toward the beginning of the edict, lending the document an air of ceremony. It runs off toward the margin."),
sp(.3,.85,.17,"Written decree","The lines below are in a sinuous chancery hand. Its crowded, rising forms made it difficult for anyone to add words later. Officials trained for years to write it."))

add(450486,"""A heading in angular gold letters, with a large round medallion beside it, opens a new chapter of the Qur'an. Below, lines of brown script swoop in the deep curves typical of the Maghribi style used in Spain and North Africa, with coloured dots and golden roundels among the words.
The leaf comes from a two-volume Qur'an made under the Nasrid rulers of southern Spain in the late thirteenth or early fourteenth century. It was written on parchment, which stayed in use in the western Islamic world long after paper had spread elsewhere.""",
sp(.5,.14,.2,"Chapter heading","The stately gold kufic, an archaic script by then, signals the start of a sura and sets it apart from the flowing text below."),
sp(.16,.14,.08,"Medallion","The large disc in the margin helps a reader turn to the chapter. Its interlaced gold design recalls the ornament of Nasrid architecture. Its design differs from the smaller roundels."),
sp(.5,.68,.2,"Maghribi script","Rounded letters dip far below the line and overlap the words that follow, giving the western style its lively, open rhythm. No two lines look alike."),
sp(.5,.6,.05,"Verse roundel","Small gold circles mark where verses end or are counted in groups, serving the needs of recitation while brightening the page. Their patterns vary."))

add(451203,"""Elegant black script floats in an open field, framed above and below by panels of gold and blue and by two drop-shaped ornaments in the margin. This is a closing page that records who made the manuscript.
It comes from a great Qur'an completed in Baghdad in 1307–8 under the Ilkhanid rulers, known as the Anonymous Baghdad Qur'an because its patron is unknown. The page names the calligrapher, Ahmad ibn al-Suhrawardi, and the illuminator, Muhammad ibn Aibak, and gives the date and place of the work.""",
sp(.55,.48,.17,"Calligrapher's words","The large, fluent lines carry the scribe's name with praise to God and blessings on the Prophet, a customary way to conclude a sacred book."),
sp(.55,.24,.14,"Upper panel","White lettering on deep blue, surrounded by gold, turns text into architecture. Illumination was a separate craft with its own master. The letters seem to hover over scrolling ornament."),
sp(.18,.76,.07,"Margin ornament","The pear-shaped medallions reach from the frame toward the edge of the page, balancing the panels and leading the eye inward. Their gold matches the panels."),
sp(.5,.9,.14,"Fine paper","The size and quality of the sheet suggest a commission connected with the Ilkhanid court, whose great Qur'ans were made on a monumental scale."))

add(451286,"""A many-pointed sunburst of gold, blue and pink spreads from a central circle, ringed by a haze of fine blue lines. Such a shamsa, meaning sun, opened the albums of the Mughal emperors. Arabesques within it are full of fanciful flowers, birds and animals. Few pages are so dazzling.
The inscription at the centre, in the looping style of a royal signature, names the emperor Shah Jahan and prays for the lasting of his rule. The leaf, from an album assembled for him, was painted around 1645.""",
sp(.5,.5,.09,"Imperial name","The titles call Shah Jahan king and warrior of the faith. Placing them at the heart of a sun likens the ruler to a source of light."),
sp(.5,.3,.09,"Points of the star","Blue and gold compartments radiate in strict symmetry. The design was laid out with compass and rule before the painting began. Small flowers fill every compartment."),
sp(.33,.63,.09,"Hidden creatures","Among the scrolling ornament are birds and animals that appear only on close looking, a delight for the privileged few who turned the pages."),
sp(.5,.1,.14,"Gold-flecked border","The surrounding paper is scattered with gold, giving the folio a soft glow that frames the precision of the central design. A ruled line closes it in."))

add(451400,"""In a two-storey pharmacy a physician stirs a cauldron of honey and water and prepares to ladle some into a gold cup for a seated patient. Above, rows of large jars hang ready. The mixture was prescribed for weakness and loss of appetite. Its colours remain strong.
The page belongs to an Arabic translation of De Materia Medica, the drug handbook of the Greek physician Dioscorides, copied in 1224. The architectural setting suggests a pharmacy of the kind attached to hospitals in the lands of the Seljuqs.""",
sp(.47,.48,.09,"The cauldron","Boiling honey with water made a drink thought to restore strength. The painter shows preparation and treatment as one continuous act. A second man leans in to help."),
sp(.35,.47,.08,"Patient","The seated figure waits for the remedy. The halo behind the head is a decorative convention of the period, not a sign of holiness."),
sp(.45,.3,.17,"Storage jars","A row of hanging vessels gives the impression of a well-stocked dispensary and fills the upper storey with a lively pattern. Each vessel is patterned differently."),
sp(.45,.75,.18,"Recipe text","Lines in black and red set out ingredients and method. Scholars of the Islamic world translated Greek medicine and then added to it. Such books were working references."))

add(451405,"""A spotted, sinuous dragon writhes across the sheet among long, serrated leaves, its body curling and twisting until animal and foliage can hardly be told apart. The drawing is done in black ink with the finest of lines.
It is ascribed to Shah Quli, a master who moved from Iran to Istanbul and rose to head the royal workshop of Suleiman the Magnificent. Around 1540–50 he led the fashion known as saz, after the sharp-edged leaves, which spread from drawings to textiles and other Ottoman arts.""",
sp(.63,.45,.12,"Spotted body","The long coil gives the composition its motion. Creatures of this kind came into Persian and Turkish art from Chinese models. Spots dapple its hide."),
sp(.28,.6,.11,"Serrated leaves","Feathery saz leaves curve and pierce one another like blades. They belong to an imagined enchanted forest rather than to any real plant. Some leaves end in fine hooks."),
sp(.3,.35,.09,"Head and whiskers","Wispy flames and tendrils stream from the beast. Shading of great delicacy rounds the forms without any colour. The line work rewards very close study."),
sp(.43,.3,.07,"Attribution note","A small label on the drawing links it with a master's name. Such notes were added by those who collected single sheets into albums."))

add(452037,"""King Khusrau rides his beautiful horse Shabdiz while hunting, in a landscape of lilac rocks and flowering trees. Above the painting run the verses of the Persian poet Hatifi, who retold the love story of Khusrau and Shirin. The page shows one moment of the hunt.
This copy, dated 1498–99, was made for the Ottoman world, where Persian literature was much admired. A single artist who called himself Suzi, the burning one, did the writing, illumination, gilding and painting, in a style related to western Iran with some borrowings from Europe.""",
sp(.68,.66,.09,"Khusrau and Shabdiz","The horse's name means night-coloured, and it is as famous in Persian poetry as its royal master. Its pace sets the scene in motion."),
sp(.54,.66,.07,"Huntsman's gesture","The mounted figures turn towards the prey and one another. Hunting showed a prince's skill and courage and was a standard subject of royal books."),
sp(.45,.57,.12,"Lilac rocks","Soft, sponge-like rock formations in unreal colours frame the action, a convention shared by Persian painters and their Turkish admirers. Trees sprout from their edges."),
sp(.5,.22,.18,"Poetry panel","The elegant script occupies much of the page. In such books the painting serves the poem, choosing a single moment to picture. Verses run in two neat columns."))

add(453024,"""Two facing pages blaze with gold and deep blue: ornate frames enclose small ovals of text, and fine rays burst from their edges toward the margins. The book itself is tiny, its script a minute, rounded naskh. Its colours are still fresh.
Copied in 1851–52, it shows the taste of late Ottoman manuscript making. The handwriting follows the tradition of the great calligrapher Shaikh Hamdullah, who died in 1519 and whose rounded letters and upright strokes set the Turkish style apart from Persian writing of the same kind.""",
sp(.34,.55,.08,"Opening text","A Qur'an customarily begins with a short prayer spread over two facing pages, given more ornament than any other part of the book. Readers turn past it daily."),
sp(.64,.35,.1,"Floral ground","Dense small flowers on dark blue reflect the eighteenth and nineteenth century Ottoman love of naturalistic blossoms in illumination. Gold dots sparkle among them."),
sp(.05,.3,.07,"Radiating lines","Slender spikes of blue and red reach outward like rays, dissolving the hard edge of the frame into the gold of the page. Fine blue tips finish each one."),
sp(.5,.6,.05,"Binding centre","The two halves mirror each other exactly across the fold, a symmetry that required careful planning on such a very small scale. Gold borders double the effect."))

add(453183,"""Nine rulers of the sultanate of Bijapur, in southern India, gather as if in a single audience, although their reigns span nearly two centuries. At the centre the founder, Yusuf, receives a key, the sign of legitimate rule, from the Iranian shah Isma'il, a mark of the dynasty's allegiance to the Shi'ite creed.
Painted by Kamal Muhammad and Chand Muhammad around 1680, the work was made for Sikandar, the last of the line, shown as a boy shortly before the Mughals conquered the kingdom in 1686.""",
sp(.47,.53,.09,"Enthroned founder","The central figure anchors the whole assembly. A later inscription misidentifies the foreign ruler beside him, showing how memories shifted over time. Green robes distinguish him."),
sp(.55,.2,.18,"Distant water","Views of sea and hills hint at the kingdom's former reach, which at its greatest extent stretched to Goa on the Arabian Sea. Small buildings dot the hills."),
sp(.72,.64,.12,"Later sultans","The line includes Ibrahim the second, a patron of music and the arts whose reign was marked by openness to Hindu and Sufi ideas."),
sp(.22,.88,.14,"Attendants","Smaller figures with staffs and a horse stand in the lower band, separated from the royal carpet and emphasising the rank of those above."))

add(453351,"""The archangel Gabriel meets the shepherd Amr ibn Zaid amid rocks and trees. A man on a camel and another figure fill the middle of the page, while clouds spill out of the frame above, and lines of Turkish text run above and below.
The painting, by Mustafa ibn Vali, comes from the fourth volume of a six-volume life of the Prophet written by Mustafa al-Darir and commissioned by the Ottoman sultan Murad III around 1595. It was one of the most ambitious illustrated books of the court.""",
sp(.74,.5,.1,"Camel rider","The tall camel and its white-turbaned rider dominate the right side. Bold, simple shapes are typical of Ottoman narrative painting of this time. A flowering shrub grows nearby."),
sp(.38,.5,.08,"Meeting","The two figures face each other across the landscape, their gestures carrying the story of an encounter between heavenly messenger and herdsman. Both wear flowing robes."),
sp(.7,.3,.12,"Rock formations","Swirling blue and grey rocks, inherited from Persian painting, set a wild place far from any town. Small dark trees cling to their edges."),
sp(.75,.1,.09,"Cloud beyond the frame","A curling cloud breaks over the border into the margin, a sign that something more than an ordinary meeting is taking place. Painters used this device for wonders."))

add(453369,"""An intricate web of interlaced bands, leaves and scrolls in gold and dark colour covers this whole leaf, organised around circles and stars. It is a page of pure ornament from a Qur'an completed in 1137. It rewards very close looking.
The manuscript has been dispersed, and eight of its folios are held by the Met, among them a final page signed by the scribe Muhammad al-Zanjani of Zanjan in northwestern Iran. Its text is written in eastern kufic with some cursive elements, and its illumination is unusually lavish.""",
sp(.5,.43,.12,"Central circle","The design turns around a hub from which the bands spread and return. Such compositions invite slow looking before the reading begins. Gold catches the light as the page moves."),
sp(.35,.28,.12,"Interlace","Ribbons pass over and under one another without a break, a geometric discipline shared with woodwork and architectural decoration of the period. Their paths can be followed."),
sp(.66,.65,.12,"Leaf scrolls","Small vegetal forms fill the compartments between the straight and curving bands, softening the geometry with a sense of growth. Dark grounds make the gold shine."),
sp(.5,.93,.12,"Losses of age","The torn lower edge shows how much such leaves have suffered. Manuscripts were often broken up and their pages scattered among collectors. Some are now in other museums."))

add(454011,"""A tall black stork with a white neck stands in profile, its red legs planted on a strip of ground beside a winding stream. Purple streaks on the wings and a reddish beak identify it as a woolly-necked stork.
Painted around 1780, it belonged to a great set of bird studies that may once have numbered over six hundred. Their patron is thought to have been Claude Martin, who ran the arsenal for the ruler of Lucknow and collected natural history pictures made by Indian artists.""",
sp(.67,.14,.09,"Head and beak","The careful record of the eye, cap and bill lets a naturalist recognise the species. Such accuracy was the point of the commission. The white ruff is carefully feathered."),
sp(.43,.45,.17,"Plumage","The dark back is layered to show sheen and feather direction. Indian painters brought the fine brushwork of court painting to scientific subjects. Light catches the upper back."),
sp(.54,.8,.11,"Red legs","The long, jointed legs are drawn with their scales and toes. Placing the bird at large size emphasises its form above its surroundings. The toes grip the ground."),
sp(.8,.89,.11,"Watercourse","The meandering stream may allude to the river habitat where these storks feed. The low landscape is a feature shared across the series. Grass tufts complete it."))

add(454015,"""Within a narrow frame, a dragon drawn in black ink winds itself around large, broken leaves, so closely that beast and plant seem to grow from one another. A marbled band and then a wide border of gold vines, blossoms and birds surround the drawing. No colour is used within it.
This Ottoman sheet of about 1550–70 belongs to the saz style, named for its long serrated leaves. Such drawings became very fashionable in the later sixteenth century as displays of skill and supplied patterns for other arts.""",
sp(.5,.42,.11,"Entwined dragon","Sweeping strokes that swell and thin describe the creature. The pleasure lies in tracing where the body ends and the foliage begins. Its head is hard to find at first."),
sp(.55,.62,.09,"Broken leaf","The stylised blades bend, split and overlap. Their sharp edges give the small composition a restless energy. Plain paper around them lets every line breathe freely."),
sp(.5,.15,.17,"Golden border","A repeating scroll of flowers and birds in gold and black turns the single drawing into a precious album page. Pale marbled strips separate it from the dragon."),
sp(.42,.72,.05,"Seal","An impression below the drawing appears to record an owner's name. Seals help trace how a sheet passed from collection to collection. A second seal appears outside."))

add(454611,"""A three-masted galleon in full sail rides over curling waves, but its hull is made of writing. The golden letters spell the names of the Seven Sleepers and their dog, figures of a tale of men who slept for centuries in a cave under God's protection.
The story is found in early Christian sources and in the Qur'an, whose commentators regarded these verses as protective. The calligrapher Abd al-Qadir Hisari made the picture in 1766–67, joining a ship, a prayer and a wish for safe passage.""",
sp(.45,.77,.2,"Calligraphic hull","Letters are stretched and stacked to form the planks and stern. Ottoman calligraphers enjoyed turning words into images of birds, beasts and boats. The stern glitters with gold."),
sp(.47,.33,.17,"Sails and rigging","The masts, ropes and billowing canvas are drawn in fine detail, showing a knowledge of the great ships of the eighteenth century. Flags fly from the masts."),
sp(.17,.2,.07,"Roundel","A circle of script in the sky holds further words, placed like a seal or a sun above the vessel. Its gold rim catches the eye."),
sp(.5,.9,.17,"Waves","Rows of stylised crests carry the ship. A protective text set afloat on the sea suited a maritime empire and its sailors. They are drawn in soft grey."))

add(454661,"""Lines of large, firm letters fill a broad sheet of parchment. The script is an early form of kufic with none of the dots that would tell similar letters apart, and there is very little decoration.
The folio comes from one of the oldest surviving Qur'ans, a manuscript of magnificent size dating to the late eighth or early ninth century. Scholars have linked it to Egypt, Syria or Yemen. About a third of it is kept in a library in Tashkent, from which it takes its usual name.""",
sp(.5,.35,.2,"Early kufic","The letters sit solidly on the line, with short uprights and long horizontal links. Reading them depended on already knowing the text. The strokes are thick and even."),
sp(.5,.75,.17,"Even spacing","Gaps fall between groups of letters as much as between words, a habit of the earliest copies that gives the page its measured pattern."),
sp(.04,.5,.09,"Gutter edge","The stained strip shows where the leaf was once joined into a volume so large that it must have rested on a stand. Binding holes once ran there."),
sp(.82,.88,.12,"Parchment","Each great sheet used a large part of an animal skin, so a complete copy represented a very considerable expense. It was a lavish undertaking."))

add(456074,"""Two facing pages carry five lines each of heavy, dramatic script in dark brown with gold, the letters thick in places and tapering sharply elsewhere. This is a form of new style kufic found only in North Africa.
The pages come from the Nurse's Qur'an, dated about 1019–20. According to its record, the woman who had been nursemaid to a Zirid ruler commissioned it as a gift to the Great Mosque of Kairouan. It was written on parchment, which remained in use in the region after paper had spread elsewhere.""",
sp(.74,.4,.16,"Sculpted letters","Broad masses end in fine hooks and spurs. The contrast makes each word look almost carved, and very large for its page. Gold touches brighten them."),
sp(.26,.45,.16,"Few words to a page","With only a handful of words on each sheet, the complete book must have filled many volumes, a mark of the donor's generosity. Each word commands attention."),
sp(.26,.73,.1,"Sweeping tail","Final letters swing below the line in long curves that lock the lines together and vary the rhythm of the script. Each ends in a fine point."),
sp(.5,.9,.14,"Gift to a mosque","A woman's patronage on this scale is a rare and valuable record. The book was meant for the chief sanctuary of the city. Her name is bound up with the book."))

add(262612,"""A leaning tree trunk frames a broad view of the Columbia River, with wooded banks, rocky shores and hazy hills beyond. A fallen fir reaches out over the water in the foreground.
Carleton Watkins made this very large print in 1867 in Oregon. There was no practical way to enlarge a photograph, so his glass negative had to be as big as the picture, and it had to be coated, exposed and developed while still wet. He carried a travelling darkroom into country few had photographed.""",
sp(.25,.35,.1,"Leaning trunk","Watkins chose his viewpoint so that the tree cuts across the open sky, giving depth and a strong frame to the distant river. Its branches frame the sky."),
sp(.6,.63,.14,"Fallen fir","The bristling branches lie across the middle distance, a detail recorded with the sharpness that glass negatives made possible. The tree may have fallen in a storm or flood."),
sp(.72,.42,.15,"Hills in haze","The wet collodion plate was very sensitive to blue light, so distant slopes fade softly into a pale, almost blank sky. It leaves the foreground to hold the eye."),
sp(.48,.9,.12,"Lettered title","The printed caption names the view and the river. Such large prints were sold to people who wished to see the American West. The lettering is elegant script."))

add(265726,"""Pale blooms of rose of Sharon and roses spread in an airy bouquet against a plain, warm ground. A few flowers are slightly blurred, perhaps stirred by a breeze during the long exposure, so that they seem almost to breathe.
Adolphe Braun made the study around 1854. He had trained as a designer for a textile firm before opening a photographic studio, and pictures like this were intended as models for artists and pattern makers. Only later were they prized as works in their own right.""",
sp(.67,.12,.1,"Topmost bloom","The stem rises out of the bouquet toward the edge of the plate, a graceful line that a textile designer could readily borrow. It catches the strongest light."),
sp(.62,.57,.09,"Open flower","Petals are recorded with their veins and folds. A photograph offered designers more exact detail than a quick sketch from nature. Braun sold prints to many studios."),
sp(.55,.86,.13,"Double roses","The dense, ruffled heads contrast with the simple cups of the other flowers, adding weight to the lower part of the arrangement. Their many layers record well."),
sp(.15,.3,.11,"Soft edges","Where a blossom moved, its outline melts into the background. What might count as a flaw now adds to the sense of real life."))

add(265904,"""Bare and leafy boughs arch over a misty clearing in the Forest of Fontainebleau, where soft light filters between dark trunks. The photograph captures the atmosphere of a wood more than any single tree. No people appear.
Eugène Cuvelier first visited the painters' village of Barbizon at nineteen, later married the innkeeper's daughter there, and returned often with his camera. Encouraged by painter friends who worked in the open air, he made some of the most lyrical landscape photographs of the nineteenth century in the early 1860s.""",
sp(.17,.35,.14,"Twisting oak","The dark trunk and its spreading limbs form a frame at the left. Old oaks were celebrated subjects for the artists of Barbizon. Painters returned to them often."),
sp(.5,.4,.15,"Mist","The pale haze separates one plane of trees from the next, an effect of depth that painters and photographers studied together. Light seems to glow from within it."),
sp(.86,.45,.11,"Right-hand trunk","A second tree closes the composition, so that the viewer seems to stand at the edge of the clearing looking in. Its bark is rough and dark."),
sp(.5,.83,.17,"Forest floor","Deep shadow along the bottom holds the lighter middle in place, a tonal design as carefully weighed as in an etching. A path seems to lead inward."))

add(266121,"""A temple wall covered in row after row of hieroglyphs fills the frame, with a carved figure standing in shadow to one side. This is a corner of a courtyard at Medinet Habu in Thebes, where an inscription praises the victories of Ramesses III over peoples of the north.
John Beasley Greene, the first to combine photography with archaeology in Egypt, photographed it in 1854 after cleaning important inscriptions on the site. The deep, velvety shadows of the print evoke the great span of time since the carving.""",
sp(.65,.4,.2,"The inscription","The photograph records the signs sharply enough for scholars to study them, a great advance on copying hieroglyphs by hand. Errors of hand copying were avoided."),
sp(.13,.5,.13,"Carved figure","The striding relief on the pylon gives a human scale to the wall of text. Egyptian carving set image and writing side by side."),
sp(.26,.3,.1,"Deep shadow","The dark band between the two surfaces separates them in depth and lends the view its mysterious mood. Raking sunlight picks out the carved signs."),
sp(.6,.88,.14,"Worn base","Damage and darkness at the foot of the wall remind the viewer how much the centuries have taken from the monument. Sand once covered much of the site."))

add(266133,"""A small mining town straggles along a ridge, its roofs bright against the slopes, while ranges of hills fade into the morning haze. This is New Almaden near San Jose in California, where quicksilver was mined for use in recovering gold. A few trees dot the slopes here and there.
Carleton Watkins was hired in 1863 to photograph the works, and his clients hoped the pictures would persuade investors. Choosing a calm, hazy hour and a flattering viewpoint, he made the industrial settlement look like a charming mountain village.""",
sp(.7,.76,.16,"Mine buildings","Each roof and wall is crisp. Watkins also made many small stereoscopic views showing the details of the mining process. Investors could count the buildings."),
sp(.6,.3,.2,"Layered ridges","The hills recede in ever paler tones, an effect of haze that gives the picture great depth and a sense of calm. The far crest barely separates from the sky."),
sp(.2,.68,.13,"Bare hillside","The open slope with its tracks shows how the land was being worked and cleared around the settlement. Trees are sparse across the slopes."),
sp(.5,.08,.17,"Arched top","Rounding the upper corners was a common finish for large prints, concealing flaws at the edges of the plate and softening the sky. The town sits far below this shape."))

add(266284,"""Tall stone women in long, fine drapery stand out from the shadows of a cathedral porch, seen at an angle from the height of a visitor's eye. Sharp focus and the blur of leaves beyond make them seem almost to step free of the building.
Henri Le Secq photographed the north porch of Chartres in 1852. His pictures of French cathedrals won praise and government support as accurate records, at a time of new interest in restoring medieval monuments, but they are also meditations on time.""",
sp(.46,.25,.08,"Carved head","The calm face catches the light. The photograph lets viewers study sculpture that from the ground would be hard to see so clearly. Its features remain crisp."),
sp(.45,.55,.14,"Drapery","Long vertical folds give the figures their stately height, a mark of Gothic sculpture from around the thirteenth century. They echo the columns beside them."),
sp(.45,.93,.11,"Pedestal","The figures stand on richly carved supports that are part of the architecture, showing how sculpture and building were designed together. Leaf ornament covers the capitals."),
sp(.12,.45,.13,"Blurred leaves","Foliage moved during the exposure and became a soft cloud, setting living, changing nature against enduring stone. The contrast with the statues is striking."))

add(266332,"""A bearded man sits with his head slightly bowed and eyes half closed, his arms resting before him, against a soft screen of dappled leaves. He is Alfred Gobert, head of the enamelling workshop at the Sèvres porcelain factory. He does not meet the viewer's eye.
His friend and colleague Louis-Rémy Robert, who led the factory's painting workshop, was among the first French artists to take up paper photography, around 1850. The shallow focus and grainy, massed shadows of prints from paper negatives make the portrait feel like a private meditation.""",
sp(.47,.36,.08,"Lowered gaze","The pose suggests deep thought, but it also helped the sitter hold still through a long exposure in bright sunlight. The head is tilted slightly forward."),
sp(.75,.68,.1,"Hands","The relaxed hands catch the light and balance the face. Keeping them supported stopped them from blurring. One rests across the other arm at ease."),
sp(.45,.62,.14,"Dark coat","The broad mass of the coat shows the soft, painterly tones that come from the fibres of a paper negative. Its folds merge into shadow."),
sp(.3,.2,.17,"Dappled background","Out of focus foliage becomes a pattern of light and dark, throwing the one sharp passage, the face, into relief. The setting is likely a garden."))

import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q5651584','en:Ulysses and the Sirens (Waterhouse)',"""A ship rows through blue water while large birds with the heads of women wheel around it and perch on the gunwale, and a man stands tied to the mast.
John William Waterhouse painted this in 1891. It shows the episode of the Odyssey in which the hero has his crew stop their ears, while he is bound so that he can hear the fatal song and survive. Waterhouse followed an ancient Greek vase in making the sirens bird bodied rather than mermaids, which surprised some viewers. The wide canvas is in the National Gallery of Victoria in Melbourne.""",[
sp(.65,.4,.12,"Bound Ulysses","Dressed in pale cloth, the hero stands lashed to the mast and strains his head towards the song. He alone hears it, and the ropes are all that keep him from answering."),
sp(.13,.42,.15,"Siren in flight","With broad dark wings and a solemn human face, one creature sweeps in close over the rowers. The mixture of bird and woman makes her both beautiful and threatening."),
sp(.4,.68,.17,"Rowers with covered ears","The sailors have cloth wound round their heads so that nothing can reach them. They bend to the oars and keep their eyes on their work or glance warily upward."),
sp(.86,.3,.13,"Gathering sirens","More of the winged singers crowd towards the stern. Their circling shapes surround the vessel and give a strong sense that there is little room for escape."),
sp(.12,.1,.12,"Carved prow","The high curved end of the ship, with its painted decoration, is drawn from ancient models. The painter took care over such details to give the legend a solid setting.")])

A('Q6163843','en:Jason and Medea (Waterhouse)',"""A woman in a long red robe sits preparing a drink, while a young warrior in armour leans forward beside her and watches intently.
John William Waterhouse painted this in 1907. The story comes from the Greek legend of the Argonauts: Medea, a princess of Colchis skilled in magic, prepares a potion to help Jason complete the tasks set by her father before he can win the golden fleece. Her resolute face agrees with the strong character she has in Greek literature. The painting shows the artist's lasting interest in enchantresses.""",[
sp(.3,.25,.14,"Medea's face","Framed by dark hair, her eyes are fixed on her task with calm determination. She is the one with power here, and the outcome of the hero's trial rests with her."),
sp(.35,.33,.09,"The cup","She holds the vessel carefully and adds to it from her other hand. This small action is the centre of the story, the magic that will protect Jason from harm."),
sp(.72,.3,.14,"Jason","The hero bends close with parted lips, holding a tall spear. He is strong and armed, yet he can only wait and depend on the knowledge of the woman beside him."),
sp(.12,.66,.13,"Brazier","A raised bowl on a slender stand, with pale cloth and smoke, belongs to the preparation. Such objects suggest a ritual being carried out rather than a simple meal."),
sp(.45,.88,.2,"Stone floor","Leaves, flowers and herbs lie scattered on the pavement below the seats. They may be the ingredients of the potion, and they add colour to the cool stone.")])

A('Q20354732','en:The Destruction of Sodom and Gomorrah',"""A vast arch of fire and smoke consumes a city, lightning strikes across the sky, and a few small figures make their way along a rocky path.
John Martin painted this in 1852, late in a career built on huge scenes of biblical catastrophe. In the Book of Genesis the two cities are destroyed for their wickedness, and only Lot and his daughters escape, while his wife is turned to salt for looking back. The human figures are tiny against the fury of the elements, which is the painter's usual device. It is in the Laing Art Gallery in Newcastle upon Tyne.""",[
sp(.38,.3,.22,"Sea of fire","A white hot centre ringed with deep red fills much of the canvas. The buildings within it dissolve into light, showing total destruction on a scale no person could resist."),
sp(.7,.35,.1,"Lightning","A jagged white bolt darts down the sky towards the path. It is usually understood as the stroke that overtakes Lot's wife as she lingers and turns back."),
sp(.82,.6,.09,"Lot and his daughters","Huddled and pale, the fugitives hurry away from the burning plain. They are so small that they are easy to overlook, which makes the disaster seem even greater."),
sp(.5,.75,.2,"Dark waters","The foreground lies in deep shadow, with reflections of the flames. This calm, gloomy band sets off the blaze above and leads the eye into the distance."),
sp(.92,.4,.12,"Toppling towers","At the edge, walls and towers of a great city stand silhouetted against the glow. Martin was fond of such massive ancient architecture, imagined rather than reconstructed.")])

A('Q21258327','es:Chicos dibujando',"""Two boys lean over a large drawing board, one in a brown hat working with a pencil and the other, in a dark suit, watching closely at his side.
The Swedish painter Sofie Ribbing made this in 1864. She was working in the circle of the Düsseldorf school, where painters of everyday life were much admired, and this quiet study of concentration belongs to that taste. The plain background and soft light keep all attention on the two heads and the hands. It is in the Gothenburg Museum of Art.""",[
sp(.45,.3,.17,"The young draughtsman","With his hat still on and eyes lowered, the older boy gives himself wholly to his drawing. The painter catches the stillness of someone who has forgotten that anyone is there."),
sp(.7,.35,.13,"The companion","The smaller boy in a dark jacket and white collar peers at the work. His serious, attentive look suggests admiration, and perhaps a wish to try for himself."),
sp(.37,.72,.11,"The drawing hand","His fingers hold the pencil lightly against the sheet. This is the point where both pairs of eyes and the whole arrangement of the picture meet."),
sp(.22,.58,.15,"White shirt","The loose sleeve and body of the smock catch the light and are painted with soft folds. It forms the brightest area against the brown ground."),
sp(.6,.8,.2,"Drawing board","The broad tilted board is pushed towards the viewer, with a sheet of paper on it. Its flat slope gives the two figures a shared space to work in.")])

A('Q24965698','en:The Execution of Marshal Ney',"""A man in a dark coat lies face down on muddy ground beside a fallen hat, while a squad of soldiers marches away along a high wall.
Jean-Léon Gérôme painted this in 1868. Michel Ney, one of Napoleon's marshals, was shot in Paris on 7 December 1815 for having rejoined the emperor. Instead of the moment of the volley, the painter shows the silence just after it, with the body left alone. The subject was politically delicate at the time, and Ney's family and others objected. The canvas belongs to the museums of Sheffield.""",[
sp(.62,.82,.14,"Fallen marshal","Stretched on the ground in civilian clothes, he is shown without any heroic gesture. The plainness of the body makes the event seem stark and real."),
sp(.91,.83,.07,"Top hat","The hat has rolled a little way from its owner. This small, everyday object says much about the suddenness and finality of what has just happened."),
sp(.14,.45,.13,"Departing soldiers","The firing party moves off into the grey morning, already small. One figure seems to look back, the only sign of any feeling about the deed."),
sp(.58,.38,.2,"The wall","A long, stained wall fills the background. Writing and marks on it, both for and against the emperor, hint at the divided loyalties of the country."),
sp(.3,.75,.18,"Muddy ground","Empty, wet earth stretches between the body and the soldiers. This wide gap expresses abandonment more strongly than any crowd of mourners could. It looks cold and heavy.")])

A('Q647202','en:Medusa (Rubens)',"""A severed head with staring eyes lies on a rocky ledge, its hair a writhing mass of snakes.
Peter Paul Rubens painted this around 1617 to 1618. In Greek myth Perseus cut off the head of the Gorgon Medusa, whose gaze turned people to stone. The snakes and other small creatures are attributed to Frans Snyders, a specialist in animals who often worked with Rubens. The horror is shown with close scientific attention, down to the blood from the neck where new serpents seem to form. It is in the Kunsthistorisches Museum in Vienna.""",[
sp(.68,.45,.13,"The face","Pale and bloodless, with mouth slightly open and eyes fixed downward, the face keeps a look of shock. It is at once beautiful and dreadful to see."),
sp(.3,.42,.22,"Snakes","Coiling, hissing and biting one another, the serpents spread across the ledge. Each is painted with the care of a naturalist studying living animals."),
sp(.75,.62,.12,"Severed neck","Blood pools under the cut, and small worm like forms appear in it. Ancient writers told that snakes sprang from the drops of the Gorgon's blood."),
sp(.1,.84,.1,"Small creatures","A lizard like animal, a spider and other crawling things gather near the edge. They add to the sense of poison and decay around the head."),
sp(.6,.15,.22,"Dark sky and rock","A gloomy, barren setting with a strip of distant light isolates the head. Nothing tells of the hero who has gone, only of what he has left behind.")])

A('Q650086','en:Balaam and the Ass (Rembrandt)',"""An old man in rich robes raises a stick to beat his donkey, which has sunk to its knees and opened its mouth, while an angel with a sword stands behind.
Rembrandt painted this in 1626, when he was about twenty and working in Leiden. In the Book of Numbers the prophet Balaam is on his way to curse the Israelites when his donkey sees an angel that he cannot, stops, and is given speech to complain of his blows. The crowded, gesturing design shows what the young painter learned from his teacher Pieter Lastman. It is in the Musée Cognacq-Jay in Paris.""",[
sp(.52,.45,.14,"Balaam","His beard flying and arm drawn back, the prophet is caught in a fit of temper. He has no idea that his animal has just saved him from the angel's sword."),
sp(.22,.62,.13,"The speaking donkey","Forced down on its forelegs, the beast twists its head back with mouth open. This is the miracle of the story, the moment when it protests."),
sp(.26,.3,.14,"The angel","Great wings spread and sword lifted, the messenger bars the way. Only the donkey and the viewer are aware of the figure at this instant."),
sp(.75,.3,.14,"Companions","Riders and attendants wait behind on the road, some looking on calmly. In the account Balaam travels with envoys sent by the king of Moab."),
sp(.75,.85,.16,"Plants by the road","Large leaves and rough ground are painted in the foreground corner. They frame the group and give the narrow path a sense of depth.")])

A('Q2736334',"en:Witches' Sabbath (Goya, 1798)","""A large goat with long horns sits upright in a moonlit landscape, surrounded by women who bring it offerings.
Francisco Goya painted this small canvas around 1797 to 1798. It was one of a group of witchcraft pictures bought by the Duke and Duchess of Osuna, enlightened patrons who saw such scenes as satire on superstition and ignorance. The goat stands for the devil, who receives an emaciated infant from one of the worshippers. It is a very different work from the artist's later wall painting of the theme. It is in the Lázaro Galdiano Museum in Madrid.""",[
sp(.53,.45,.14,"The he goat","Crowned with leaves and seated like a man, the animal turns its wide eyes outward. It presides over the gathering with an air of solemn authority."),
sp(.77,.52,.12,"Old woman with a child","One follower holds out a thin baby towards the goat's hoof. The grim detail draws on popular tales told about witches and was meant to appal."),
sp(.3,.72,.17,"Seated worshippers","Women in shawls and white cloth crouch on the ground, some looking up and others bent. Their ordinary appearance makes the scene more unsettling."),
sp(.12,.14,.11,"Crescent moon","A thin moon hangs in the deep blue sky, the only light above the hills. Night is the traditional time of such meetings. It hangs high."),
sp(.35,.24,.2,"Night sky and flying shapes","Dark forms like bats or birds cross the clouds. They fill the air with movement and suggest that more is arriving from the distance.")])

A('Q3088614','en:La Nymphe surprise',"""A nude woman sits by water under trees, turning her head towards the viewer and drawing a white cloth against herself.
Édouard Manet painted this around 1861. The model was Suzanne Leenhoff, a pianist whom he married two years later. It was once part of a larger biblical composition before the artist turned it into a single mythological figure. The pose recalls older pictures of Susanna and of bathing goddesses, yet the direct glance belongs to a modern painter. It is regarded as a turning point in his work and is in Buenos Aires.""",[
sp(.52,.32,.1,"The glance","Head tilted and eyes wide, she looks straight out as if just disturbed. The viewer takes the place of the intruder who has come upon her."),
sp(.55,.48,.13,"Crossed arms","She holds her arms and the cloth across her body in a gesture of modesty. The pose was well known from ancient statues and old master painting."),
sp(.42,.72,.14,"White cloth","The fabric falls in broad, quickly brushed folds that catch the light. It is one of the freest and brightest passages on the canvas."),
sp(.78,.78,.14,"Clothes on the bank","A reddish garment and jewels lie beside her. They show that she has undressed to bathe and add a warm patch of colour. It was once longer."),
sp(.25,.25,.22,"Wooded setting","Heavy foliage and a tree trunk close behind her, painted loosely. The dark greens throw the pale figure forward with great strength. They rest on the grass.")])

A('Q3222585','en:The Desperate Man',"""A young man with dark curls and a short beard stares wide eyed at the viewer and clutches his head with both hands.
This is a self portrait by Gustave Courbet, painted around 1843 to 1845 during his first years in Paris. It was made when he was struggling to establish himself, and it has the theatrical intensity of Romanticism rather than the sober realism for which he later became known. He kept the picture with him for much of his life. It now belongs to a private collection and has been lent for public exhibitions.""",[
sp(.5,.45,.13,"Staring eyes","The eyes are fully open and fixed on us, with the brows raised. Seen at such close range, the look is startling and almost impossible to avoid."),
sp(.62,.15,.17,"Gripping hands","Fingers drive into the hair on one side and clutch at the temple on the other. The raised arms frame the face and intensify the sense of crisis."),
sp(.5,.82,.18,"White shirt","The broad open collar and full sleeves are painted in thick light strokes. Their brightness pushes the figure right up to the front of the picture."),
sp(.45,.62,.11,"Mouth and beard","The lips are slightly parted, as if he is drawing breath. The young artist studied his own features in a mirror to catch such expressions."),
sp(.13,.93,.12,"Signature","The painter's name is written in red in the lower corner. It claims the image of himself in a frank and confident way. The letters are clear.")])

A('Q3590926',"en:Erasistratus Discovering the Cause of Antiochus' Disease","""A young man lies sick in a curtained bed while a physician sits beside him, and a woman in white stands near with a king.
Jacques-Louis David painted this in 1774 and at last won the Rome Prize with it, after several failed attempts. The story comes from Plutarch: the doctor Erasistratus noticed that the pulse of Prince Antiochus quickened whenever his young stepmother Stratonice came near, and so found that his illness was hopeless love. The rich staging still owes much to the style of the earlier eighteenth century. It is in the École des Beaux-Arts in Paris.""",[
sp(.24,.5,.13,"The patient","Pale and limp against the pillows, the prince turns his head towards the woman he cannot have. His secret is about to be read from his body."),
sp(.12,.63,.13,"Erasistratus","Seated in a red robe with his hand on the young man, the physician has felt the change in the pulse and understands its cause."),
sp(.76,.53,.13,"Stratonice","Standing in white with her hand at her breast, she is composed and quiet. Her entrance is what has given the young man away."),
sp(.58,.43,.13,"The king","Seleucus leans across the bed in concern. In the story he later gives up his wife so that his son may live and marry her."),
sp(.5,.13,.22,"Columns and curtain","A dark drapery and fluted columns create a theatrical palace interior. The architecture reflects the growing taste for antiquity that David would later carry much further.")])

A('Q3788158','en:Het Pelsken',"""A woman stands on a red carpet against a dark ground, wrapping a black fur cloak around her otherwise bare body and looking out at us.
Peter Paul Rubens painted this portrait of his second wife, Helena Fourment, around 1636 to 1638, showing her as if just stepping from her bath. The pose draws on ancient statues of Venus and on a picture by Titian that he admired. It was a very private work, and in his will the painter left it to her personally. It is in the Kunsthistorisches Museum in Vienna.""",[
sp(.45,.14,.11,"Her face","With large eyes, loose fair curls and a faint smile, she meets the viewer in a manner that is shy and trusting. It is unmistakably a portrait."),
sp(.5,.3,.13,"Arms and embrace","She gathers the wrap with one arm across her chest and holds it at her waist. The gesture follows the classical figure of the modest goddess."),
sp(.35,.5,.17,"Black fur","The dense dark pelt gives the picture its common name. Its deep, soft texture makes the pale skin beside it seem warm and luminous."),
sp(.55,.75,.16,"Living flesh","Rubens paints the legs and knees without smoothing away their real shape. The warm, varied touches of pink and blue were greatly admired by later artists."),
sp(.5,.94,.15,"Red carpet","A small bare foot rests on a crimson rug or cushion. This single strong colour anchors the figure and relieves the dark background. Its pile looks deep.")])

A('Q3818263','en:The Red Tree (Mondrian)',"""A gnarled apple tree painted in fiery red spreads its twisting branches across a field of intense blue.
Piet Mondrian painted this between 1908 and 1910, when he was still working from nature but using colour with great freedom, under the influence of recent Dutch and French painting. It is the first of an important series of trees, through which he gradually moved from a recognisable subject towards the abstract grids of his maturity. The canvas is in the Kunstmuseum in The Hague. The restricted colour makes it one of his most striking early works.""",[
sp(.38,.75,.12,"The trunk","The leaning trunk rises from the ground in strong strokes of red and dark blue. It gathers all the energy of the branches into one bending form."),
sp(.45,.3,.24,"Spreading branches","Limbs divide again and again and reach almost to every edge. Their tangled lines already show his interest in the pattern made by a thing."),
sp(.82,.35,.17,"Dense twigs","On one side the fine branches droop and cross in a thick web. Here the tree begins to read as a surface of lines rather than a solid object."),
sp(.15,.25,.18,"Blue sky","Short, separate dabs of several blues fill the spaces between the boughs. They vibrate against the red and give the air as much life as the wood."),
sp(.6,.9,.22,"Ground","A low band of pale blue strokes with touches of orange stands for the earth. It is treated almost as freely as the sky above.")])

A('Q4808368','en:Femme nue couchée',"""A dark haired woman lies asleep or resting on a couch, wearing only stockings and shoes, with red brown curtains drawn partly back behind her.
Gustave Courbet painted this in 1862. The influence of Goya's famous reclining nude has been seen in it, and it belongs to a series of works in which Courbet showed the body without the pretext of myth, which many of his contemporaries found provocative. Behind a closed window an overcast sky appears. The painting was long missing after the Second World War and is privately owned.""",[
sp(.82,.35,.12,"Resting head","With eyes closed and an arm raised behind her dark hair, she seems unaware of being observed. The relaxed pose is studied from a living model."),
sp(.55,.55,.2,"The figure","The body stretches diagonally across the canvas and is painted with weight and solidity. Courbet avoided the polished perfection favoured by academic painters. It suggests deep sleep."),
sp(.18,.78,.14,"Stockings and shoes","These contemporary items make clear that this is a modern woman and not a goddess. That plain fact was what made such pictures so bold."),
sp(.45,.15,.24,"Curtains","Heavy drapery in deep red brown sweeps across the upper part. It gives the scene an enclosed, private feeling and sets off the pale skin."),
sp(.1,.35,.11,"Window","Through the panes a grey sky and dim landscape can be seen. The cool glimpse of outdoors contrasts with the warmth of the interior.")])

A('Q5818528','en:Oedipus and the Sphinx (Ingres)',"""A young man stands in a rocky cleft, one foot raised on a stone, and leans forward to face a winged creature half hidden in shadow.
Jean-Auguste-Dominique Ingres began this in Rome in 1808 as a study of the male figure required of a scholarship student, and enlarged it into a history painting that he completed in 1827. The Sphinx killed those who could not answer her riddle; Oedipus solves it, and the answer is a human being, who crawls, walks and then leans on a stick. It is in the Louvre.""",[
sp(.45,.28,.13,"Oedipus","Seen in profile with intent eyes, he points towards himself and the ground as he reasons out the answer. Intelligence rather than strength will save him."),
sp(.1,.22,.13,"The Sphinx","With a woman's head and breast, wings and a lion's body, she sits in the gloom. Her dim form contrasts with the clear light on her challenger."),
sp(.17,.92,.14,"Remains of victims","A foot and bones show among the rocks below. They are a silent warning of what happened to those who answered wrongly. Her face is half lit."),
sp(.82,.75,.12,"Fleeing man","A small figure in the distance recoils in terror and runs away. His panic sets off the calm concentration of the hero. The bones look bleached."),
sp(.62,.25,.12,"Spears","Two long shafts rest against the young traveller's shoulder, point downward. He does not use them, for this contest is one of wits. His red cloak flies out.")])

A('Q203259','en:The Fall of the Damned (Rubens)',"""A torrent of naked bodies pours downward through smoke and fire, twisting and clinging to one another as they are seized by monsters.
Peter Paul Rubens painted this around 1620. At the Last Judgement the damned are cast out of heaven by the archangel Michael and his angels and tumble into the abyss. The great cascade of figures, seen from every angle, shows the painter's command of the human body in motion. In 1959 the picture was damaged with acid and later restored. It is in the Bavarian state collections in Munich.""",[
sp(.42,.1,.15,"Michael and the angels","At the top, in a break of light, the archangel raises his shield against the rebels. From this point the whole fall begins. Their armour gleams in light."),
sp(.45,.42,.22,"Cascade of bodies","Figures are knotted together in a long diagonal stream. Arms reach and legs kick, yet no one can halt the downward rush. Some cover their faces."),
sp(.3,.82,.2,"Beasts below","Devils and fanged animals wait in the lower darkness to drag down those who arrive. Their jaws and claws close upon the nearest victims."),
sp(.8,.5,.2,"Flames and smoke","Hot browns and oranges boil up along the side. The paint is handled very freely, so that fire and flesh seem to merge. They leap upward."),
sp(.75,.12,.2,"Darkening sky","Heavy clouds close over the upper corner, shutting out the light. Heaven appears only as a small and distant opening. The colour there is thick and cold.")])

A('Q664038','en:Martyrdom of the Ten Thousand (Dürer)',"""Across a rocky hillside crowded with small figures, men are being killed in many different ways, while two calm observers walk through the middle.
Albrecht Dürer painted this in 1508 for Frederick the Wise, elector of Saxony, who owned relics connected with the story. According to legend, ten thousand Christian soldiers were put to death on Mount Ararat on the orders of a Persian king. The painter included himself holding a flag with a Latin inscription giving his name and the date. It is in the Kunsthistorisches Museum in Vienna.""",[
sp(.45,.55,.09,"The painter","A small figure in dark clothes holds a pole with a written slip. Dürer presents himself as a witness and signs his work in the middle of it."),
sp(.82,.7,.13,"Eastern ruler","A turbaned figure in rich dress directs the executions from horseback or among attendants. He stands for the king who gave the order. He wears a tall headdress."),
sp(.35,.85,.18,"Victims in the foreground","Bound and fallen men lie on the ground, some being struck. The painter shows the violence plainly but with clear, bright precision. Weapons and tools lie about."),
sp(.45,.2,.16,"Cliff and trees","On the heights, prisoners are driven to the edge and thrown down. The steep rocks divide the composition into many separate episodes. Tiny figures fill every ledge."),
sp(.17,.28,.16,"Distant sky","Blue hills and pale clouds open beyond the slaughter. The serene landscape makes the events below seem all the more dreadful. Trees frame the view at both sides.")])

A('Q1130734','en:Andromeda (Rembrandt)',"""A young woman stands with her wrists chained above her head against a dark rock, half draped, and turns a frightened face to one side.
Rembrandt painted this small panel around 1630. In Ovid's telling, Andromeda was offered to a sea monster to atone for her mother's boast, and was rescued by Perseus. The painter leaves out both hero and monster and shows only her fear. It is his first full length mythological nude, and it departs from the idealised bodies favoured by others. It is in the Mauritshuis in The Hague.""",[
sp(.3,.17,.11,"Chained wrists","The raised arms are held by a heavy iron fetter fixed to the rock. This single detail tells us that she cannot flee or protect herself."),
sp(.42,.32,.11,"Frightened face","Her head turns and her eyes look sideways, towards something we do not see. The threat is felt entirely through her reaction. Her mouth is slightly open."),
sp(.42,.5,.16,"Pale body","Strongly lit against the gloom, the figure is shown with natural softness rather than classical perfection. It gives her a vulnerable, living presence. She has nowhere to hide."),
sp(.42,.75,.16,"Slipping drapery","White cloth falls about her hips and legs and brightens the lower part. Its folds are brushed with thick, lively touches. It is loosely knotted."),
sp(.75,.3,.22,"Rock and leaves","A dark cliff with hanging foliage fills much of the panel. It was painted broadly so that all the light and attention fall upon her.")])

A('Q1772871','en:The Battle of Trafalgar (Turner)',"""A great warship with torn sails looms in the middle of a crowded sea of smoke, wreckage and struggling sailors.
J. M. W. Turner painted this large canvas between 1822 and 1824 for George the Fourth, his only royal commission. It commemorates the British victory of 21 October 1805, in which Admiral Nelson was killed. Turner combined moments that happened at different times, and naval men criticised its accuracy. It is now among the collections of the Royal Museums Greenwich. Its scale and dramatic light remain impressive, and the sea itself seems to take part in the fight.""",[
sp(.45,.65,.16,"HMS Victory","Nelson's flagship rises out of the battle, seen broadside with its rows of gun ports. Its towering bulk dominates everything around it. Flags still fly above it."),
sp(.55,.3,.2,"Falling mast and sails","Canvas and rigging sag and collapse amid the smoke. The pale sails catch the light and give the picture its sweeping upward movement. Wreckage floats all around."),
sp(.5,.9,.2,"Men in the water","Boats and survivors crowd the foreground, some hauling others from the waves. The painter does not let the viewer forget the human cost. Some cling to broken timber."),
sp(.2,.2,.22,"Smoke and sky","Clouds of gunsmoke mix with the weather so that they can hardly be told apart. Such atmosphere was the painter's great strength. The light breaks through in places."),
sp(.85,.5,.17,"Burning and broken ships","Other vessels loom dimly to the side, wrapped in haze and damaged. They show that the flagship is one part of a much larger action.")])

A('Q2714237','en:Cestello Annunciation',"""An angel with folded wings kneels on a tiled floor, and the Virgin sways away from a reading desk while reaching out her hand towards him.
Sandro Botticelli painted this in 1489 for Benedetto Guardi, to adorn a chapel in the Florentine monastery of Cestello. It shows the Annunciation from the Gospel of Luke. The graceful, dancing poses and the gap between the two hands give the moment great tension. A doorway opens to a landscape with a river and a single slender tree. The panel is in the Uffizi.""",[
sp(.35,.7,.17,"Gabriel","Just alighted, the angel kneels low in red robes and lifts one hand in greeting. The billowing drapery still carries the movement of flight."),
sp(.75,.3,.12,"Mary's face","With eyes lowered and head bowed, she hears the message. Her expression joins alarm with acceptance, the two states the story describes. A halo circles her head."),
sp(.65,.5,.11,"The two hands","Her hand and the angel's reach towards one another without touching. This small space is often seen as the heart of the whole design."),
sp(.4,.2,.16,"Landscape view","Through the opening a tree, a river, a bridge and a walled town appear. The calm distance balances the lively figures in the room."),
sp(.5,.9,.2,"Patterned floor","Red and grey squares recede in careful perspective. The strict geometry makes the swaying curves of the two bodies stand out more clearly. Lines lead towards the doorway.")])

A('Q3055367','en:Entry of the Crusaders in Constantinople',"""Mounted knights pause on high ground above a burning city, while terrified people kneel and fall at the horses' feet.
Eugène Delacroix completed this very large canvas in 1840, commissioned by King Louis-Philippe for the historical galleries at Versailles. It shows the capture of Constantinople by the Fourth Crusade in 1204, when western Christians sacked a Christian capital. Rather than triumph, the victors seem weary and troubled. The painting is now in the Louvre, with a replica at Versailles. The rich colour unites the whole.""",[
sp(.57,.4,.15,"The leader on horseback","Usually identified as Baldwin of Flanders, he bends his head as his horse halts. There is little joy in his face or posture. His horse lowers its head."),
sp(.3,.66,.16,"Old man pleading","An aged citizen with a white beard stretches out his hands for mercy, holding a woman beside him. His appeal is aimed at the riders."),
sp(.75,.82,.14,"Grieving women","A woman bends over a fallen companion, her long back catching the light. This group became one of the most admired passages in the work."),
sp(.7,.2,.22,"City and sea","Beyond the figures lie smoke, rooftops and the blue waters of the Bosphorus. The beautiful view makes the destruction more painful. Domes and walls rise below."),
sp(.5,.12,.14,"Lances and banners","Tall spears and flags rise against a heavy sky. Their dark verticals gather above the riders and mark the arrival of an army. They sway in the wind.")])

A('Q3202169','en:The Apotheosis of Homer',"""An old poet sits enthroned before a temple while a winged figure holds a laurel wreath over his head, and dozens of admirers gather on the steps.
Jean-Auguste-Dominique Ingres painted this in 1827 for a ceiling in the Louvre. Forty four further figures, ancient and modern, pay homage to Homer as the source of the arts, so that the picture is a statement of the classical faith the painter held against the Romantics. The strict symmetry recalls Raphael. It is in the Louvre. The colours are clear and even.""",[
sp(.48,.4,.1,"Homer","Bare chested and grave, holding a staff, the poet sits at the summit of the design. Everything in the composition is arranged to lead to him."),
sp(.56,.17,.11,"Winged crowner","A figure with great white wings leans down to place the wreath. It is the gesture that turns the man into an object of lasting honour."),
sp(.45,.7,.14,"Figures on the steps","Two seated women, one in red with a sword and one in green with an oar, stand for the Iliad and the Odyssey. Both face the viewer's side."),
sp(.18,.55,.15,"Poets and artists","Painters, writers and philosophers from several centuries crowd together. Some turn outward as though inviting the viewer to join the tribute. Several hold books or tools of their art."),
sp(.5,.13,.22,"Temple front","A columned building with a sculpted gable rises behind the throne. It gives the gathering the dignity of a sacred ceremony. Its frieze is finely drawn.")])

A('Q3208135','en:The Dance of Life (Munch)',"""On a green shore couples dance in the light of a summer night, while a woman in white and a woman in black stand watching from either side.
Edvard Munch painted this in 1899 and 1900. It was an important part of his Frieze of Life, a cycle of pictures on love, anxiety and death. The women are often read as stages of a life: hope, passion and resignation. The moon casts its long reflection on the sea. The painting is in the National Museum in Oslo.""",[
sp(.53,.5,.15,"The central couple","A man in black and a woman in a red dress move close together, eyes half shut. Her skirt flows round his feet and seems to hold him."),
sp(.1,.4,.14,"Woman in white","Fair haired and open handed, she steps forward with a flower beside her. She stands for youth and expectation before the dance begins. Her face is calm and hopeful."),
sp(.87,.45,.13,"Woman in black","Pale, with clasped hands, she looks on at the others. Her dark, closed figure suggests loneliness and the end of love. Her lips are pressed together."),
sp(.35,.1,.11,"Moon and reflection","The pale disc and its column of light on the water form a shape Munch used often. It adds a mood of longing to the night."),
sp(.7,.3,.15,"Other dancers","Behind, couples in white and black whirl along the shore. One man's eager face contrasts with the quiet of the figures in front. Their shapes blur into one another.")])

A('Q3208369','en:Andromache Mourning Hector',"""A woman seated beside the body of a warrior turns her tearful eyes upward and stretches an arm across him, while a small boy clings to her.
Jacques-Louis David presented this to the Royal Academy in Paris in 1783, and it won his election to that body. The subject comes from Homer's Iliad: Hector, champion of Troy, has been killed by Achilles. The severe setting, the shallow space and the dramatic light announce the neoclassical style. The canvas is in the Louvre. The mood is grave and tender.""",[
sp(.73,.5,.15,"Andromache","Her eyes are raised and reddened with weeping, and her arm points back to the dead man. She appeals to heaven rather than looking at him."),
sp(.3,.48,.17,"Hector","Laid out on the bed with his head wreathed, the hero is as still as a carved figure on a tomb. The wounds are barely shown."),
sp(.53,.67,.12,"Astyanax","Their young son reaches up to his mother and tries to comfort her. He knows too little to understand the full loss. His mouth is closed."),
sp(.18,.85,.15,"Helmet and arms","The dead warrior's armour rests below the bed. It stands for his deeds and for the defence that Troy has now lost. His hand rests on her breast or arm."),
sp(.82,.2,.2,"Tall candelabrum","A carved stand rises in the gloom against dark drapery. Its antique design shows the care taken over an authentic ancient setting. They are painted with a cool gleam.")])

A('Q3210841','en:The Death of Seneca (David)',"""In a columned hall an old man sinks back on a couch with his feet over a basin, while a woman faints and soldiers and servants crowd around.
Jacques-Louis David painted this in 1773 for the Rome Prize, which he did not win that year. It shows the Roman philosopher Seneca, ordered by the emperor Nero to take his own life, with his wife Pompeia Paulina wishing to die with him. The restless gestures and soft colour are far from the severity of his later work. It is in the Petit Palais in Paris.""",[
sp(.25,.52,.14,"Seneca","Weakened and pale, the philosopher lies back and gestures towards his wife. He meets death with the composure that his writings recommended. His wife's grief is in his view."),
sp(.66,.52,.14,"Pompeia Paulina","Swooning in white with arms flung out, she is supported by attendants. Her figure is the brightest and most theatrical in the picture. Her face is turned upward."),
sp(.28,.72,.12,"The basin","Attendants tend his feet over a vessel, for according to the historian Tacitus his veins were opened and death came slowly. A servant bends to the task."),
sp(.12,.4,.13,"Soldiers","Armed men press in behind the couch, reminding us that this death has been commanded and is being witnessed. Their helmets catch the light."),
sp(.7,.18,.2,"Columns and urn","Pale architecture and a great vase rise behind the group. The airy setting and lively light reflect the taste of the period. The clouds of smoke add movement.")])

A('Q3543882','en:Atropos (Goya)',"""Four strange figures float in the air above a darkening river landscape.
Francisco Goya painted this between about 1820 and 1823 on a wall of his country house, as one of the Black Paintings. It shows the Fates of classical myth, who spin, measure and cut the thread of each life, together with a fourth figure who seems to be a bound captive. The sombre ochres, greys and blacks are typical of the series. The works were later moved to canvas, and this one is in the Prado.""",[
sp(.64,.35,.13,"Atropos with shears","A squat figure at the front of the group holds what are taken to be scissors. Atropos was the Fate who cut the thread and ended a life."),
sp(.47,.45,.11,"Holder of the figurine","One of the sisters grasps a small shape like a doll, perhaps a newborn life. She is usually identified as Clotho, the spinner. It is easy to miss."),
sp(.57,.38,.08,"Lens or mirror","A face peers through a small round object. This has been taken as Lachesis, who measures out the length of each thread. Its surface is painted pale."),
sp(.84,.42,.12,"The fourth figure","A man with hands held behind him seems to be carried along by the others, helpless to decide his own fate. His face is turned outward."),
sp(.2,.6,.2,"River landscape","Water, trees and a pale evening sky stretch below. The wide, empty view makes it plain that the group hangs unsupported in space. The scene is nearly colourless.")])

A('Q4936154','en:Bocca Baciata',"""A woman with thick auburn hair is shown close up behind a ledge, holding a flower, against a background crowded with marigolds.
Dante Gabriel Rossetti painted this in 1859. The model was Fanny Cornforth. The title, meaning the kissed mouth, comes from a line in Boccaccio saying that such a mouth does not lose its freshness. It was the first of the half length pictures of single women that became the artist's trademark, and it marked a turn towards sensuous colour. It is in the Museum of Fine Arts in Boston.""",[
sp(.47,.28,.16,"Face and lips","Her full red mouth and distant gaze are the focus, as the title suggests. She looks past the viewer, absorbed and unhurried. Her chin is slightly lowered."),
sp(.3,.2,.18,"Auburn hair","The heavy, waving hair is painted strand by strand in glowing reds. It became one of the most recognisable features of his women. It falls past her shoulders."),
sp(.74,.25,.09,"White rose","A pale bloom tucked beside her head stands out against the dark and orange background. It adds a note of freshness. Its petals are thickly painted."),
sp(.35,.83,.13,"Hands and flower","Resting on the ledge, her fingers hold a small stem. The quiet gesture brings the figure close to the front of the panel. A ring adorns one finger."),
sp(.9,.89,.09,"Apple","A round fruit lies on the ledge at the corner. It has often been linked with temptation and the story of Eve. Its skin glows orange and red.")])

A('Q6046671','en:Interior (Degas)',"""By lamplight in a small bedroom, a woman in a white shift sits turned away, while a man in dark clothes stands against the door.
Edgar Degas painted this in 1868 and 1869. It has been described as the most puzzling of his major works. It is sometimes called The Rape, and writers have looked for its source in novels of the time, especially by Zola, without settling the question. Whatever happened, the distance between the two figures is filled with tension. It is in the Philadelphia Museum of Art.""",[
sp(.19,.55,.13,"The woman","Huddled on a chair with one shoulder bare, she hides her face in shadow. Her posture speaks of distress, though the cause is not explained."),
sp(.87,.3,.14,"The man","Leaning against the door with hands in his pockets, he watches from half darkness. His stance seems to block the only way out. His face is hard to read."),
sp(.47,.45,.13,"Lamp and open case","On a round table the lamp lights an open box with a red lining. It is the brightest point and has invited much speculation."),
sp(.68,.57,.16,"Iron bed","The narrow single bed is neatly made and untouched. Its cold frame occupies the space that separates the two people. A dark garment hangs on its end."),
sp(.62,.75,.1,"Garment on the floor","A pale piece of clothing lies abandoned on the boards. It is one of the few clues the painter offers about what has passed.")])

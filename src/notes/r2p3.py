import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q1131110','en:Agony in the Garden (Bellini)',"""Christ kneels in prayer on a rocky ledge while three disciples sleep below him, and soldiers approach along a path under a sky touched with morning light.
Giovanni Bellini painted this around 1459 to 1465, early in his career, in tempera on panel. The design is close to a version by his brother in law Andrea Mantegna, which hangs in the same gallery, and both go back to a drawing by Bellini's father. Bellini's real innovation is the soft dawn light that spreads across the land. It is in the National Gallery, London.""",[
sp(.58,.3,.12,"Christ in prayer","Seen from behind and to the side, he kneels with raised hands on a flat shelf of rock. Alone and awake, he faces the ordeal that the Gospels say he asked to be spared."),
sp(.75,.08,.09,"Angel with a cup","A faint, translucent figure hovers in the sky holding a chalice. It stands for the suffering to come, spoken of by Christ as the cup that might pass from him."),
sp(.25,.8,.2,"Sleeping disciples","Peter, James and John lie in heavy, foreshortened poses, unable to keep watch. Their slumber sharpens the sense of the solitude of the figure above them."),
sp(.4,.45,.12,"Approaching soldiers","A small band led by Judas winds along the track from the distance. The arrest is near, and the viewer sees it coming before the sleepers do."),
sp(.5,.15,.25,"Dawn sky","Rose and gold light catches the undersides of the clouds and the edges of the hills. Such closely observed atmosphere was new in Venetian painting.")])

A('Q1751408','en:San Giobbe Altarpiece',"""The Virgin and Child are enthroned beneath a painted vault, with saints at both sides and three angel musicians at the foot of the throne.
Giovanni Bellini painted this large altarpiece around 1487 for the Venetian church of San Giobbe, designing its painted architecture to continue the real stonework around it. It was one of the biggest gatherings of saints he had attempted, and an outbreak of plague seems to have prompted it: Job and Sebastian were invoked against disease. It is now in the Accademia. Its grand scale and calm light were much admired by later painters.""",[
sp(.48,.67,.13,"Virgin and Child","Mary sits high above the company and raises her hand in greeting or blessing. Her position at the centre of the pyramid draws every line of the design to her."),
sp(.5,.35,.22,"Golden mosaic vault","A half dome lined with mosaic crowns the space, recalling the decoration of Saint Mark's. It makes the painting feel like a chapel opening off the church itself."),
sp(.47,.88,.13,"Angel musicians","Three small players sit on the steps with lutes and a viol, tuning or playing. Their quiet music sets the contemplative mood of the gathering."),
sp(.83,.78,.14,"Saint Sebastian","Nearly unclothed and marked by arrows, the young martyr stands near the edge. Those who feared the plague turned to him for protection. His calm pose recalls an ancient statue."),
sp(.2,.77,.15,"Francis and Job","Saint Francis shows the wound in his hand and invites us in, while the aged Job prays beside him. The church was dedicated to Job.")])

A('Q1523473','en:April Love',"""A young woman in a long violet dress stands in an ivy covered bower with her head turned away, a gauzy shawl slipping from her arms.
Arthur Hughes painted this in 1855 and 1856 and showed it at the Royal Academy with lines from Tennyson's poem The Miller's Daughter about the hurts and regrets of love. Behind her, half hidden, a young man bends over her hand. It is one of the best loved Pre-Raphaelite pictures and is in the Tate. The picture is small, tall and painted with intense, minute attention to nature.""",[
sp(.55,.2,.14,"Troubled face","Eyes glistening and lips parted, she looks down and aside. The painter catches a moment between quarrel and reconciliation, or between joy and doubt."),
sp(.5,.62,.25,"Violet dress","The great sweep of purple silk, painted with intense clarity, was much admired. Its colour glows against the green of the leaves around it."),
sp(.78,.25,.14,"Hidden lover","In the dim window space a bowed head can just be made out, bent to kiss her hand. Many viewers miss him at first sight."),
sp(.12,.4,.15,"Ivy","Every leaf is drawn separately, climbing the trunk and wall. Ivy often stood for lasting attachment, set here against a fleeting mood. The leaves crowd the edges of the arched frame."),
sp(.3,.92,.15,"Fallen petals","Rose petals lie scattered on the floor at her feet. They suggest how quickly the first freshness of love can fade or be shaken.")])

A('Q2457026','en:The Death of Procris (Piero di Cosimo)',"""A faun kneels beside a young woman who lies wounded on the flowery ground, while a large brown dog sits watching at her feet.
Piero di Cosimo painted this wide panel around 1495; it is unsigned, but its attribution is secure. The subject is disputed. It has often been taken as the death of Procris, killed by her husband's spear while he was hunting, though Ovid's story includes no faun. The National Gallery in London, which owns it, calls it a mythological subject. The long, low shape of the panel suits the quiet, sorrowful scene.""",[
sp(.17,.35,.14,"The faun","With goat legs and pointed ears, he bends to touch her shoulder and brow. His puzzled tenderness is what gives the scene its unusual feeling."),
sp(.35,.65,.18,"The fallen woman","She lies with wounds at her throat and hand, draped in red and gold. Her body follows the long shape of the panel as if asleep."),
sp(.82,.45,.14,"The dog","Seated in profile with its head lowered, the hound keeps a solemn watch. It is one of the most sympathetic animals in Renaissance painting."),
sp(.62,.45,.18,"Shore and birds","Behind, dogs play on a sandy beach and herons stand by blue water. The calm, airy distance contrasts with the death in front. Its calm is complete."),
sp(.5,.9,.22,"Flowers","Plants are scattered across the meadow and painted one by one. The panel's shape suggests that it decorated furniture or the wall of a room.")])

A('Q2389534','en:The Hermit Saints (Bosch)',"""Across three dark panels, three holy men pray and meditate in wild places filled with ruins, rocks and small strange creatures.
Hieronymus Bosch painted this triptych around 1493. Saint Jerome kneels in the centre, with Saint Anthony at one side and Saint Giles at the other. The hermit's life of solitude and resistance to temptation was a favourite theme of the artist, who fills each refuge with signs of evil still pressing near. The work is in Venice. The dark tones give the three panels a hushed, uneasy mood throughout.""",[
sp(.53,.45,.14,"Saint Jerome","Kneeling before a crucifix among broken stonework, the scholar gives himself to prayer. Around him lie the remains of pagan monuments. He seems unaware of anything around him."),
sp(.1,.5,.13,"Saint Anthony","Bending with a jug by dark water, he is surrounded by night and distant fire. Small monsters hover, the temptations for which he was known."),
sp(.87,.5,.13,"Saint Giles","In a cave the hermit prays with an arrow in his breast. By legend he was struck while shielding a deer from hunters. He kneels."),
sp(.46,.83,.18,"Strange creatures","At the foot of the central panel odd animals and decaying forms crowd a pool. They show the sinful world that the hermit has turned from."),
sp(.5,.14,.2,"Rocky landscape","Beyond the foreground, hills, water and a pale horizon open out. The wide view is painted with a delicacy that relieves the dark below.")])

A('Q2446983','en:Scenes from the Passion of Christ',"""A walled city seen from above is crowded with small scenes, from the entry into Jerusalem through the Crucifixion and beyond.
Hans Memling painted this around 1470 on Baltic oak. Twenty three episodes, most from the Passion, followed by the Resurrection and later appearances of Christ, are woven into one continuous townscape without any single central event. The viewer could follow the story as if on a pilgrimage through the streets. It is in the Galleria Sabauda in Turin. The detail rewards very close looking, since many figures are only a few centimetres tall.""",[
sp(.5,.55,.14,"Courtyard trials","In open halls at the centre, Christ is scourged, crowned with thorns and shown to the people. The architecture separates each moment while keeping them connected."),
sp(.85,.15,.14,"Calvary","On the hill above the walls, the crosses rise against the sky. The eye reaches this climax after winding through the city below. It is small."),
sp(.12,.82,.13,"Donor kneeling","At a lower corner a man kneels in prayer apart from the action, with a woman at the opposite side. They are the patrons who paid for the panel."),
sp(.45,.2,.2,"Towers and domes","Fanciful buildings represent Jerusalem, mixing northern gothic with eastern looking domes. Beyond them stretches a calm countryside. Spires and turrets crowd closely against one another."),
sp(.6,.82,.18,"Way to the cross","A procession with soldiers in armour presses out through the gate, where Christ stumbles under his burden. Many tiny figures react in different ways.")])

A('Q2733729','en:Christ Crowned with Thorns (Bosch, London)',"""Christ looks calmly out from among four tormentors, two above and two below, one of whom lifts the crown of thorns over his head.
Hieronymus Bosch painted this around 1500; the National Gallery, which owns it, dates it to about 1510. Unlike his crowded visions of hell, it presents a few large half figures pressed close to the surface. The four attackers have been linked with the four temperaments or humours, though that reading is not certain. The close view and calm colours make the scene unusually intense and intimate.""",[
sp(.52,.35,.14,"Christ's gaze","He turns his eyes directly to the viewer, gentle and unresisting. The stillness of his face is the whole answer to the violence around him."),
sp(.3,.15,.15,"Armoured man","A soldier with a gauntlet holds the thorny crown above, an arrow stuck in his headdress. The crown has not yet touched the head."),
sp(.83,.22,.14,"Man with oak leaves","On the other side a figure with a spiked collar lays a hand on Christ's shoulder, his face close and intent. His gaze never leaves the seated figure."),
sp(.15,.6,.14,"Old man below","A hook nosed figure grips the white robe. The sharp profiles of the lower pair contrast with the smooth features of their victim. His face is deeply lined."),
sp(.8,.78,.16,"Grasping hands","A fourth man clutches at Christ's clothing and clasps his hands. The tangle of fingers at the front makes the assault feel physical and close.")])

A('Q2568551','en:The Dance (Bouguereau)',"""Figures in flowing drapery rise in a spiral through a blue sky among clouds, arms raised and linked.
William Bouguereau painted this in 1856 as part of a decorative scheme for the Paris house of Anatole Bartholoni, where it adorned a drawing room. It is an allegory of dance, painted soon after the artist's years in Italy, and shows his debt to Renaissance ceiling and wall decoration. The tall canvas is now in the Musée d'Orsay. The pale sky and strong blue, gold and white drapery give it a light, airy effect.""",[
sp(.55,.24,.18,"Upper dancers","Two women entwine at the top, one in white with raised arms and one in gold. Their upward reach lifts the whole composition. Flowers crown their hair."),
sp(.3,.3,.14,"Blue veil","A great billowing cloth of deep blue arches behind their heads. It frames the pale figures and suggests the rush of air. Its dark colour makes the pale skin shine."),
sp(.4,.7,.22,"Tambourine player","Seated on the cloud with a bare back to us, a woman beats a tambourine and supplies the rhythm for the dancers above. The player turns her head away from us."),
sp(.38,.45,.16,"Golden drapery","Warm orange yellow fabric streams across the middle, linking upper and lower figures with a single line of colour. It catches the light in deep, rounded folds."),
sp(.45,.92,.2,"Clouds","The dancers have no floor: soft white and grey vapour supports them, in the manner of painted ceilings meant to open onto the sky. It rises around their feet.")])

A('Q2980775','en:Cleopatra Testing Poisons on Condemned Prisoners',"""The queen reclines on a couch in a columned courtyard and watches coolly as prisoners collapse and are carried away.
Alexandre Cabanel painted this in 1887. It follows the ancient biographer Plutarch, who wrote that Cleopatra tried out poisons on condemned men to find the gentlest way to die. The painter delighted in Egyptian detail, from leopard skin to painted columns. The canvas is in the Royal Museum of Fine Arts in Antwerp. The contrast between the queen's comfort and the suffering behind her is deliberate and stark.""",[
sp(.67,.45,.13,"Cleopatra","Leaning on one arm in a jewelled headdress, she observes the effects with detached interest. Her calm is the most chilling thing in the scene."),
sp(.87,.4,.13,"Attendant","A woman at her side raises her hand to her head and looks on. Her dark robe and pale shoulders frame the queen. She rests close by."),
sp(.65,.75,.14,"Leopard","A spotted cat lies on the floor beside the couch, at ease like its mistress. It adds a touch of exotic menace. Its spotted fur is painted with care."),
sp(.12,.65,.13,"Dying prisoners","At a distance one man doubles over and another is borne off. Kept small and shadowed, their suffering seems to count for little. The body lies limp."),
sp(.2,.25,.2,"Egyptian columns","Rows of thick, brightly painted pillars close the courtyard. They reflect the nineteenth century interest in archaeology and ancient settings. Their bright capitals recall lotus and palm forms.")])

A('Q3503317','en:The Duel After the Masquerade',"""In a snowy park at dawn, a dying man in a white clown costume is held by his friends, while another walks away with his second.
Jean-Léon Gérôme showed this at the Paris Salon of 1857, and it was a great success. The duellists have come straight from a masked ball and still wear fancy dress, so that the gaiety of the night before turns grimly into death. Several copies and versions exist. This one is in the Musée Condé at Chantilly. The muted colours and careful staging made it widely reproduced.""",[
sp(.28,.65,.15,"The fallen Pierrot","His loose white costume is stained, his face drained and his sword still in his hand. Comedy's familiar figure has become a tragic one."),
sp(.18,.55,.14,"Anxious friends","A man in a dark cloak and others in costume crouch to support him and examine the wound. Their alarm shows the seriousness of what was begun lightly."),
sp(.83,.5,.15,"Departing victor","A figure dressed as a Native American leaves with a companion dressed as Harlequin. Their turned backs suggest remorse or cold indifference. The snow around them is otherwise bare."),
sp(.67,.82,.14,"Discarded sword","A blade and some feathers lie on the trampled snow between the two groups, marking where the fight took place. Their slow walk leads out of the picture."),
sp(.45,.25,.3,"Misty wood","Bare trees fade into a pale fog, with a carriage dimly visible. The muffled, colourless morning deepens the sense of silence. It catches the eye against the pale ground.")])

A('Q3884945','en:Agony in the Garden (Mantegna, London)',"""Christ kneels on a rocky outcrop before a group of small angels carrying the instruments of his suffering, while three disciples lie asleep below.
Andrea Mantegna painted this around 1455 to 1456. A column of soldiers led by Judas is already coming from a walled Jerusalem that is crowded with imagined Roman buildings. The hard, sculpted rocks reflect the painter's love of stone and antiquity. The panel is in the National Gallery, London. The clear outlines and bright details make every part of the story easy to follow.""",[
sp(.38,.3,.14,"Christ praying","He kneels with his back partly turned, hands joined, the soles of his feet towards us. The rock beneath him rises like an altar."),
sp(.12,.1,.13,"Angels on a cloud","Childlike figures stand in the sky holding the cross, column and other objects of the Passion, showing him what lies ahead. Each is solemn."),
sp(.23,.82,.18,"Sleeping apostles","Peter, James and John sprawl on the ground, their bodies boldly foreshortened. One lies on his back with open mouth. Their halos lie flat upon the ground."),
sp(.78,.55,.14,"Judas and soldiers","A bright line of armed men winds along the road, guided by the betrayer who points the way. The road winds down across the middle distance."),
sp(.82,.1,.11,"The black bird","A large dark bird perches on a bare branch near the top, often read as an omen of death. Its black shape stands out sharply against the sky.")])

A('Q3937806','en:Finding of the body of Saint Mark',"""In a long vaulted hall, men haul bodies from tombs along the wall, while a tall saint raises his hand to stop them.
Tintoretto painted this between 1562 and 1566 as part of a cycle on Saint Mark commissioned by Tommaso Rangone, head of the Scuola Grande di San Marco in Venice. Venetians in Alexandria are searching for the saint's remains, and Mark himself appears to show that his body has been found. It is in the Brera in Milan. The strong light and sharp perspective make it one of the most dramatic pictures of the cycle.""",[
sp(.1,.55,.15,"Saint Mark","Standing tall at one side with halo and outstretched arm, he commands the searchers to stop. His gesture runs straight down the length of the hall."),
sp(.24,.88,.13,"The saint's body","A pale corpse lies on a carpet at his feet, seen in steep foreshortening. This is the relic the Venetians came to find. The floor is otherwise clear."),
sp(.4,.68,.12,"Kneeling patron","A man in golden robes kneels in reverence; he is usually identified as Rangone, who paid for the series. His pose turns him towards the standing saint."),
sp(.82,.3,.14,"Opening tombs","Men on the wall lower another body from a raised sarcophagus, unaware that the search is already over. Their strained bodies hang awkwardly from the wall."),
sp(.48,.2,.22,"Vaulted gallery","Arch after arch recedes into flickering darkness. The plunging perspective gives the scene its theatrical and uncanny space. Light strikes the tombs along one side.")])

A('Q5665712','en:Jerusalem (Gérôme)',"""The shadows of three crosses fall across bare rocky ground, while a crowd straggles back towards a distant city under a darkened sky.
Jean-Léon Gérôme painted this in 1867, also calling it Golgotha and It Is Finished. The Crucifixion itself is out of sight: only the shadows tell what is behind the viewer. This indirect way of showing the most painted of all subjects surprised critics. The canvas is in the Musée d'Orsay. The pale rocks, long shadows and heavy sky create a silent, unsettling mood that needs no visible figure of Christ.""",[
sp(.72,.85,.2,"Three shadows","Long dark shapes of crucified figures stretch over the pale stones at the edge of the picture. They are the only sign of the event."),
sp(.18,.7,.14,"The departing crowd","Soldiers on horseback and onlookers move away down the path, some turning to look back. For them the spectacle is over. Small and distant, they seem almost indifferent to it."),
sp(.45,.42,.22,"Jerusalem","The walls and roofs of the city lie across the valley in a strange yellowish light, carefully painted from the artist's knowledge of the region."),
sp(.5,.12,.25,"Darkened sky","Heavy cloud and an eerie glow recall the Gospel account of darkness falling over the land at the hour of death. The light on the land below is uneven."),
sp(.87,.14,.1,"Crescent","A curved glimmer shines in the gloom above the hills, adding to the sense that the order of nature has been disturbed. It is small but easy to find once noticed.")])

A('Q11786749','en:A Negress',"""A young Black woman looks out with a steady gaze, wearing gold earrings and a necklace, a white cloth wrapped loosely about her and one breast bare.
The Polish painter Anna Bilińska made this in Paris in 1884, while studying under Tony Robert-Fleury. It was taken from the National Museum in Warsaw during the Second World War and was missing for decades, until it surfaced at auction in 2011 and returned to the museum the following year. The painting is admired for its direct and dignified treatment of the sitter.""",[
sp(.45,.25,.17,"The sitter's face","Modelled with care and dignity, she meets the viewer calmly. Her name is not recorded, but the portrait gives her a strong individual presence."),
sp(.62,.55,.13,"Necklace","A collar of small gold pieces catches the light against her skin. The painter renders the glint of each with quick, bright touches. Matching earrings hang beside her face."),
sp(.3,.8,.2,"White drapery","Loose folds of striped white cloth sweep around her. Their broad handling contrasts with the smooth finish of the face. The brushstrokes remain clearly visible in the fabric."),
sp(.78,.2,.14,"Signature","The painter's name and the date are written in red near the top edge, at a time when few women trained in such academies."),
sp(.15,.45,.18,"Plain ground","A mottled olive background, freely brushed, sets off the dark hair and skin and keeps all attention on the figure. Nothing distracts from her presence.")])

A('Q15877622',"en:Bazille's Studio","""A tall, airy studio with a great window is hung with canvases, while friends talk by an easel and another plays the piano.
Frédéric Bazille painted this in 1870 in his studio on the Rue La Condamine in Paris. Manet added the figure of Bazille himself, and the company includes artists and writers of their circle. Several pictures on the walls had been refused by the official Salon. Bazille was killed in the war later that year. It is in the Musée d'Orsay. The cool grey light makes the large room feel calm and lived in.""",[
sp(.44,.55,.12,"At the easel","The very tall man holding a palette is Bazille, painted in by Manet, who stands beside him looking at the canvas. He towers over everyone else in the room."),
sp(.8,.62,.12,"Pianist","A friend sits at an upright piano in the corner, a reminder of the music that was part of the studio's life. Sheet music and a small picture hang near by."),
sp(.1,.5,.16,"Staircase talk","One man leans over the stair rail to speak with another seated below, an easy, informal exchange among companions. Their relaxed poses suggest a long, friendly visit."),
sp(.72,.25,.17,"Pictures on the wall","Large figure paintings in gilt frames hang above the sofa. They record works by the painter that juries had turned away. Gilt frames stand out against the pale wall."),
sp(.9,.83,.11,"Stove","An iron stove with a long pipe stands near the edge, a practical detail that helps to fix this as a real working room.")])

A('Q17021187','en:The Librarian (painting)',"""A figure made entirely of books stands behind a curtain: volumes form the body and arm, an open book the hair, and ribbon markers the fingers.
Giuseppe Arcimboldo, known for heads composed of fruit and other objects, painted this in the later sixteenth century for the Habsburg court. It is thought to portray the historian and humanist Wolfgang Lazius, who served the emperors. It may gently mock collectors who gather books without reading them. It is at Skokloster Castle in Sweden. The result is both a clever puzzle and a recognisable portrait.""",[
sp(.5,.17,.16,"Open book hair","Pages fanned out on top of the head serve as a crest of hair or a feathered hat, the wittiest stroke in the whole design."),
sp(.48,.34,.13,"Face","A small volume makes the cheek and nose, with rings and clasps for eyes. From a distance the parts read at once as features."),
sp(.45,.5,.13,"Duster beard","The beard is formed from brushes of animal tails, of the kind used to clean books and shelves. It curls down over the books below."),
sp(.45,.75,.22,"Stacked body","Thick bindings in red, white and tan are piled to make chest and shoulder, their spines and clasps painted with solid realism. The whole pile forms a convincing human bulk."),
sp(.87,.5,.18,"Curtain","A grey drapery falls behind and around the figure like a cloak, completing the illusion of a person posing for a portrait. Its folds are painted with great care and weight.")])

A('Q18749621','en:The Death of Caesar (Gérôme)',"""In a vast, dim chamber a body lies abandoned at the foot of a statue, while men in white togas leave in a cheering group.
Jean-Léon Gérôme painted the moment after the killing of Julius Caesar in the hall attached to the theatre of Pompey, on the Ides of March in 44 BC. The canvas, in the Walters Art Museum in Baltimore, dates from between 1859 and 1867. By showing the aftermath rather than the blows, it makes the empty room as expressive as the actors.""",[
sp(.2,.85,.14,"Caesar's body","Wrapped in his toga, the fallen ruler lies in the shadow of the foreground, half hidden. It takes a moment to find him. His white garment is stained and crumpled around him."),
sp(.45,.55,.15,"Departing conspirators","Raising their daggers and arms, the men move off towards the light of the doorway, exultant and already turning to the city. They leave him behind."),
sp(.17,.72,.1,"Overturned chair","The seat from which Caesar presided has been knocked from its place, a sign of the sudden struggle. It lies tipped on the steps near the body."),
sp(.8,.4,.2,"Rows of benches","Tiers of seats stand almost deserted; the senators have fled. A lone figure remains, apparently too stunned or slow to leave. Their curving lines lead the eye around the hall."),
sp(.1,.35,.13,"Statue","A dark figure on a pedestal looms over the body. By ancient accounts Caesar fell at the foot of Pompey's statue. It stands dark and silent above the scene.")])

A('Q19826371','en:Gabrielle Cot',"""A young woman in a white dress turns to look over her shoulder, her brown hair loosely pinned, against a plain dark ground.
William Bouguereau painted this in 1890. The sitter was the daughter of Pierre Auguste Cot, his most notable pupil. It began as a study and became one of the few portraits he made without a commission. The soft light and very smooth finish show his skill at the close range. It is in the National Museum of Western Art in Tokyo. The plain background keeps all attention on her.""",[
sp(.52,.35,.18,"Eyes and smile","Clear dark eyes and the trace of a smile meet the viewer directly, with a liveliness that his idealised figures do not always have."),
sp(.5,.15,.18,"Loose hair","Curls escape from the piled hair and catch the light in fine, separate strands, painted more freely than the skin. Its warm brown frames the pale face."),
sp(.5,.8,.22,"White dress","Gathered sleeves and ruffles are laid in with broad, creamy touches, a bright base for the delicate head above. The fabric is lit from one side."),
sp(.38,.45,.12,"Skin","Cheek and lips are shaped by almost invisible transitions of tone, the porcelain surface for which the painter was famous. The faint colour in the cheeks adds life."),
sp(.12,.3,.18,"Dark background","The deep, even ground throws the profile of neck and shoulder into relief and keeps the portrait intimate. Nothing else competes with the head and shoulders.")])

A('Q22330063',"en:My Wife's Lovers","""Dozens of long haired cats lounge, sit and prowl across a richly furnished room with drapery and patterned carpet.
The Austrian painter Carl Kahler finished this very large canvas in 1891. It shows forty two Turkish Angora and Persian cats belonging to the American millionaire Kate Birdsall Johnson. The title may come from her husband's joking name for them. The picture is about two and a half metres wide and weighs over a hundred kilograms. Each animal has its own pose, and the effect is both grand and comic.""",[
sp(.5,.45,.12,"The seated tom","A large tabby and white cat sits upright near the middle, gazing out with the air of one who rules the household. His broad chest and ruff make him stand out."),
sp(.55,.82,.18,"White cats in front","Fluffy white animals stretch and stalk across the carpet, their coats painted hair by hair. Their pale coats lead the eye across the foreground."),
sp(.3,.1,.14,"Cats up high","Others perch on furniture and ledges at the back, adding to the sense that no surface is free of them. One white cat stands clearly against the dark furniture."),
sp(.68,.15,.17,"Draped curtain","A swag of salmon pink silk hangs behind, the grand backdrop of a formal portrait applied to pets. Its folds fall heavily towards the gathered animals."),
sp(.1,.62,.14,"Watchful faces","Around the edges, pairs of eyes look in several directions. The painter gave each animal its own posture and character. No two faces are quite alike.")])

A('Q28666504','en:Pool in a Harem',"""Women rest and bathe beside an indoor pool under shafts of light, with tiled walls and a tall attendant in dark robes.
Jean-Léon Gérôme painted this around 1875 to 1876 and showed it at the Salon. It belongs to his many scenes of an imagined Middle East, which combine precise architectural detail with the nude. A European man would not have been admitted to such a place, so the interior is a studio invention. It is in the Hermitage. The smooth handling and careful light make the scene look convincingly real.""",[
sp(.3,.55,.12,"Dark robed attendant","A standing figure carrying water pipes brings a strong vertical accent and separates the foreground from the steamy room behind. Dark blue robes make a strong silhouette."),
sp(.52,.72,.16,"Resting bathers","One woman sits on a rug and another lies on a tiled ledge, both painted with a very smooth academic finish. Both look up towards the standing figure."),
sp(.8,.4,.16,"Blue tiles","Patterned ceramic work rises up the wall and around the doorway. The painter studied such decoration on his travels. Their cool colour balances the warm walls."),
sp(.4,.15,.22,"Shafts of light","Beams from small openings in the dome slant through the vapour, a skilful effect that unites the space. Figures at the back are softened by the haze."),
sp(.83,.88,.13,"Jug and stool","A small inlaid table and a painted jug and basin stand on the floor, the kind of objects the artist collected for his studio. Their crisp surfaces contrast with the soft skin.")])

A('Q39926338','en:Lilith (John Collier painting)',"""A nude woman with long golden hair stands in a dark wood, a great snake coiled about her legs and body, its head resting on her shoulder.
John Collier painted this around 1887 to 1889 in the manner of the Pre-Raphaelites. Lilith is a figure from Mesopotamian and Jewish legend, sometimes said to be the first wife of Adam. Rather than recoiling from the serpent, she bends her cheek to it. The picture is in the Atkinson Art Gallery in Southport. The warm flesh and dark green setting give the picture a rich, hushed intensity.""",[
sp(.45,.18,.16,"Embrace of the head","With closed or lowered eyes she inclines her face to the snake's, a gesture of affection that reverses the usual fear. Her expression suggests contentment and complete trust."),
sp(.5,.65,.22,"Coiled serpent","The thick mottled body winds several times around ankles, knees and hips, binding woman and creature into one rising form. Its patterned scales contrast strongly with her smooth skin."),
sp(.3,.35,.16,"Golden hair","Loose waves fall to below her waist, glowing against the shadowed foliage, a feature dear to painters of this circle. It gleams in places."),
sp(.75,.55,.2,"Dense forest","Dark greenery closes behind with hardly any sky, a secluded setting that sets off the pale skin. The trunks and leaves merge into deep shadow."),
sp(.5,.93,.14,"Forest floor","Her feet rest among small plants and earth, painted closely enough to place the legend in a real, damp woodland. Fallen leaves and low shoots surround her ankles.")])

A('Q180632','en:Pope Paul III and His Grandsons',"""The aged pope sits hunched in his chair and turns sharply towards a young man who bows before him, while a cardinal stands behind.
Titian painted this in Rome in 1545 and 1546 for the Farnese family. The cardinal is Alessandro and the bowing youth Ottavio, the pope's grandsons. The tense glances have often been read as a picture of intrigue within a ruling family, and parts were left unfinished. It hangs in the Capodimonte museum in Naples. The warm reds and lively brushwork give the group unusual immediacy.""",[
sp(.45,.55,.15,"The old pope","Small, stooped and wrapped in velvet, he fixes a suspicious eye on the newcomer. Age and sharpness are shown together without flattery. His long beard is white."),
sp(.77,.4,.14,"Ottavio bowing","Bending low with a smile, the young man seems to pay homage, yet his posture has been seen as calculating. His bowed back makes a sweeping curve."),
sp(.2,.25,.13,"Cardinal Alessandro","In red robes he stands upright by the chair and looks out at us, apart from the exchange beside him. A red cap marks his rank in the church."),
sp(.5,.15,.22,"Red drapery","The curtain and table cloth bathe the scene in crimson tones, painted with loose and vigorous strokes. It unites the three figures in one space."),
sp(.62,.78,.14,"Sketchy passages","Parts of the lower figures and robes remain broadly laid in, evidence that the work was never completely finished. The contrast with the finished faces is clear.")])

A('Q677682','en:Resurrection of Christ (Raphael)',"""Christ rises above an open tomb holding a banner, with angels at his sides and startled soldiers sprawled below in bright clothes.
This is one of Raphael's earliest known works, painted between 1499 and 1502, when he was still close to Perugino. It was probably part of the base of an altarpiece that is now unknown. It once belonged to the Scottish family of the Lords Kinnaird and is now in the São Paulo Museum of Art. The bright colours and orderly design give the small panel great clarity.""",[
sp(.5,.25,.14,"Risen Christ","Draped in red, he stands calmly on a small cloud and raises his hand, at the top of a strictly balanced design. The banner is a traditional sign of victory."),
sp(.5,.75,.16,"Sarcophagus","The marble tomb with coloured panels stands open in the middle, drawn in careful perspective as the centre of the space. It is decorated in red."),
sp(.2,.82,.17,"Waking guards","Soldiers in vivid hose twist and shield their eyes, their varied poses showing the young painter's interest in movement. Their weapons and shields lie scattered around them."),
sp(.82,.25,.15,"Flying angels","A pair of angels with fluttering ribbons mirror one another on either side of Christ. Long scrolls of cloth curl through the sky. They hover."),
sp(.28,.55,.12,"Approaching women","In the middle distance the holy women walk towards the tomb to anoint the body, not yet knowing it is empty. Their dark robes contrast with the bright soldiers.")])

A('Q1243299','en:The Abduction of Europa (Rembrandt)',"""A white bull plunges into the water carrying a young woman, who looks back at her companions on the bank beneath a dark mass of trees.
Rembrandt painted this small oak panel in 1632, one of his rare subjects from classical myth, taken from Ovid. Jupiter has disguised himself as a bull to carry off the princess Europa. The painter sets the story in a broad landscape with a carriage and a distant port. It is in the J. Paul Getty Museum. The small scale is matched by very fine detail.""",[
sp(.17,.85,.13,"Europa and the bull","She grips the animal's neck and twists round as it wades out. The white hide and her rich dress flash against the dark water."),
sp(.57,.75,.13,"Companions","One woman throws up her hands while another clasps hers in her lap, two different responses to sudden loss. Their brightly lit dresses stand out against the trees."),
sp(.68,.48,.16,"The carriage","A gilded coach with a great parasol and a driver rising in alarm waits under the trees, an exotic detail of royal state. It gleams."),
sp(.62,.18,.22,"Dark grove","A heavy canopy of foliage fills much of the sky and frames the women, throwing the brightness of sea and horizon into contrast. Light catches their edges."),
sp(.12,.55,.16,"Distant harbour","Faint buildings and cranes show a busy port in the haze, perhaps recalling the merchant cities of the painter's own country. Water lies calm before it.")])

A('Q1111394','en:The Prodigal Son in the Brothel',"""A laughing man in a plumed hat lifts a tall glass and turns towards us, with a young woman perched on his lap.
Rembrandt painted this around 1635, using himself and his wife Saskia as models. The scene is that of the Prodigal Son in the Gospel parable, wasting his inheritance in a tavern. Signed but not dated, the canvas seems to have been trimmed. It hangs in the Old Masters Picture Gallery in Dresden. The warm light and lively pose draw the viewer straight into the party.""",[
sp(.65,.5,.16,"The reveller","With a broad grin, sword and feathers, the painter casts himself as the spendthrift son in all his careless finery. His face is flushed with drink and high spirits."),
sp(.42,.3,.14,"Saskia","Seated with her back to us, she turns her head with a cool, composed look that does not share his laughter. Her small mouth is closed and unsmiling."),
sp(.52,.15,.13,"Raised glass","The tall flute of pale drink is lifted high as a toast to the viewer, inviting us to join the company. The glass catches the light."),
sp(.3,.65,.2,"Rich costume","Velvet, embroidery and gold chains are picked out in warm lights, the sort of dress the painter liked to keep in his studio. It glows."),
sp(.12,.2,.17,"Shadowed wall","A slate, faintly visible in the gloom, served in taverns to record the drinks owed, a hint that the bill will come. A curtain hangs at the other side.")])

A('Q1248830','en:Victory Boogie Woogie',"""A square canvas turned on its point is covered with a restless grid of small blocks in red, yellow, blue, white and black.
Piet Mondrian worked on this in New York from 1942 and left it unfinished at his death in 1944; he was still changing it days before. Pieces of coloured tape and paper remain on the surface. The title looks forward to the end of the war. It has been in the Kunstmuseum in The Hague since 1998. Its flickering colour gives the large square an energetic, unsettled movement.""",[
sp(.5,.3,.14,"White rectangles","Larger pale fields open among the small squares near the upper part, giving places of rest within the rapid rhythm. Their edges are slightly uneven close up."),
sp(.3,.45,.14,"Broken lines","What had once been continuous bands are split into many little units of colour, so that the whole surface seems to flicker. The rhythm is quick."),
sp(.5,.72,.16,"Primary blocks","Solid red and blue shapes stand out near the lower point like heavier beats among the lighter ones. The colours are limited to a very few."),
sp(.82,.52,.14,"Diamond edge","Turning the square makes the grid run into slanting sides, so that the pattern seems to continue beyond the canvas. The corners of the diamond point outward sharply."),
sp(.2,.6,.13,"Traces of work","Layered scraps and uneven patches show the artist still testing positions, a record of a painting in progress. The surface is thicker in the reworked places.")])

A('Q2276546','en:La donna gravida',"""A woman in a red sleeved dress sits against a dark ground with one hand resting on her rounded stomach.
Raphael painted this portrait in Florence around 1505 to 1506. Pictures of pregnant women were unusual at the time, and the sitter's name is not securely known. The three quarter view and the hands brought forward show what the young painter had learned from Leonardo. It hangs in the Palazzo Pitti in Florence. The simple design and warm colours give the portrait a quiet, solid presence and great directness.""",[
sp(.52,.25,.16,"Calm expression","She looks out with a quiet, somewhat reserved gaze. The direct treatment gives her dignity without any hint of display. Her face is modelled with soft, even light."),
sp(.62,.83,.14,"Hand on the belly","The gentle gesture makes her condition the subject of the picture, a rare frankness in portraits of the period. Rings are visible on her fingers."),
sp(.33,.6,.17,"Full sleeves","Broad red sleeves and a white chemise fill the lower part with strong, simple volumes. Their colour is the brightest in the whole picture."),
sp(.5,.6,.13,"Black band","A dark ribbon crosses the bodice above the waist and sets off the pale skin and linen. It emphasises the fullness of the figure below."),
sp(.42,.14,.15,"Netted hair","Her hair is drawn back under a fine cap, a plain and practical style that frames the broad forehead. A few simple lines define the edge of the cap.")])

A('Q2343939','fr:Saint Sébastien (Raphaël)',"""A young man with long hair, dressed in an embroidered tunic and red cloak, holds a slender arrow between delicate fingers.
Raphael painted this small panel around 1501 to 1502. Instead of the usual nearly naked martyr bound to a tree, he shows Sebastian as an elegant youth whose arrow is the only sign of his death. The graceful pose and gentle face recall Perugino. The picture is in the Accademia Carrara in Bergamo. The clear light and gentle colouring make it a calm, graceful image.""",[
sp(.5,.3,.18,"Gentle face","A smooth oval, half closed eyes and a tilted head give an air of dreamy calm, the manner the young artist took from his master."),
sp(.15,.55,.17,"The arrow","He displays the weapon of his martyrdom as an attribute, holding it lightly with no sign of pain. Its thin shaft runs diagonally across the picture."),
sp(.5,.82,.18,"Embroidered tunic","Fine gold patterns on a dark ground are drawn with a miniaturist's care and show the dress of a well born youth. A fine chain hangs across his chest as well."),
sp(.8,.75,.17,"Red cloak","The mantle falls over one shoulder in a broad area of colour that balances the arrow on the other side. Its warm colour dominates the lower half."),
sp(.5,.1,.2,"Halo and sky","A thin golden ring circles his head against a clear sky, with soft hills low behind the shoulders. The pale distance sets off his dark hair.")])

A('Q2629134','fr:Madone Pasadena',"""The Virgin sits with an open book while the naked Child on her lap looks up at her, with a town and hills behind.
Raphael painted this small panel around 1503, as a young man still working in the manner of Umbria. It is often called the Pasadena Madonna, since it now belongs to the Norton Simon Museum in that Californian city. The reading Virgin was a theme he returned to more than once in these years. The soft colours and open landscape give it a gentle, contemplative mood.""",[
sp(.55,.22,.16,"Lowered eyes","Mary looks down towards her son and the page with a serene, inward expression, her head covered by a dark mantle. A thin halo is barely visible above her."),
sp(.57,.58,.11,"The book","The small volume is held where both can touch it. Its words were understood to foretell the Child's future. Her fingers mark the place in it."),
sp(.35,.68,.18,"The Child","He turns his head up in a lively movement, one hand on the pages, his body softly modelled against the dark dress. A bracelet or cord rings his body lightly."),
sp(.12,.3,.14,"Walled town","Towers and roofs stand on the slope behind, a glimpse of an Italian hill town in clear light. The buildings are tiny beside the figures."),
sp(.85,.35,.15,"Landscape","Trees and distant blue heights recede into a pale evening sky, giving calm and space to the pair. Thin trees stand out against the distance.")])

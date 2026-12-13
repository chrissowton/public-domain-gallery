import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q18384815','en:The Bathers (Courbet)',"""In a shady wood a large woman, seen from behind and loosely wrapped in a white cloth, steps from the water and raises her hand, while a companion sits on the bank.
Gustave Courbet showed this at the Paris Salon of 1853, where it caused a great scandal. Critics attacked the solid, unidealised body at its centre and the freely painted landscape, both of which broke official rules. A collector named Alfred Bruyas bought it and became the painter's friend and patron. The large canvas is in the Musée Fabre in Montpellier.""",[
sp(.45,.5,.15,"The bather","Turning her back to the viewer, she is painted with weight and volume and no attempt at classical grace. It was this frank realism that offended so many visitors."),
sp(.77,.64,.14,"Seated companion","On the ground, with one stocking slipping and arms held out, the other woman looks up at her. Their gestures are oddly theatrical and have puzzled viewers."),
sp(.2,.6,.17,"Rocks and stream","The dark foreground of stones, roots and water is built up in thick paint, with the direct observation the artist brought to the countryside of his home region."),
sp(.5,.15,.25,"Foliage","Dense leaves close the scene almost completely. Their deep greens form a backdrop that makes the pale flesh and white cloth stand out very strongly.")])

A('Q48651005','en:Self-Portrait with a Black Dog',"""A young man with long hair, wrapped in a dark cloak and wide hat, sits on the ground against a rock with a black spaniel beside him.
Gustave Courbet painted this in 1842 and retouched it in 1844. It was among the first of his works to be accepted by the Paris Salon. He shows himself as a confident romantic artist at ease in the open air, looking down at the viewer. The painting is now in the Petit Palais in Paris. The colour is rich and dark against the pale sky.""",[
sp(.44,.22,.13,"The painter's gaze","With chin raised and eyelids lowered, he looks out with an air of self assurance. At the time he was still in his early twenties and little known."),
sp(.66,.45,.13,"The black dog","The spaniel's curly ears and dark coat merge with the cloak, so that animal and master form one mass. Courbet was proud of the dog and wrote about it."),
sp(.17,.5,.13,"Walking stick","A cane with a curved handle leans at the side. With the hat and cloak it suggests a young man who wanders the country with his sketching things."),
sp(.83,.5,.18,"Valley and sky","Beyond the figure the land falls away to a pale distance under a cloudy blue sky, recalling the hills of the region where the artist grew up.")])

A('Q481447','en:Goethe in the Roman Campagna',"""A man in a broad grey hat and a long pale cloak reclines on blocks of ancient stone, with the plain around Rome stretching behind him.
Johann Heinrich Wilhelm Tischbein painted this in 1787, while the writer Johann Wolfgang von Goethe was travelling in Italy and sharing his company. It presents the poet as a thoughtful traveller among the remains of antiquity, and it has become one of the most familiar images of German culture. It has been in the Städel Museum in Frankfurt since 1887.""",[
sp(.24,.28,.11,"Goethe's profile","Seen from the side under the wide brim, he gazes into the distance with a calm, attentive air, as though considering the history of the place."),
sp(.4,.55,.18,"Travelling cloak","The great white wrap falls in broad sculptural folds over his body and gives the pose the dignity of an ancient statue. His legs are crossed at ease below it."),
sp(.82,.57,.15,"Ancient fragments","Carved stone with figures in relief, a capital and ivy lie beside him. They stand for the classical world he had come south to see."),
sp(.5,.4,.18,"Campagna","Ruins, a round tomb, and blue hills lie across the open country, painted in soft, hazy light that sets off the figure. The land fades gently towards the far mountains.")])

A('Q633587','en:Drunkenness of Noah (Bellini)',"""An old man lies asleep and naked on the ground with a bowl and grapes beside him, while three younger men bend behind him.
Giovanni Bellini painted this around 1515, near the end of a very long life. The story comes from the Book of Genesis: Noah, the first to plant a vineyard, grew drunk and lay uncovered. Two sons, Shem and Japheth, covered him respectfully, while Ham mocked him. The free, warm handling shows the old master still changing. It is in Besançon. The scene is compact and solemn.""",[
sp(.45,.75,.2,"Sleeping Noah","Stretched across the whole width, the patriarch lies with his head fallen to one side. His body is painted with tender softness rather than ridicule."),
sp(.55,.2,.14,"Ham","The man in the middle looks on and laughs, spreading his hands. For this disrespect the Bible tells that his descendants were cursed. His open mouth breaks the solemn mood."),
sp(.83,.45,.15,"Son with the cloth","One brother stoops and draws the red drapery over his father, turning his face so as to spare him shame. He looks away from his sleeping father as he works."),
sp(.08,.85,.1,"Grapes and bowl","A bunch of dark grapes and a shallow cup lie on the ground. They explain at a glance what has brought the old man to this state.")])

A('Q948277','en:Man Writing a Letter (Metsu)',"""A young man in black sits at a table covered with a rich carpet and writes, beside an open window in a room with a tiled floor.
Gabriel Metsu painted this around 1664 to 1666, at the height of his career. It is thought to form a pair with a picture of a woman reading a letter, so that the two tell a story of courtship. The fine finish and quiet light invite comparison with Vermeer. It is in the National Gallery of Ireland in Dublin.""",[
sp(.45,.38,.11,"The writer","Bent over his page with long hair falling forward, he is wholly absorbed. His elegant black dress and white collar show a man of good position."),
sp(.3,.65,.2,"Turkish carpet","Thrown over the table as a cloth, the patterned rug was a costly import. Its reds and blues are painted knot by knot with great skill."),
sp(.77,.2,.17,"Framed picture","A landscape in an elaborate gilded frame hangs on the pale wall. It signals the taste and wealth of the household. It shows riders among dark trees under a cloudy sky."),
sp(.2,.2,.17,"Open window","Leaded panes swing inward and let daylight fall across the desk. The painter follows the light carefully over glass, wood and paper. Light catches the small panes and their dark frame.")])

A('Q1054459','en:Pisa Altarpiece',"""Christ hangs on the cross against a golden sky, with his mother and Saint John standing at either side and Mary Magdalene kneeling with arms flung wide.
Masaccio painted this in 1426 as the top panel of a large altarpiece for a chapel of the Carmelite church in Pisa. The parts were later separated. Because it was to be seen from below, the body is foreshortened and the head seems sunk into the chest. It is in the Capodimonte museum in Naples. The gold ground gives it a solemn and timeless air, while the figures stand with real weight.""",[
sp(.5,.22,.16,"Christ","The head sits low between the shoulders, with hardly any neck showing. Seen from the floor of the chapel, this would look like a head bowed forward in death."),
sp(.47,.75,.15,"Mary Magdalene","Seen from behind in a great red cloak, with yellow hair loose, she throws up her arms. Her cry is the most violent gesture in the panel."),
sp(.17,.6,.14,"The Virgin","Wrapped in deep blue, she stands like a column with hands clasped. The simple, heavy form gives her grief a grave strength. Her blue mantle falls to the ground in long heavy folds."),
sp(.77,.6,.13,"Saint John","The beloved disciple inclines his head and presses his hands together near his face, a quieter and more inward expression of sorrow. His red mantle falls in long heavy folds from his shoulder.")])

A('Q1028282','en:Apollo and Daphne (Pollaiuolo)',"""A young man clasps a running girl whose raised arms have already turned into two great bushes of laurel.
This small panel, painted around 1470 to 1480, is attributed to Piero del Pollaiuolo, perhaps working with his brother Antonio. In Ovid's Metamorphoses the god Apollo pursues the nymph Daphne, who prays to escape and is changed into a laurel; the tree then becomes sacred to him. A wide river valley stretches behind them. It is in the National Gallery, London. The tiny scale and bright detail make it a jewel of its period.""",[
sp(.3,.2,.2,"Laurel arms","Where her hands should be, thick clusters of dark leaves spread against the sky. The change is shown at its most surprising moment. Some of the twigs reach almost to the top."),
sp(.55,.55,.14,"Daphne","Her face is calm and her body still strides forward, though one leg is already fixed to the ground as the transformation begins. Her fair hair streams out behind her as she runs."),
sp(.35,.75,.17,"Apollo","Dressed like a fashionable Florentine youth, the god lunges and wraps both arms around her, only to find that she is escaping him. His legs are still spread wide in mid stride."),
sp(.82,.7,.16,"River valley","Winding water, fields and distant hills recall the landscape of Tuscany and give the tiny scene an impression of great space. The low horizon makes the two figures loom very large.")])

A('Q1103170','fr:Lucrèce (Véronèse)',"""A woman in pearls and a green cloak bows her head and draws a dagger towards her breast.
Paolo Veronese painted this in the early 1580s. It shows the Roman matron Lucretia, who after being violated by the king's son took her own life to defend her honour and that of her family. Instead of a violent scene, the painter gives a quiet, private moment, with rich fabrics and soft light. The canvas is in the Kunsthistorisches Museum in Vienna. The mood is hushed and grave throughout the whole picture.""",[
sp(.42,.3,.14,"Bowed face","With lowered eyes and parted lips she seems withdrawn into grief and resolve. Her elaborate fair hair is dressed with pearls. A jewelled band and earrings catch the light."),
sp(.62,.53,.13,"The dagger","The blade is held close against her body and half hidden by cloth, so that the fatal act is suggested with great restraint. Her hand grips the hilt firmly near her chest."),
sp(.45,.75,.2,"Green drapery","Heavy emerald satin, broken by gleaming highlights, fills the lower part and shows the painter's celebrated gift for colour. A gold bracelet circles the wrist that rests against it."),
sp(.8,.2,.18,"Brocade curtain","A patterned hanging glimmers in the shadow behind, placing her in an enclosed room away from any witness. Flowers and leaves seem woven into its surface.")])

A('Q1131476','en:Deposition of Christ (Bronzino, Besançon)',"""The pale body of Christ lies across his mother's lap, surrounded by a close crowd of mourners, with angels circling above under an arched top.
Bronzino painted this in the early 1540s, completing it by 1545 for the chapel of Eleonora of Toledo, duchess of Florence. It was soon sent away as a diplomatic gift, and the painter made a replacement. The clear colours and polished, statue like figures are typical of his courtly style. It is in the museum at Besançon. The composition is dense, elegant and strangely calm.""",[
sp(.35,.66,.18,"The body of Christ","Smooth and luminous as marble, it is displayed towards the worshipper in a long curve, showing little sign of the suffering endured. His head falls back against his mother's arm."),
sp(.55,.6,.13,"The Virgin","In brilliant blue, she supports her son and looks down at him. The costly colour makes her the centre of the whole group. Her face is pale and turned towards his."),
sp(.5,.2,.25,"Angels","Small winged figures tumble across the blue sky carrying the cross, the column and other instruments of the Passion. Their twisting poses fill the whole arched upper part."),
sp(.88,.75,.14,"Mary Magdalene and mourners","Women and men press in from both sides with varied gestures of sorrow, their faces calm and finely drawn. One holds his feet and gazes at them with tenderness.")])

A('Q1150402','fr:La Vierge aux chérubins (Mantegna)',"""The Virgin holds the standing Child close, while a crowd of small winged heads fills the sky around them, singing.
Andrea Mantegna painted this around 1485 for the private devotion of the duchess of Ferrara. The panel seems to have been cut down. The strongly modelled figures and the cloud of cherubs, each with its own face, create an image that is both intimate and crowded with heavenly life. It is in the Brera gallery in Milan. The colours of the faces and clouds are warm and lively.""",[
sp(.57,.3,.15,"The Virgin","Her head inclines gently towards her son, with a grave and thoughtful look. Her dark mantle gives a solid ground for the pale child."),
sp(.43,.55,.15,"The Child","Standing on his mother's lap, he puts an arm up towards her. The body is drawn with the firmness of a small statue. His curls are picked out in touches of warm gold."),
sp(.4,.1,.17,"Singing cherubs","Their open mouths show that they are making music. No two are quite alike, as if studied from real children's expressions. Some look up while others turn towards one another."),
sp(.88,.4,.15,"Clouds","Soft rolls of cloud support the winged heads and remove the holy pair from any earthly room or landscape. Their grey forms swirl behind every one of the heads.")])

A('Q1239065','en:Ecce Homo (Mantegna)',"""Christ, crowned with thorns and bound with a rope, stands close to the front while harsh faces press in behind him.
Andrea Mantegna painted this around 1500, late in his career. The title means behold the man, the words with which Pilate showed the prisoner to the crowd. Papers at the top carry the shout to crucify him. The tight half length design forces the viewer to meet the victim face to face. It is in the Musée Jacquemart-André in Paris. The narrow space leaves no escape for the eye and makes the confrontation intense.""",[
sp(.5,.3,.14,"Christ's face","Weary and silent, he looks slightly downward. The fine lines of the hair and beard are drawn with the precision for which the painter was known."),
sp(.45,.75,.18,"The rope","A cord loops round his neck and knots over his chest, binding his arms. It makes him a captive in the most literal way."),
sp(.85,.35,.13,"Accuser in a turban","A wrinkled face with open mouth pushes forward at his shoulder, a sharp contrast with the restraint of the central figure. The striped headdress is painted in yellow and pale tones."),
sp(.17,.08,.14,"Written cries","Slips of paper bear the Latin words demanding crucifixion, so that the noise of the mob is given visible form. They are pinned at either side above the halo.")])

A('Q1626128','en:Homage to Delacroix',"""A group of men in dark clothes stands and sits around a framed portrait, with a bunch of flowers placed before it.
Henri Fantin-Latour painted this in 1864, the year after the death of Eugène Delacroix, whom the younger painters admired. It gathers artists and writers who later became well known, including Manet, Whistler and Baudelaire, and the painter himself in a white shirt. Most look out at the viewer, not at the portrait. It was shown at the Salon and is in Paris. The warm tones unite the group.""",[
sp(.51,.25,.14,"Delacroix's portrait","The honoured painter looks down from a gilt frame in the middle. His likeness was based on a photograph, and it presides over his admirers."),
sp(.22,.7,.13,"The painter in white","Seated with a palette, in a light shirt that stands out among the dark coats, Fantin-Latour places himself in the company. Long loose sleeves and the palette catch the eye."),
sp(.69,.38,.11,"Manet","Standing near the frame with fair hair and beard, he is one of the young painters who claimed Delacroix as an ancestor. His glance meets ours with a confident and direct air."),
sp(.53,.8,.11,"Bouquet","Fresh flowers laid at the foot of the portrait give the gathering the character of a memorial. Their bright colours stand out against the sober black clothes.")])

A('Q1629015','en:Holy Allegory (Bellini)',"""On a marble terrace beside a calm lake, saints and other figures stand quietly while small children play around a potted tree.
Giovanni Bellini painted this around 1490 to 1500. No record tells who ordered it or what it means, and many explanations have been offered, from a meditation on paradise to an allegory of redemption. The still air and clear reflections give it a dreamlike calm that has made it one of his most admired puzzles. It is in the Uffizi. The colours are soft and glowing in the evening light.""",[
sp(.18,.65,.12,"Enthroned woman","Seated under a canopy with hands joined, she is usually taken to be the Virgin, though nothing states it outright. A saint in red and another in blue stand nearby."),
sp(.53,.8,.12,"Children and tree","Little figures gather fruit and play around a tree in a vase. They are central to the composition and to its riddle. One child seems to shake the branches to bring fruit down."),
sp(.86,.72,.13,"Saints at the side","An old man and a youth pierced by arrows, often identified as Job and Sebastian, stand with bowed or thoughtful heads. Their bare figures stand near the white balustrade."),
sp(.45,.25,.22,"Lake and hills","Across the water lie rocks, houses and a hermit's refuge under a sky of soft clouds, painted with loving detail. The reflections lie almost perfectly still on the surface.")])

A('Q1863885','en:Moses Defends Jethro\'s Daughters',"""A tangle of powerful naked men fights across the whole canvas, while a young woman looks on in alarm from the side.
Rosso Fiorentino painted this around 1523 to 1524. In the Book of Exodus, Moses drives off shepherds who are keeping the daughters of Jethro from watering their flock, and later marries one of them. The crowded, flattened design and twisted bodies show the restless invention of the early Mannerist painters. It is in the Uffizi. The energy of the design startled even admirers of its time and later.""",[
sp(.42,.35,.17,"Moses","Striding over the fallen with fist raised, the young hero is the source of all the violence. His body is a study in strained muscle."),
sp(.4,.82,.22,"Fallen shepherds","Men lie sprawled and twisted in the foreground, their limbs overlapping so that it is hard to tell one from another. One lies with his head thrown towards the viewer."),
sp(.85,.22,.14,"Startled daughter","Standing apart with a pale face and light dress, she raises her hands. She gives the struggle its reason and its witness. Her pale blue dress is a cool note among the flesh."),
sp(.83,.45,.11,"Flock","The heads of animals peer in behind the fighters, a reminder that the quarrel is about water at a well. A white cow and a ram can be made out.")])

A('Q2017819','en:Portrait of a Lady (Correggio)',"""A woman in a black and white gown sits under a tree and offers a shallow silver bowl, looking out with a slight smile.
Correggio painted this around 1517 to 1520; portraits are rare among his works. Its style is close to the decorations he made in Parma about that time. Who she was is not certain, and writers have proposed learned ladies of the region, pointing to the inscription in the bowl. The painting has been in the Hermitage in Saint Petersburg since 1925.""",[
sp(.45,.28,.14,"Her expression","A direct glance and faint smile give her an air of intelligence and composure. Her braided hair is bound in a broad headdress. Her eyes follow the viewer with calm interest."),
sp(.27,.8,.12,"Silver bowl","Held out on her fingers, the vessel carries Greek lettering that refers to a drink that drives away grief. Her other hand rests gently at its edge."),
sp(.45,.55,.18,"Gown","The black and white dress with gathered bodice is painted with soft transitions of light over its folds. A thin dark cord hangs across the white linen."),
sp(.85,.35,.17,"Landscape and sky","On one side the dark leaves give way to a hazy blue distance, which opens up the space around the sitter. A low line of hills closes the distance on that side.")])

A('Q2349652','en:Still-Life with Partridge and Gauntlets',"""A dead partridge, a pair of iron gauntlets and a crossbow bolt hang together against a plain wooden board.
Jacopo de' Barbari, a Venetian who worked for German courts, painted this in 1504 on limewood. It is often counted among the earliest independent still life paintings in Europe. The objects are shown life size with their shadows, so that they might be mistaken for real things hanging on a wall. It is in the Alte Pinakothek in Munich. Its plain design shows great confidence in observation.""",[
sp(.3,.55,.17,"Partridge","The bird hangs head down, its grey and russet plumage painted feather by feather with patient observation. One wing is slightly loose and the feet point upward."),
sp(.55,.35,.18,"Gauntlets","Polished metal gloves catch gleams of light. Their hard surface is set deliberately against the softness of the feathers. Their joints and rivets are drawn with precise care."),
sp(.45,.17,.2,"Crossbow bolt","The slender shaft crosses the top of the group and ties the objects together, with a hint of hunting. Its pointed head juts out to one side of the armour."),
sp(.65,.85,.12,"Folded paper","A small slip fixed to the board carries the painter's name and date, painted to look as if pinned there. Its creases cast tiny shadows on the wood.")])

A('Q2510869','en:Concert in the Egg',"""A company of singers crowds inside a huge cracked egg around an open music book, surrounded by odd creatures and objects.
This picture was once thought to copy a lost work by Hieronymus Bosch and is now considered to be based on one of his drawings. It dates from around the middle of the sixteenth century. While the group sings with great earnestness, small acts of theft and folly go on unnoticed. It is in the Palais des Beaux-Arts in Lille. The humour carries a clear moral about foolish distraction.""",[
sp(.8,.4,.13,"Music book","A large volume with notation is held open for the choir. Their concentration on it leaves them blind to everything else. Its pages are yellow and covered with red and black marks."),
sp(.5,.35,.2,"Singers","Men and women in hoods and hats pack together with open mouths, led by one who beats or points the time. An owl like bird and a funnel hat rise above the heads."),
sp(.35,.68,.13,"Lute player","A dark little figure sits on the shell below with an instrument, adding its own accompaniment to the song. A shadowy creature lurks close to the instrument."),
sp(.13,.2,.13,"Hanging basket","A basket and jug hang from a bare branch, among birds. Such details belong to the world of proverbs and jokes about foolishness. The bare tree spreads its twigs against a pale sky.")])

A('Q3210265','en:Madonna of the Caves',"""The Virgin sits on a rock with the sleeping or resting Child in her lap, before a strange jagged cliff and a distant quarry.
Andrea Mantegna painted this small panel around 1488 to 1490. It takes its name from the stone quarry in the background, where workers shape a column, a slab and a tomb. These have been understood as signs of the death and burial to come. The minute detail rewards close study. It is in the Uffizi. Its colours are deep and jewel like despite the small size.""",[
sp(.52,.28,.13,"The Virgin","With head bowed towards her son, she looks pensive. Her broad blue mantle spreads over the rock like a second mass of stone. Her halo is a thin ring of gold."),
sp(.58,.45,.11,"The Child","Held across her knee, the infant leans back against her arm, a tender and natural pose within so hard a setting. His small hand rests against her dress."),
sp(.3,.3,.15,"Jagged rock","A towering formation with sharp layers rises behind the pair. Such sculpted geology was a speciality of the painter. Its ridges catch a warm light along one side."),
sp(.82,.5,.13,"Quarry workers","Tiny figures cut and carve blocks of stone, one of the pieces taking the form of a sarcophagus. Their work goes on far from the quiet mother.")])

A('Q3428050','en:Christ Surrounded by Singing and Music-Making Angels',"""Across three wide panels, Christ in the middle gives a blessing while angels sing and play instruments on golden clouds.
Hans Memling painted these around 1489 for the high altar of the monastery church of Santa María la Real in Nájera, commissioned by Spanish merchants. They formed only the upper part of a much larger altarpiece. The varied instruments are shown so faithfully that musicians study them. The panels are in the Royal Museum of Fine Arts in Antwerp. The gold background gives the whole company a radiant setting.""",[
sp(.5,.5,.07,"Christ","Crowned and robed in red, holding an orb with a cross, he raises his hand in blessing at the centre of the heavenly choir."),
sp(.4,.55,.07,"Singers","Angels close beside him hold open books and sing. Their calm faces and jewelled diadems are painted with great care. Their wings rise in dark colours behind their shoulders."),
sp(.18,.55,.13,"Instruments on one side","A psaltery, strings and other instruments are played by richly vested angels, each shown in the act of performing. Sheets and strings are shown with exact care."),
sp(.82,.55,.13,"Instruments on the other","Trumpets, a portable organ, a harp and a fiddle complete the orchestra, balancing the group across from them. The players turn towards one another as if keeping time.")])

A('Q3464453','fr:Sainte Agathe (Zurbarán)',"""A young woman in a flowing red cloak stands in three quarter view against darkness, carrying two breasts on a dish.
Francisco de Zurbarán painted this in the 1630s. Saint Agatha was an early martyr of Sicily who, according to legend, had her breasts cut off for refusing a Roman official. As was usual in images of saints, she presents the sign of her suffering calmly, restored and dignified. The painting is in the Musée Fabre in Montpellier. The plain dark ground makes the colours glow with great strength.""",[
sp(.5,.2,.14,"Her face","She turns towards the viewer with a serious, serene look and no trace of pain, a saint already beyond her ordeal. A thin ribbon holds back her dark hair."),
sp(.3,.37,.11,"The dish","The plate with its offering identifies her at once. It is shown in a plain, restrained way that avoids any display of horror. She holds it with both hands at waist height."),
sp(.75,.55,.14,"Red cloak","The long drapery falls behind her and streams to the ground, a colour linked with martyrdom that glows against the dark. Its broad sweep gives movement to an otherwise still figure."),
sp(.45,.7,.17,"Skirt and bodice","Yellow sleeves, a blue bodice and a pale rose skirt are painted with the weighty, clear folds for which the artist is admired. She seems to step forward slowly as if in procession.")])

A('Q3607621','en:Portrait of a Halberdier',"""A young man in a cream doublet and red cap stands with one hand on his hip and the other holding the staff of a long weapon.
Pontormo painted this in Florence around 1529 to 1530, though a later date has also been argued. The sitter is often identified as Francesco Guardi, a young nobleman, during the siege of the city, but that is uncertain. The pose joins proud display with a hint of vulnerability. The painting is in the J. Paul Getty Museum. The cool clear colour and strange stillness are typical of his art.""",[
sp(.5,.17,.13,"Youthful face","Large eyes look straight out from a smooth face. The expression is alert and a little uncertain, at odds with the martial pose. His red cap carries a small badge."),
sp(.13,.45,.14,"Halberd","The pole of the weapon runs up the side of the picture and marks him as a defender, whether in fact or in role."),
sp(.5,.45,.2,"Doublet","The padded, pale satin with full sleeves swells the chest and shoulders, painted in subtle folds and a single cool tone. A thin gold chain hangs across the front of it."),
sp(.55,.82,.18,"Red hose and belt","Vivid red breeches and a sword hilt complete the fashionable military dress of a well born youth. One hand rests near his hip and the weapon.")])

A('Q3797775','en:Coronation of the Virgin (Lorenzo Monaco, Uffizi)',"""Beneath three gilded pointed arches Christ places a crown on his mother's head, while ranks of saints and angels look on.
Lorenzo Monaco, a painter who had been a monk, completed this huge altarpiece in February 1414 for the Camaldolese monastery of Santa Maria degli Angeli in Florence. It keeps its elaborate frame with pinnacles and small scenes below. The bright colours and flowing lines represent late Gothic painting at its height. It is in the Uffizi. Gold covers much of the surface and catches the light.""",[
sp(.48,.6,.11,"The coronation","Christ and Mary sit facing one another on a shared throne, robed in white and blue, as he sets the crown upon her. A burst of angels kneels on the starry blue floor below."),
sp(.25,.62,.13,"Ranks of saints","Holy men and women in coloured habits kneel and stand in tiers, each with a golden halo and an identifying attribute. Their rich robes in pink, green and gold alternate along the rows."),
sp(.46,.18,.1,"Pinnacle figures","At the summits of the frame, separate small panels show the Redeemer and the figures of the Annunciation. Slender gables rise above each of the three arches."),
sp(.5,.93,.22,"Predella","The strip along the base contains little narrative scenes, mostly from the life of Saint Benedict and from the infancy of Christ. The small scenes are framed separately in gold.")])

A('Q3842436','en:Madonna and Child with Saint Peter Martyr',"""The Virgin sits before a red curtain with the Child, while a saint with a blade in his head presents a small child, with hills behind.
Lorenzo Lotto painted this in 1503 while working in Treviso; it is his earliest known work, dated on the back. The saint is Peter Martyr, a Dominican killed by a blow to the head. The small figure before him has been read as the young John the Baptist. It is in the Capodimonte museum in Naples. The warm light and rich red curtain unite the group.""",[
sp(.45,.25,.13,"Peter Martyr","In the black and white habit of his order, with the weapon of his death shown calmly in place, he bends towards the holy pair."),
sp(.83,.67,.12,"The Child","Seated on his mother's knee, he raises a hand in blessing towards the little figure and the saint. He is bare and plump, seated on a white cloth."),
sp(.45,.83,.11,"Small child","With hands joined or crossed, the young one looks up in devotion, held forward by the friar's hand. He is seen only from the chest upward."),
sp(.18,.4,.18,"Landscape","Hills, a town and a cloudy evening sky open behind, showing the young painter's gift for atmosphere. The blue distance leads the eye far beyond the figures.")])

A('Q3842501','en:Madonna with Sleeping Child (Mantegna)',"""The Virgin cradles her sleeping baby and presses her cheek to his head, against a plain dark ground.
Andrea Mantegna painted this around 1465 to 1470 in glue tempera on canvas, for private devotion. He left out the usual haloes, giving the picture a simple and intimate tenderness. The pose of cheek against head draws on reliefs by the sculptor Donatello. The painting is now in the Gemäldegalerie in Berlin. The warm muted colour adds to the hushed mood of the whole image, which feels very close.""",[
sp(.45,.3,.16,"The mother","Her eyes are open and sorrowful while the child sleeps. She seems to be thinking of what the future holds for him. A veil with a gold edge covers her hair."),
sp(.3,.65,.17,"The sleeping child","Wrapped closely, with closed eyes and parted lips, he is shown with the heavy ease of real infant sleep. His head rests against her chin and throat."),
sp(.3,.55,.11,"Supporting hand","Her long fingers hold the back of his head, a gesture both practical and protective at the centre of the design. The fingers spread to take the whole weight of the head."),
sp(.75,.7,.2,"Brocade and mantle","A patterned garment and dark cloak enfold the two, joining their bodies into one closed shape. The pattern is now soft and faded in places.")])

A('Q3842596','en:Madonna of the Red Cherubim',"""The Virgin holds the Child on her knee and returns his gaze, while a row of bright red winged heads floats in the sky above.
Giovanni Bellini painted this around 1485. The red cherubs, which give the picture its name, contrast sharply with the blue of the sky and of Mary's mantle. A low parapet separates the holy figures from the viewer, and a quiet lake landscape lies behind. The panel is in the Accademia in Venice. The effect is at once tender and solemn.""",[
sp(.5,.12,.3,"Red cherubim","Winged heads painted entirely in red hover among the clouds. In medieval thought such colour belonged to the highest angels, burning with love. Their red contrasts vividly with the blue around them."),
sp(.53,.3,.12,"Mary's glance","She looks down sideways at her son with a gentle, serious attention that answers his upward look. A white veil frames the oval of her face."),
sp(.68,.55,.14,"The Child","Plump and lively in a light shift, he sits on her knee and tips back his head to see her face. His bare feet and legs are softly modelled in warm light."),
sp(.15,.7,.13,"Lake landscape","Low shores and still water recede under a pale horizon, a calm setting typical of the painter. Small buildings and trees line the far bank.")])

A('Q3850306','en:Martyrdom of Four Saints (Correggio)',"""A kneeling man in dark clothes and a woman in bright drapery await their executioners, while others lie dead at the side and angels appear above.
Correggio painted this around 1524 for a chapel in the church of San Giovanni Evangelista in Parma, commissioned by a local nobleman. The four are early Christian martyrs, among them Placidus and his sister Flavia. Instead of terror, their faces show an ecstatic acceptance. It is in the National Gallery of Parma. The soft light and swirling movement look forward to the Baroque.""",[
sp(.38,.45,.13,"Saint Placidus","On his knees with eyes turned up, he offers his neck calmly. His stillness contrasts with the motion all around him. His dark habit forms a heavy shape against the rocks."),
sp(.66,.55,.16,"Saint Flavia","As a sword is driven towards her, she raises her face with a look of rapture, wrapped in blue and golden drapery. Her yellow cloak swirls round her as she sinks."),
sp(.12,.45,.17,"Executioner","Seen from behind with arm drawn back, a muscular man prepares to strike, his twisting body filling one side. He wears a pale shirt that slips from one shoulder."),
sp(.82,.1,.15,"Angel","A heavenly messenger descends through the trees bearing the palm of martyrdom, promising a reward to the dying. His pale wings and drapery flash among the dark leaves.")])

A('Q3649209','en:Our Lady of the Don',"""The Virgin bends her head to touch cheeks with the infant Christ, who sits on her arm in a golden robe, on a pale ground.
This Russian icon of the late fourteenth century is often attributed to Theophanes the Greek or his circle; its origin is debated. It takes its name from the Don, and tradition connected it with the Cossacks and with Prince Dmitry Donskoy. It is of the type called the Virgin of Tenderness. It is in the Tretyakov Gallery in Moscow. The warm colours and calm shapes give it great dignity.""",[
sp(.5,.25,.15,"Mary's face","Long eyes, a narrow nose and small mouth give a solemn, loving expression. Her gaze is turned towards her son and beyond him. A small star marks the veil over her brow."),
sp(.37,.45,.13,"Touching cheeks","The child presses his face to hers, the gesture that defines this type of icon and speaks of intimacy and foreknowledge. His small arm reaches round towards her neck."),
sp(.45,.7,.17,"Golden garments","The infant's robe is covered with fine gold lines, a sign of divine light, and his bare feet rest on his mother's hand. The gold lines shimmer across the whole of the little figure."),
sp(.68,.6,.17,"Dark mantle","The deep brown red veil with a fringed border falls in a broad shape that encloses both figures. Small gold ornaments mark it in places.")])

A('Q3922376','en:Procession in St. Mark\'s Square',"""A long procession of white robed brothers crosses a vast square in front of a domed church glittering with gold.
Gentile Bellini painted this around 1496 for the Scuola Grande di San Giovanni Evangelista in Venice. It records the feast of Saint Mark, when a merchant praying before the brotherhood's relic of the True Cross was said to have obtained his son's recovery. The square and basilica are shown in remarkable detail. It is in the Accademia. The wealth of detail makes it a priceless record of the city.""",[
sp(.5,.25,.2,"Saint Mark's basilica","The church spreads across the background with its arches, mosaics and domes, a precious record of how it looked before later changes. Its golden figures gleam against the pale stone and sky."),
sp(.47,.75,.11,"The reliquary","Under a canopy the brothers carry the golden shrine that holds the relic, the object of the whole ceremony. Tall candles surround the canopy as it moves along."),
sp(.57,.73,.09,"Kneeling merchant","A man in red on his knees among the walkers is identified as the father praying for his injured son. He is easy to miss among the many walkers."),
sp(.83,.55,.17,"Crowd in the square","Officials, citizens and visitors stand or stroll across the pavement, dressed in the fashions of the city. Long rows of buildings close the sides of the piazza.")])

A('Q3937422','en:Portrait of a Man with a Roman Coin',"""A man with thick dark curls and a black cap looks out and holds up an ancient coin between his fingers, with a landscape behind.
Hans Memling painted this in the 1470s. The coin bears the head of the emperor Nero. The sitter is not certainly known; he has been thought to be an Italian living in Bruges, perhaps a collector of antiquities, since such merchants often had their likenesses made by the painter. It is in the Royal Museum of Fine Arts in Antwerp.""",[
sp(.53,.33,.16,"The sitter","Turned three quarters, with steady brown eyes, he is observed closely down to the stubble and the veins of his face. His lips are firm and his chin shows a shadow."),
sp(.82,.9,.1,"Roman coin","Held out near the frame, the coin shows an emperor's profile and suggests an interest in the ancient world. The fingers are shown with great delicacy."),
sp(.45,.75,.2,"Black coat","The plain dark garment with a white collar keeps all attention on the face and the hand. A thin cord ties the collar at the neck."),
sp(.87,.6,.11,"Landscape","A palm tree, water and a swan appear beneath a clear sky, details that have prompted guesses about his identity. The distant view is painted in soft blue and green.")])

A('Q3937473','fr:Portrait de Bartolomeo Panciatichi',"""A man with a long reddish beard, in black with red sleeves, stands before pale buildings and looks steadily out, a dog at his side.
Bronzino painted this around 1540. Bartolomeo Panciatichi was a Florentine humanist and public figure, and the painter later portrayed his wife too. The hard, clear drawing and cool composure are characteristic of the court portraits Bronzino made in Florence. The panel is in the Uffizi. The smooth surfaces and dark costume give the portrait great dignity and a distant, formal air.""",[
sp(.47,.22,.15,"His face","Pale eyes and a finely combed forked beard are painted with enamel like precision, giving an air of reserve and intelligence. His black cap is set low over his brow."),
sp(.3,.77,.16,"Book in hand","He keeps his place in a small volume with one finger, a sign of learning and literary interests. The bright red sleeve draws the eye to his hand."),
sp(.83,.93,.11,"Black dog","A dog's head appears at the lower corner beside the resting hand, often understood as a sign of loyalty. The animal is so dark that it is easy to overlook."),
sp(.15,.25,.18,"Architecture","Pale stone arches and ledges rise behind him, an ordered setting that echoes the stiff dignity of the pose. A niche and windows can be made out in the gloom.")])

A('Q3947520','en:Saint Louis of Toulouse Crowning his Brother Robert of Anjou',"""A bishop saint sits enthroned on a gold ground and places a crown on the head of a smaller kneeling king, while angels crown the saint himself.
Simone Martini painted this around 1317 in Naples for King Robert of Anjou. Louis had given up his claim to the throne to become a Franciscan friar, and was declared a saint that year. The picture asserts that Robert's disputed rule had his holy brother's blessing. It is in the Capodimonte museum. The rich gold and fleurs de lis proclaim royal status.""",[
sp(.45,.38,.16,"Saint Louis","Frontal and solemn in mitre and rich cope over his friar's habit, he holds his bishop's staff and looks beyond the earthly scene. His gloved hands are adorned with rings."),
sp(.73,.65,.12,"King Robert","Shown in profile on a smaller scale with hands joined, he receives the crown. His features are a true portrait. His red and gold robes are richly worked."),
sp(.5,.13,.18,"Angels","Two angels bring down a second, heavenly crown for the saint, placing his reward above any worldly kingship. Their wings and robes are delicately painted against the gold."),
sp(.5,.93,.25,"Predella","Five small arched scenes along the bottom tell episodes from the saint's life and miracles. Each is framed by a small round headed arch.")])

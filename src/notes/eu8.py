N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
P=["Wikipedia: Clara Peeters","https://en.wikipedia.org/wiki/Clara_Peeters"]
B=["Wikipedia: Marie-Guillemine Benoist","https://en.wikipedia.org/wiki/Marie-Guillemine_Benoist"]
K=["Wikipedia: Angelica Kauffman","https://en.wikipedia.org/wiki/Angelica_Kauffman"]
def W(q,a,lang=None,title=None,page=None):
    s=[["Wikidata: "+q,"https://www.wikidata.org/wiki/"+q],a]
    if lang: s.append(["Wikipedia (%s): %s"%(lang,title),"https://%s.wikipedia.org/wiki/%s"%(lang,page)])
    return s

N['Q19318258']=dict(src=W('Q19318258',P,'fr',"Nature morte aux poissons","Nature_morte_aux_poissons_(Clara_Peeters)"),about="""A carp and a pike fill an earthenware strainer, with crayfish, shrimps, oysters and small fish laid out around it on a stone ledge. Against the plain brown ground every scale and shell stands out.
Still life grew into a subject of its own around 1600, out of the market scenes popular in the Netherlands, and Clara Peeters of Antwerp was one of its pioneers. Fish pictures like this show local plenty and a painter's skill with wet, shining surfaces. The Antwerp museum acquired the panel in 1905.""",spots=[
sp(.45,.3,.2,"Carp and pike","Both are freshwater fish that were common at table. Their silvery and golden scales give the artist a chance to vary reflections across a single large form."),
sp(.15,.76,.13,"Crayfish","The cooked red shells are the strongest colour in the picture. Placed on a pewter plate, they balance the pale fish on the other side."),
sp(.62,.83,.11,"Oysters","The open shell shows soft flesh and pearly lining. Oysters were a delicacy, and painters prized them as a test of skill with moisture and light."),
sp(.45,.57,.14,"Strainer","The glazed earthenware colander drains the catch and holds the composition together. Such kitchen vessels place the scene between market and meal. Its warm tone contrasts with the cool scales.")])

N['Q19318245']=dict(src=W('Q19318245',P,'es',"Bodegón con pescado, vela, alcachofas, cangrejos y gambas","Bodeg%C3%B3n_con_pescado,_vela,_alcachofas,_cangrejos_y_gambas"),about="""Freshwater fish, crabs and shrimps are heaped on a table with two artichokes, a copper strainer, a brass candlestick with a half-burnt candle, a dark glass and a stoneware jug from the Rhineland.
Painted in 1611, this is one of four still lifes by Peeters in the Prado. She hid a reflection of herself in the jug, an unusual signature for the time, when women were largely shut out of artists' training and guilds. Her careful contrasts of metal, clay, glass and fish scales show a mature skill.""",spots=[
sp(.86,.3,.1,"Hidden self-portrait","The polished surface of the jug carries a tiny image of the painter at work. Peeters repeated this device in several pictures, asserting her presence."),
sp(.24,.17,.09,"Candle","The partly consumed candle suggests time passing. It also supplies a reason for the soft gleams on the metal around it. Its smoke has long gone and the wax has run."),
sp(.58,.19,.13,"Artichokes","Artichokes were a prized vegetable. Their layered leaves offer a rough, matt texture in contrast with slippery fish and shining copper. Peeters returned to them in other still lifes."),
sp(.62,.82,.17,"Pike","The long predator lies across the front with its jaws towards the viewer, a diagonal that leads the eye into the piled catch. Its open mouth and teeth are sharply observed.")])

N['Q19318473']=dict(src=W('Q19318473',P,'es',"Bodegón con gavilán, aves, porcelana y conchas","Bodeg%C3%B3n_con_gavil%C3%A1n,_aves,_porcelana_y_conchas"),about="""Dead game birds are piled on a basket and a ledge, with a live sparrowhawk perched above them, stacked porcelain bowls to one side and seashells near the front. A cockerel hangs down at the left.
Painted in 1611, it is one of the earliest still lifes devoted to game and is counted among Peeters's best works. Hunting was a privilege of the wealthy, and Chinese porcelain and exotic shells were collectors' rarities, so the picture was probably aimed at an elite buyer. It hangs in the Prado.""",spots=[
sp(.64,.13,.11,"Sparrowhawk","The only living creature looks down on the catch. Hawks were used in falconry, an aristocratic sport that the whole display evokes. Its upright pose contrasts with the limp bodies below."),
sp(.84,.35,.11,"Porcelain","Blue and white porcelain reached Europe by sea from China and was still a luxury. The stacked bowls show Antwerp's taste for imported goods. Their thin walls catch the light beautifully."),
sp(.86,.69,.09,"Shells","Exotic shells were gathered into cabinets of curiosities. Infrared study has revealed underdrawing around them and in other details of the panel. Peeters evidently planned these shapes with care."),
sp(.42,.3,.17,"Mallard","The duck's soft plumage is built with very fine strokes. Its large body forms the crown of a carefully balanced pyramid of birds. It anchors the whole display.")])

N['Q19318502']=dict(src=W('Q19318502',P,'es',"Bodegón con flores, copa de plata dorada, almendras, frutos secos, dulces, panecillos, vino y jarra de peltre","Bodeg%C3%B3n_con_flores,_copa_de_plata_dorada,_almendras,_frutos_secos,_dulces,_panecillos,_vino_y_jarra_de_peltre"),about="""A vase of spring flowers, a tall gilt cup, a glass of red wine, a pewter flagon and dishes of almonds, dried fruit and sweets are spread along a ledge against a dark wall.
This banquet piece of 1611 belonged to the Spanish royal collection, where it is recorded in an inventory of 1746, and is now in the Prado. Look closely and the painter herself appears again and again, mirrored in the bulges of the gilt cup and on the flagon, a playful claim to authorship.""",spots=[
sp(.55,.55,.11,"Reflections in the cup","The curved bosses of the gilded goblet hold tiny self-portraits of Peeters. They reward close looking and record a woman painter at her easel."),
sp(.19,.3,.19,"Bouquet","Tulips, roses, daffodils and irises bloom at different seasons in gardens, so such a bunch was composed from studies rather than cut all at once."),
sp(.66,.2,.11,"Wine glass","The slender Venetian-style glass filled with red wine was a showpiece for painting transparency and was itself a mark of refinement. It catches the light sharply against the shadow."),
sp(.83,.78,.12,"Sweet pastries","The looped biscuits and sugared treats were expensive, since sugar was still a luxury. They suit the courtly owner the picture later found. Their twisting shapes break up the straight line of the ledge.")])

N['Q19318833']=dict(src=W('Q19318833',P,'es',"Mesa con mantel, salero, taza dorada, pastel, jarra, plato de porcelana con aceitunas y aves asadas","Mesa_con_mantel,_salero,_taza_dorada,_pastel,_jarra,_plato_de_porcelana_con_aceitunas_y_aves_asadas"),about="""A linen cloth carries a latticed pie, roast birds, bread, oranges and a porcelain dish of olives, with a gilt stand, a glass, a silver salt cellar heaped with salt and a tall stoneware jug.
Peeters helped to shape the Netherlandish banquet piece, which gathers costly vessels and fine food into an orderly display. Such tables flattered the taste of prosperous buyers while showing off the painter's command of every texture. Painted around 1611, the panel is one of the group of her works in the Prado.""",spots=[
sp(.2,.34,.11,"Salt cellar","Salt was served in precious containers placed near important diners. This one appears in other paintings by Peeters, evidently a favoured studio prop. The white mound of salt catches the eye at once."),
sp(.47,.65,.17,"Latticed pie","The patterned pastry crust is a display of the cook's art, matched by the painter's. It forms the broad centre of the whole arrangement."),
sp(.62,.25,.13,"Stoneware jug","German stoneware was prized for its moulded decoration. Its pale body stands out sharply against the dark background. Its tall spout and handle give it an almost architectural presence."),
sp(.28,.91,.09,"Knife","The embossed knife projects towards the viewer. Knives of this type were given at weddings, and Peeters sometimes placed her name on one. It helps to create an illusion of depth.")])

N['Q23039042']=dict(src=W('Q23039042',B,'fr',"Autoportrait copiant le Bélisaire","Autoportrait_copiant_le_B%C3%A9lisaire_et_l%27enfant_%C3%A0_mi-corps_de_David"),about="""The painter sits at her easel in a white tunic in the Greek manner and an ochre drapery, brush in hand, and turns to look out. The canvas beside her shows heads from David's painting of Belisarius.
Marie-Guillemine Benoist, then still Laville-Leroulx, exhibited it in Paris in 1786, the year she entered David's studio after training with Vigée Le Brun. By copying her new master's work she announced her ambition to paint history, the most esteemed kind of art. Karlsruhe's Kunsthalle acquired it in 2020.""",spots=[
sp(.85,.38,.14,"Copy after David","The heads of the blind general Belisarius and a child come from a celebrated work by her teacher. Placing them here claims a place in his school."),
sp(.75,.75,.14,"Palette and brushes","The tools are held firmly and in plain view. At a time when women were limited in art training, they declare a professional identity."),
sp(.3,.4,.13,"Classical dress","The loose white tunic with red ribbon follows the taste for antiquity, and presents the young artist almost as a figure from a history painting."),
sp(.37,.15,.13,"Ribbon in the hair","A white band holds back her long curls. The simple coiffure without powder reflects the newer, natural fashion of the 1780s. It emphasises youth and freshness.")])

N['Q111159651']=dict(src=W('Q111159651',B,'fr',"Portrait d'Élisa Bonaparte","Portrait_d%27%C3%89lisa_Bonaparte"),about="""Elisa Bonaparte sits in state beside a column, in a white court gown, a crown and a long red mantle. Every detail is meant to show rank and legitimate power.
Napoleon's sister ordered the portrait in 1806 to promote her rule in Italy. For many years it was credited to other painters, including Robert Lefèvre, although it carries Benoist's monogram and the date. Benoist had studied with David and became a successful portraitist of the imperial family. The canvas is in the Palazzo Mansi museum in Lucca.""",spots=[
sp(.34,.25,.09,"Crown","The diadem presents Elisa as a sovereign. Napoleon made his sister a ruling princess, and official portraits helped to make that new status appear natural."),
sp(.18,.68,.17,"Red mantle","The heavy embroidered train spills across the floor. Such robes of state copied the ceremonial style of the imperial court in Paris. Its colour dominates the lower half of the picture."),
sp(.5,.6,.12,"White court gown","The high waist and pale silk follow Empire fashion. Benoist's smooth, clear handling reflects her neoclassical training. It also sets the sitter apart from the dark ground."),
sp(.6,.08,.12,"Column and sphere","The massive architecture borrows a long tradition of ruler portraits, where a column stands for firmness and authority. It gives the small woman an air of grandeur.")])

N['Q98608822']=dict(src=W('Q98608822',B),about="""Psyche clings to a woman in a last embrace while others weep, and a crowned man covers his face. Dark rocks and mountains close in behind, the wild place to which she must go.
In the ancient tale an oracle orders Psyche's family to abandon her on a mountain to an unknown husband. Benoist chose it for her first appearance at the Paris Salon in 1791, when few women attempted history painting. The frieze-like grouping and sober gestures show the lessons of David's studio. It is now in San Francisco.""",spots=[
sp(.66,.48,.13,"Farewell embrace","The central emotion is concentrated in two intertwined figures. Psyche's raised hand suggests both a wave of parting and an appeal. Their pale robes catch the strongest light."),
sp(.25,.4,.12,"Grieving king","Her father hides his eyes, a device used since antiquity to express sorrow too deep to be shown on a face. His red mantle makes him stand out."),
sp(.45,.38,.13,"Mourners","The women and child echo the grief in quieter poses. Arranging figures in a shallow band like a relief is typical of neoclassical painting. Each reacts to the loss in a different way."),
sp(.75,.14,.18,"Mountain","The craggy peaks stand for the lonely summit named by the oracle. Their dark mass gives the pale figures greater clarity. The landscape makes her coming solitude plain.")])

N['Q23037308']=dict(src=W('Q23037308',K,'en',"Self-Portrait (Kauffman, 1784)","Self-Portrait_(Kauffman,_1784)"),about="""The painter, wearing a pale turban, looks directly at the viewer, holding a drawing tool and her portfolio. Warm light picks out her face and shoulder against a dim olive ground.
The pose follows a Renaissance tradition of picturing Sibyls, the wise prophetesses of antiquity, as used by Raphael and Domenichino. Kauffman had by then enjoyed great success in London, where she was a founding member of the Royal Academy, and had settled in Italy. King Ludwig I of Bavaria bought the portrait in 1826 and it hangs in Munich.""",spots=[
sp(.5,.14,.17,"Turban","The wrapped headcloth is what evokes a Sibyl. By borrowing it Kauffman links her own art with inspiration and learning. It was a flattering and thoughtful guise."),
sp(.45,.83,.14,"Portfolio and pen","The case of drawings and the slender implement identify her as an artist, and especially as a master of design, the foundation of history painting."),
sp(.45,.36,.15,"Direct gaze","The steady, friendly look shows a woman confident in her reputation. A child prodigy, she had painted self-portraits from an early age. The eyes meet the viewer without hesitation."),
sp(.28,.68,.13,"White blouse","The loose white linen and golden-brown drapery are timeless rather than fashionable, in keeping with the classical taste of the period. It lets the face remain the centre of attention.")])

N['Q21741326']=dict(src=W('Q21741326',K,'en',"Virgil Reading the Aeneid to Augustus and Octavia","Virgil_Reading_the_Aeneid_to_Augustus_and_Octavia"),about="""A woman has fainted while her attendants support her. The poet Virgil stands holding his scroll, and the emperor Augustus starts forward, beneath an arch that opens on Roman buildings.
According to an ancient anecdote, Octavia, the emperor's sister, collapsed when Virgil read the lines of the Aeneid that mourn her dead son Marcellus. Kauffman painted it in 1788 for Stanisław August, king of Poland, who kept it in the Łazienki Palace in Warsaw. The canvas entered the Hermitage in Saint Petersburg in 1902, and a preparatory study is held in the British Royal Collection.""",spots=[
sp(.45,.5,.13,"Fainting Octavia","The limp figure in yellow is the centre of the drama. The power of poetry to move a listener is the real theme of the story."),
sp(.82,.55,.13,"Virgil","The poet breaks off, his scroll still open. Marcellus had been Augustus's intended heir, so the passage touched both family grief and politics. Silence has suddenly fallen on the reading."),
sp(.2,.34,.12,"Augustus","The emperor in red reaches towards his sister with concern, a private moment in the life of a ruler. His movement leads the eye back to her."),
sp(.45,.2,.17,"Roman architecture","The arch and temple front set the scene in antiquity. Such accurate settings reflect the neoclassical interest in Rome, where the painter lived. The view beyond also opens up the crowded foreground.")])

N['Q19912047']=dict(src=W('Q19912047',K,'en',"The Sorrow of Telemachus","The_Sorrow_of_Telemachus"),about="""Telemachus sits with his head in his hand while the nymph Calypso holds up her own to silence her attendants. Their song has praised his lost father and only deepened his grief.
The scene comes from The Adventures of Telemachus, a novel published by Fénelon in 1699 that follows the son of Odysseus. Shipwrecked on Calypso's island, he hears himself consoled by those who do not yet know him well. Kauffman painted it in 1783 for Monsignor Onorato Caetani and later repeated the subject. It is in New York.""",spots=[
sp(.45,.4,.12,"Calypso's gesture","Her outstretched hand stops the music at once. A clear, legible gesture like this was essential to history painting. The other figures turn or pause in response to her."),
sp(.7,.47,.12,"Grieving youth","The bowed head on the hand is a traditional pose of melancholy. Telemachus has been searching for his father without success. His yellow tunic singles him out."),
sp(.12,.33,.13,"Singing nymphs","The group with their instrument pauses in surprise. Soft colours and flowing Greek dress are characteristic of the painter's elegant classicism. Their music has stopped in mid phrase."),
sp(.6,.43,.08,"Old companion","The bearded man beside the youth is his guide Mentor, who in the story is the goddess Minerva in disguise. His presence keeps watch over the young man.")])

N['Q27978148']=dict(src=W('Q27978148',K,'en',"The Parting of Abelard and Heloise","The_Parting_of_Abelard_and_Heloise"),about="""Within a round picture, Heloise weeps as she is drawn away by a woman in a white habit, while Abelard holds back beside her. Heavy stone columns frame the convent doorway.
Peter Abelard, a famous medieval philosopher, and his pupil Heloise became lovers, with disastrous results, and she entered the convent of Argenteuil. Their letters made them heroes of eighteenth-century sentiment. Kauffman signed the picture on a block of stone; it was engraved in 1780 and was already listed in the collection of the Hermitage in Saint Petersburg by 1797.""",spots=[
sp(.48,.35,.11,"Heloise","The hidden face and drooping body express reluctance. The moment of choice was favoured by painters seeking tender rather than violent emotion. She covers her face with her hand."),
sp(.3,.3,.13,"Abelard","The young scholar is shown as a graceful figure in historical costume, an imagined version of the Middle Ages in the taste of the time."),
sp(.7,.35,.13,"The nuns","The white veil and habit of the receiving sister mark the boundary Heloise is about to cross. She later became a renowned abbess. Her new life there would last for decades."),
sp(.5,.9,.13,"Stone steps","Worn steps and the base of a column set the scene at the threshold of the convent. They give the parting a solid stage and lead the eye up to the three figures.")])

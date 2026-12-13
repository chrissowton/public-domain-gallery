import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q23688702','en:In the Arbour',"""A company in eighteenth-century dress takes refreshment in a garden on a summer day, while sunlight filters through a trellis and dapples the table, the gowns and the plants.
Gierymski painted the picture in 1882. The powdered wigs and silk coats belong to an earlier century, but the real subject is light: the painter studied how sun broken by leaves and latticework falls in patches on faces and fabrics. He was among the leading Polish realists, and this patient analysis of outdoor effects brought him close to questions that concerned painters in France at the same time. It is in the National Museum in Warsaw.""",[
sp(.45,.42,.17,"Company at table","Four or more figures lean toward one another in easy talk. Their relaxed poses give the costume piece the feel of an observed gathering rather than a staged history."),
sp(.75,.2,.2,"The trellis","Thin crossed canes let light through in a fine net. The structure screens the company and gives the painter a source for the flickering patches below."),
sp(.3,.55,.13,"Pink gown","The silk catches spots of sun and reflected green. Such passages show how colour changes under broken light, the problem that occupied Gierymski for much of this period."),
sp(.3,.84,.17,"Potted plants","Broad leaves, pots and a small fountain fill the near ground. They are painted with close attention, each surface answering the light in its own way.")])

A('Q9361901','en:Peasant Coffin',"""A peasant couple sit barefoot on the step of a whitewashed cottage, silent and apart in their thoughts. A small blue coffin with a white cross leans against the wall beside them.
Gierymski painted the work in 1895. In 1893 and 1894 he had stayed in Kraków and often visited the painter Włodzimierz Tetmajer in the village of Bronowice Małe, where he began sketching the composition. The bright daylight and clear colours make no concession to sorrow. A death in the family is shown as a plain fact of village life, which makes it all the harder to bear.""",[
sp(.82,.45,.1,"The small coffin","Its size tells the whole story without a word. The vivid blue stands out sharply against the pale wall and draws the eye at once."),
sp(.48,.55,.13,"Mother","Wrapped in a red shawl, she stares ahead with clasped hands. The strong red is the warmest colour in the picture and sets her apart."),
sp(.25,.48,.14,"Father","Holding a pipe to his mouth, he looks away into nothing. The couple do not touch or look at each other, each shut in private grief."),
sp(.62,.83,.11,"Sleeping dog","Curled on the ground, the dog carries on as on any other day. Its indifference underlines the stillness of the two people behind it.")])

A('Q21296990','pl:Piaskarze',"""Men dredge and shovel sand from long boats on the Vistula, throwing it up the high embankment, with masts and a railway bridge beyond.
Gierymski painted the scene in 1887, near the end of his years in Warsaw. The sand diggers worked the river to supply the building of the growing city, and he records their movements with exactness, each at a different stage of the same heavy task. The overcast sky spreads an even light over the water. The picture is a high point of Polish realism and belongs to the National Museum in Warsaw.""",[
sp(.2,.45,.2,"Line of shovels","The workers on the bank pass the sand upward in stages. Their repeated, staggered poses read almost like successive moments of a single movement. It is hard, repetitive work shared by many hands."),
sp(.35,.76,.19,"Laden boats","Flat craft heaped with sand lie along the shore. Their curving hulls and reflections are drawn with the care of someone who studied them on the spot."),
sp(.72,.5,.16,"Railway bridge","The iron lattice across the river is a sign of the modern city. It contrasts with the manual labour going on below. Trains and river boats share the same view."),
sp(.6,.18,.25,"Cloudy sky","Grey and white clouds take up much of the canvas. The soft light avoids dramatic shadow and keeps attention on the work itself. Its pale tones are repeated on the water below.")])

A('Q18433348','pl:Plac Wittelsbachów w Monachium w nocy',"""A Munich square lies under a deep evening sky. The dome and towers of a great church loom over an equestrian statue, while wet pavement catches the glow of lamps.
Gierymski painted this nocturne in 1890. The statue is that of Maximilian I of Bavaria, and the dome belongs to the Theatine Church. Night views of city squares became one of the painter's particular interests after he left Warsaw, an exploration of artificial and fading light that asks the viewer to look slowly. The canvas is in the National Museum in Warsaw.""",[
sp(.53,.24,.18,"Church dome","The dark mass of the Theatine Church rises against the last light of the sky. Its silhouette identifies the place and dominates everything below. The church is one of the landmarks of the old city."),
sp(.5,.56,.13,"Equestrian statue","The mounted elector stands on a tall plinth, barely separable from the dusk. The monument gives the open square its centre. Horse and rider are read mainly as a dark outline."),
sp(.72,.7,.14,"Lamplit windows","Small warm points shine from shopfronts and lamps. They are the only bright notes in a range of deep blues and browns. They give a sense of life continuing as night falls."),
sp(.38,.86,.17,"Wet pavement","Reflections smear across the ground, suggesting recent rain. A few hurrying figures can just be made out in the gloom. The painter lets this gleam carry much of the light in the picture.")])

A('Q1253917','hu:Rőzsehordó nő',"""A young woman in a red headscarf sits exhausted on a bank, a great bundle of brushwood tied to her back and her hands lying idle in her lap.
Munkácsy painted the picture in 1873. Gathering fallen sticks for fuel was work for the poorest, and the painter, who had known hardship as an orphaned child and joiner's apprentice, returned often to such lives. His manner of those years sets a few strong colours against a very dark ground. The work belongs to the Hungarian National Gallery in Budapest, and it is one of the best-known images of his realist period.""",[
sp(.45,.34,.13,"Red scarf","The bright cloth is the strongest colour on the canvas. It frames a lowered face and leads the eye to the figure before anything else. Its warmth contrasts with the cold blue of the skirt."),
sp(.66,.34,.18,"Bundle of sticks","The load rises behind her, its thin branches bristling against the dusk. Even while she rests she has not taken it off. It is a measure of the labour behind each winter fire."),
sp(.45,.51,.1,"Resting hands","Limp and folded loosely, the hands say more about fatigue than any expression could. They have done a full day of gathering. The painter makes her weariness the true subject of the work."),
sp(.45,.78,.22,"Earthen bank","Thick, warm strokes describe the soil and dead leaves. This broad, rich handling was admired in the Paris where the painter had recently settled.")])

A('Q19912770','hu:A zeneszoba',"""In a richly furnished salon, women in pale gowns sit and listen or talk around a piano, among tapestries, plants, pictures and patterned carpets.
Munkácsy married Cécile Papier, the widow of Baron de Marches, in 1874, and this picture of 1878 was painted in their lavishly decorated apartment on the Avenue de Villiers in Paris. Concerts were often held there, sometimes with Franz Liszt playing. Such elegant interiors, very unlike the painter's earlier scenes of poverty, found eager buyers. The canvas now belongs to the Metropolitan Museum of Art in New York.""",[
sp(.3,.72,.14,"Women in pale dresses","Their light gowns gather what brightness the room allows. The painter spreads them as soft accents among deep reds and browns. Their dresses follow the elaborate fashion of the decade."),
sp(.44,.56,.11,"At the piano","The instrument and those around it give the room its purpose. Music-making was central to the social life of this household. The dark wood and rich cloth around it are painted with relish."),
sp(.82,.66,.13,"Seated reader","A woman in pale blue sits a little apart, absorbed. Her quiet pose balances the busier group across the room. She seems to hear the music without needing to watch it."),
sp(.83,.89,.11,"Sleeping dog","Stretched on the carpet, the dog adds to the air of comfort and ease that the whole interior is meant to convey. Munkácsy places it almost at the viewer's feet.")])

A('Q29982589','',"""Christ stands bound in white before the Roman governor, while priests argue and a crowd shouts in a great arched hall.
Munkácsy painted this vast canvas, more than six metres wide, in 1881. It was the first of three large works on the Passion, followed by Golgotha and Ecce Homo. Shown in Europe and America, it drew huge audiences and made the painter internationally famous. He set the biblical trial as a real human confrontation, with individual faces and convincing architecture. The painting is now in the Déri Museum in Debrecen, Hungary, where the three are displayed together.""",[
sp(.38,.68,.11,"Christ","The white robe isolates him amid the colour and movement. He stands upright and silent, the one calm presence in the hall. Light falls more evenly on him than on anyone else."),
sp(.81,.53,.11,"Pilate","Seated on his raised chair in a white toga, the governor hesitates. His brooding stillness shows a man caught between judgement and pressure. The empty space before the throne marks him off from the crowd."),
sp(.66,.49,.12,"Accuser","The standing priest in pale robes points and speaks with force, leading the case. His gesture drives the eye from judge to prisoner. Around him, seated elders listen and react."),
sp(.18,.52,.15,"Shouting crowd","Raised arms and open mouths stir this side of the hall. A guard holds back the press with his staff. The noise of the scene seems to come from here.")])

A('Q51132505','',"""Women and children sit around a long table in a dim room, pulling old linen into threads, while a young man at their side seems to hold them with a tale.
Munkácsy painted Making Lint in 1871. Lint made from unravelled cloth was used to dress wounds, and families prepared it at home for soldiers, so the scene recalls a country affected by war. The painter catches a moment when hands slow and faces turn thoughtful. His deep blacks, with small flashes of white and red, are typical of the style that first made his name.""",[
sp(.17,.55,.13,"The storyteller","A man wrapped in a cloak leans on his stick as he sits with the workers. His bearing suggests someone back from the fighting, with much to tell those at home."),
sp(.61,.82,.11,"Small child","A little one in a red skirt stands apart, turned toward the company. The warm patch of colour lightens the sombre setting. The child is too young for the work going on around."),
sp(.68,.57,.11,"Working hands","A girl in white sleeves pauses over the cloth she is picking apart thread by thread. The monotonous task was one of the few ways those at home could help."),
sp(.78,.62,.15,"Bent women","Older women lean over their work with lowered heads. Their dark clothes merge with the shadows and give the group its weight. Several seem to have paused, lost in thoughts of absent men.")])

A('Q21806470','en:The Balloon (Merse)',"""A striped balloon floats in a broad blue sky flecked with cloud, two tiny figures in its basket, far above a sliver of treetops.
Szinyei Merse painted this small picture in 1878. It was prompted by a balloon flight made by his brother-in-law, who described it after returning from Munich. The artist had been ahead of Hungarian taste in his bold open-air colour, and this daring composition, with almost nothing but sky, shows how freely he could think. It is one of the most loved works in the Hungarian national collections.""",[
sp(.49,.36,.21,"The balloon","Red and white stripes make the round form stand out vividly against blue. Ballooning was then an exciting and risky novelty. It hangs in the sky like a second, striped sun."),
sp(.49,.63,.08,"The basket","The passengers are only dots of paint beneath the great sphere. Their smallness gives a sense of dizzying height. Ropes so fine that they nearly vanish hold it in place."),
sp(.8,.2,.18,"Summer sky","Loose white clouds drift across rich blue. The painter treats the air itself as his main subject, with visible, lively brushwork. The blue deepens and pales in broad, free patches."),
sp(.8,.9,.11,"Treetops","A few trees at the bottom edge are all that remains of the earth, enough to tell the viewer how high the balloon has risen.")])

A('Q28797209','',"""A party picnics on a steep green meadow in spring, the pink and red of skirts and rugs blazing against the grass.
Szinyei Merse painted Picnic in May in 1873 in Munich. It is a landmark of Hungarian painting, admired for its bright colour and convincing daylight, qualities close to what French painters were seeking at the same moment, though he reached them on his own. Critics at first received it coldly, and the painter was deeply discouraged; recognition came more than twenty years later. The canvas is in the Hungarian National Gallery.""",[
sp(.68,.5,.14,"Pink skirt","The spreading silk is one of the boldest colours in the picture. Set against green, it seems to glow with its own light. The wearer sits upright, the brightest accent among the company."),
sp(.3,.74,.13,"Man with the hat","Stretched on the grass, he reaches toward a bottle or basket. His casual pose helps to make the gathering feel unposed. His pale straw hat makes a sharp round note against the grass."),
sp(.52,.46,.16,"Spread cloth","White linen and food lie at the heart of the group. The pale shape ties the reclining figures together. Bottles and dishes are suggested with a few quick touches."),
sp(.5,.18,.25,"Rising meadow","The slope fills the picture almost to the top, leaving little sky. This unusual viewpoint makes the green a field of pure colour. Small figures and shrubs near the crest give a sense of its height.")])

A('Q28798195','',"""A woman in a deep violet gown sits in a sunny meadow with fields and trees behind her, her profile turned toward the distance.
Szinyei Merse painted Lady in Violet in 1874, the year after his Picnic in May, using the same open-air brightness for a single figure. The strong meeting of purple, green and yellow struck contemporaries as daring. The portrait was made in the early years of the artist's marriage and is generally understood to show his wife. It is now one of the most familiar pictures in the Hungarian National Gallery.""",[
sp(.53,.22,.11,"Profile","The calm face is turned aside, outlined against the pale sky. It gives the portrait a reflective, unforced quality. The dark hair is dressed in the fashion of the 1870s."),
sp(.48,.68,.24,"Violet gown","Ruffles and folds of purple silk dominate the canvas. The painter lets sunlight break the colour into many shades. Lace at the neck and cuffs breaks up the great mass of colour."),
sp(.78,.55,.13,"Yellow cloth","A pale yellow wrap or hat beside her answers the violet, the two colours each making the other appear stronger. Such pairings of opposite colours were much studied by painters of the time."),
sp(.82,.32,.13,"Summer fields","The landscape is painted freely, with trees and flowering grass under bright sky, clearly observed out of doors. Farm roofs and distant figures are touched in very lightly.")])

A('Q105373720','hu:Magányos cédrus',"""A single great cedar stands on a height, its bare limbs and dark green boughs stretched against a sky of turquoise, gold and white.
Csontváry painted the tree in 1907, after travels in the eastern Mediterranean that included Lebanon, and showed it in Budapest in 1908 under the title A Cedar Tree from Lebanon. A pharmacist who turned to art in middle age, he worked outside every school and was little understood in his lifetime. The painting is now among the most famous in Hungary, often read as an image of the solitary artist himself.""",[
sp(.63,.45,.13,"Twisted trunk","The pale, sinewy stem rises and divides almost like a human figure lifting its arms. This quality encourages symbolic readings. The bark is painted in warm, glowing tones against the sky."),
sp(.66,.1,.2,"Spreading crown","Flat green masses of needles fan out across the top. Their shape follows the habit of old cedars exposed to wind. No other tree competes with it anywhere in the picture."),
sp(.2,.45,.2,"Trailing branches","Long thin boughs sweep far out to one side. They upset any symmetry and fill the sky with movement. Their thin lines look almost like streaming hair or reaching fingers."),
sp(.75,.76,.17,"Rounded hills","Bare slopes in smooth curves lie far below. Their scale makes the tree seem immense and utterly alone. A sharp blue peak and bands of cloud complete the visionary setting.")])

A('Q110246800','hu:Titokzatos sziget',"""A rocky island rises from a swirling sea, crowned with red arcades, towers and wind-blown trees, while white figures dance and pose along its edge.
Csontváry painted this small, strange canvas around 1903. Its meaning has never been settled, and it is considered one of the most puzzling pictures of his career. The colour and dreamlike invention have been compared with Puvis de Chavannes, Henri Rousseau and Gauguin, though the artist followed no school. It remained in private hands and in December 2021 sold at auction in Budapest for a record sum for the painter.""",[
sp(.48,.42,.14,"Red arcade","The bright building with its row of arches looks like a stage set. Its warm colour is the heart of the composition. Towers and pointed roofs rise behind it, mixing many building styles."),
sp(.58,.5,.12,"White figures","Small pale dancers move across the grass. Their gestures suggest some rite or performance that the painting never explains. Some raise their arms while others seem to walk in procession."),
sp(.2,.72,.2,"Breaking sea","Waves of blue and white curl around the cliffs in rhythmic lines, cutting the island off from the everyday world. The painter handles the water with thick, sweeping strokes."),
sp(.18,.2,.2,"Storm and glow","Dark cloud on one side gives way to warm light on the other, so that the island seems to lie between two kinds of weather.")])

A('Q22977419','en:Willows at Chiajna',"""A round mass of blue-green willows stands by the water under a pale sky, set down in thick, quick strokes.
Luchian painted the picture in 1905 at Chiajna, a village just outside Bucharest, completing it in a single day out in the open. Its strong colour and bold handling show the freshness of his approach to landscape. A central figure in the move toward modern painting in Romania, he went on working through a long and crippling illness. The canvas belongs to the Art Museum of Cluj-Napoca.""",[
sp(.64,.4,.22,"Willow crown","The foliage is built from dabs of turquoise and blue rather than drawn leaf by leaf. It reads as a single trembling mass. The method owes something to the brighter palette of modern French painting."),
sp(.25,.45,.2,"Open flats","Broad pale strokes suggest water and fields reaching to a low horizon. Their calm sets off the dense tree. A thin dark line of distant trees separates land from sky."),
sp(.58,.72,.14,"Dark base","Deep reds and browns among the lower branches anchor the light colours above and give the clump its weight. They are reflected in small touches on the ground and water."),
sp(.3,.86,.18,"Loose brushwork","Paint is applied thickly and left visible, especially in the near ground, recording the speed of work done before the motif. Nothing is smoothed over or finished more than the eye requires.")])

A('Q24174938','en:Happy Brothers',"""Four tipsy young men stagger down a muddy village street arm in arm, to music, while a woman calls after them in disapproval.
Uroš Predić painted the work in 1887. Its full title adds a lament for their poor mother. It is said to have been prompted by a common sight in his home village of Orlovat, where young men came back from the tavern at daybreak. Predić was known for careful academic realism, and he uses it here for gentle satire, recording costume, thatched houses and churned earth with equal attention.""",[
sp(.45,.55,.13,"Linked revellers","The companions hold one another up as they go. Their swaying line is comic, yet each face is studied individually. Their village dress is recorded in careful detail."),
sp(.74,.55,.1,"The musician","Stepping out ahead, this figure carries an instrument and leads the march. The tune keeps the party moving. One companion seems to need more help than the others to stay upright."),
sp(.62,.49,.07,"Distant scolding","A small figure by the houses gestures after them. This detail supplies the second half of the picture's rueful title. The painter keeps the protest small and far off, adding to the comedy."),
sp(.42,.86,.22,"Rutted mud","The torn-up road is painted with patient realism. It makes every unsteady step look more precarious. The dull evening or morning light is equally true to village life.")])

A('Q109791171','pl:Bitwa z pochodniami Włada Palownika',"""Horsemen with blazing torches burst into a camp of pale tents at night, and fire and smoke light up the confusion.
Theodor Aman painted the scene in 1866. It shows the night attack of 1462, when Vlad the Impaler, ruler of Wallachia, struck at the camp of the Ottoman sultan Mehmed II. Aman was a founder of modern Romanian painting and of the first art school in Bucharest, and he often turned to national history. The canvas is kept in the museum in his former house.""",[
sp(.55,.42,.16,"Torchlight","The flames are the only source of light. Their orange glow picks out riders and canvas and leaves everything else in blackness. Smoke rolls upward and reflects the fire back onto the camp."),
sp(.5,.62,.2,"Charging riders","Dark horsemen surge together across the camp. Forms blur into one another, conveying surprise and speed rather than individual combat. Raised arms and rearing shapes suggest the violence without showing it closely."),
sp(.25,.45,.14,"Tents","Pale conical shapes mark the sleeping camp. Their orderly rows are about to be thrown into chaos. Their pale sides catch the glare as the attackers sweep among them."),
sp(.18,.16,.2,"Black sky","Smoke and night press down on the scene. The great dark area makes the burst of fire more violent by contrast. History painters often used such contrasts to stage decisive moments.")])

A('Q109829044','ro:Portretul lui Tudor Vladimirescu (pictură de Theodor Aman)',"""Tudor Vladimirescu stands full length in a tall fur cap and dark coat, gazing gravely aside, with the tents of his camp behind him.
Aman painted the portrait in Bucharest in the mid 1870s. Vladimirescu led the Wallachian rising of 1821 at the head of irregular soldiers known as pandurs and became a hero of the Romanian national movement. He was killed the same year, so the painter had to build a likeness from earlier images and memory. The result presents a leader as the new nation wished to remember him.""",[
sp(.5,.14,.13,"Fur cap","The high cap adds to his stature and belongs to the dress of the time. It frames a stern, moustached face. His steady sidelong look suggests a man weighing his next move."),
sp(.45,.45,.2,"Dark coat","The heavy garment makes a solid, monumental shape. Its sober colour lets the head and the pale sky stand out. The full-length format was traditionally reserved for persons of high standing."),
sp(.68,.65,.12,"Weapon hilt","His arms mark him as a fighting commander. They are shown quietly, worn rather than brandished. The pale light behind him throws the whole silhouette into relief."),
sp(.82,.62,.14,"Camp tents","The tents place him among his men. A few strokes are enough to evoke an army waiting behind its chief. They recall the campaign that brought him briefly to power.")])

A('Q115235131','pl:Planty o świcie',"""Bare pollarded trees line a path through the Planty, the park that rings the old town of Kraków, in the cool blue light of daybreak.
Wyspiański painted the view in 1894, among the last works he made in oil before he turned mainly to pastel, apparently because the paints affected his health. Poet, playwright and designer as well as painter, he was a leading figure of the Young Poland movement. The gnarled outlines have a decorative energy typical of the period. The picture was bought by Dr Julian Nowak and stayed with his heirs.""",[
sp(.08,.55,.16,"Gnarled trunk","The twisted tree close by is drawn with strong, curling lines. This love of living ornament runs through all of the artist's design work. Its knotted crown is the result of years of cutting back."),
sp(.5,.6,.13,"Park path","The pale walk runs straight into the distance, empty at this hour. It leads the eye between the two ranks of trees. The park was laid out where the city walls once stood."),
sp(.55,.45,.13,"Misty buildings","Faint shapes of the old city appear through the branches. Wyspiański was born in Kraków and returned to its views repeatedly. Their soft outlines suggest the mist of early morning."),
sp(.82,.3,.2,"Lace of branches","Leafless limbs spread a dark web over the sky. Seen together they form a pattern as much as a record of winter. The limited colour keeps the whole scene quiet and cold.")])

A('Q5478273','sv:Konvalescenten',"""A tousled child recovering from illness sits wrapped in a sheet in a wicker chair and turns a sprig in a small mug on the table.
Helene Schjerfbeck painted the picture in 1888 in St Ives, Cornwall, where she moved in artists' circles. It was shown that year at the Paris Salon under a title meaning first greenery, and was well received. The budding twig echoes the return of strength to the child, and many have seen in it something of the painter, who had been lame since a childhood fall. It hangs in the Ateneum in Helsinki.""",[
sp(.42,.3,.14,"Flushed face","Bright eyes, red cheeks and untidy hair show a patient on the mend, restless enough to take an interest in things again. The painter catches a fleeting moment of concentration with great tenderness."),
sp(.65,.45,.11,"Budding twig","The fragile green shoot in its mug is the key to the picture's Paris title. New growth stands for recovery. The child's small hands hold it with complete attention."),
sp(.3,.8,.2,"Wicker chair","The woven basketwork is painted with vigorous strokes. Its rounded shape cradles the child like a nest. Its warm straw colour balances the dark table and wall behind."),
sp(.84,.45,.12,"Table things","A bottle, books and cups record days spent indoors. They are touched in loosely, in the manner of open-air painters. They suggest the long hours that an invalid must somehow fill.")])

A('Q18689608','sv:En sårad finsk krigare utsträckt på snön',"""A wounded soldier sits propped against a fallen birch on a snowfield, a bayonet across his lap, while a column of figures moves away in the distance.
Schjerfbeck was only seventeen when she painted the work in 1880. The uniform places it in the war of 1808 and 1809, in which Sweden lost Finland to Russia. It was her first breakthrough, and the Finnish Art Society acquired it, helping her toward study in Paris. Instead of a charge or a victory she shows one man left behind in the cold.""",[
sp(.28,.38,.11,"Pale face","The head rests back with half-closed eyes. The quiet expression conveys exhaustion and pain without any display. The youth of the soldier makes the scene all the more affecting."),
sp(.48,.66,.12,"Bayonet","The weapon lies loose in his hands, no longer of use. Its thin dark line stands out sharply against the snow. His dark blue coat and pale breeches follow the dress of that period."),
sp(.3,.15,.2,"Broken birch","The bent trunk arches over the man and frames him. A damaged tree was a fitting companion for a fallen soldier. Its white bark echoes the snow and the man's pale face."),
sp(.82,.6,.1,"Departing column","Tiny dark shapes far off are presumably his comrades. Their distance makes plain that no help is close at hand. The wide, empty field between them and the soldier is the emotional heart of the work.")])

A('Q21285711','sv:Flicka med blont hår',"""A girl with pale hair bends over a book, her figure reduced to a few soft shapes of cream, grey and ochre against a rose ground.
Schjerfbeck painted this work in 1916. The model was Impi Tamlander, a neighbour's child at Hyvinkää, where the artist lived quietly with her mother for many years. Cut off from the art capitals, she developed one of the most radical styles in Nordic painting, scraping and thinning paint until only essentials remained. The picture stayed in private hands until the Städel Museum in Frankfurt bought it in 2015.""",[
sp(.6,.3,.18,"Bowed head","The hair and face merge in a single luminous form. Absorbed in reading, the girl is shown without detail that might distract. The painter trusts the viewer to complete what is only suggested."),
sp(.62,.42,.07,"Touches of red","A small spot of warm colour marks the lips. In so pale a picture it carries great weight. It is enough to turn an arrangement of shapes into a face."),
sp(.22,.25,.2,"Rose ground","The flat warm background presses forward and shows the texture of the canvas. It holds the figure like a screen. Its colour is reflected faintly in the hair and clothing."),
sp(.45,.75,.24,"Thinned paint","Broad, scraped areas leave the surface matt and uneven. This reworking was a method the painter made her own. The rough edge of the paint layer is left openly visible.")])

A('Q141288718','sv:Båten i näckrosdammen',"""An empty rowing boat rests on a dark pond among water lily leaves, under overhanging foliage.
Schjerfbeck painted the scene in 1883. It shows the pond in the grounds of Sjundby castle in Siuntio, Finland, a place that mattered much to her, since relatives of hers owned it. The calm water and close viewpoint make a quiet study of reflections. Made while she was still in her early twenties and had already studied in Paris, it shows the assured naturalism from which her later, pared-down style would grow.""",[
sp(.63,.45,.22,"Empty boat","The curved wooden hull fills the centre of the view. With no rower aboard, it suggests a pause, or someone just gone ashore. Its warm brown is the richest colour in the whole picture."),
sp(.55,.8,.2,"Lily leaves","Flat round leaves float across the near water and lead the eye into the picture. A few pale blooms show among them. Their flat shapes also show how still the surface is."),
sp(.18,.47,.09,"White birds","Small bright shapes on the water catch the eye against the dim greens and give a point of life. They are painted with just a few strokes of white."),
sp(.8,.15,.17,"Shaded bank","Dense foliage closes off the sky. Its reflection darkens the pond and concentrates the light on boat and leaves. The enclosed setting gives the scene a hushed and private mood.")])

A('Q11903238','fi:Äitini',"""An elderly woman in black sits in profile in a white chair, hands folded, against a plain wall.
Schjerfbeck painted her mother, Olga, in 1909. The two had moved together to Hyvinkää, and although the mother's domineering manner is stressed in accounts of the daughter's life, these years were artistically among her richest. The flat shapes and strict side view recall Whistler's famous portrait of his own mother. There is respect in the composition, and also a certain distance: the sitter looks straight ahead and gives nothing away.""",[
sp(.4,.17,.11,"Stern profile","White hair and a firm mouth are set against the bare wall. The clean outline describes a person of fixed character. The painter records age without softening or exaggerating it."),
sp(.49,.45,.09,"Folded hands","Pale and composed, the hands rest in the lap. Apart from the face they are the only break in the dark dress. Their stillness adds to the sense of a long, patient sitting."),
sp(.35,.6,.2,"Black dress","The gown forms one large, nearly flat shape. This simplification shows the painter moving toward modern design. Only a small white collar relieves the severity near the face."),
sp(.2,.75,.18,"White chair","The pale chair frames the dark figure with angular planes, making a strong contrast that structures the whole canvas. Plain bands of wall and floor behind are treated just as simply.")])

A('Q18346860','fi:Lukevat tytöt',"""Two young women sit reading, one in a pale gown and one with a white blouse and dark skirt, in a room reduced to a few calm planes.
Schjerfbeck made this work in 1907, using watercolour, gouache and pencil on paper. It belongs to the modern pictures she developed after settling at Hyvinkää in 1902, where she stayed for some fifteen years without travelling. She set out to show only what was essential, and for her that meant the inner life of a person. It is owned by the Ateneum art museum in Helsinki.""",[
sp(.25,.35,.17,"Reader in white","Head bent over the page, she almost dissolves into the light surroundings. A few lines are enough to define face and hands. Her pale dress is built from thin washes that let the paper show."),
sp(.77,.55,.2,"Dark skirt","The deep, simple shape is the heaviest mass in the composition and balances the pale figure opposite. Its edges are clear and firm, unlike the soft passages around it."),
sp(.43,.09,.1,"Framed picture","The small rectangle on the wall is the single strong accent in the background. It fixes the space between the two readers. Its dark colour links it with the skirt and hair."),
sp(.75,.22,.14,"Shared silence","Each is absorbed in her own occupation. The painting is less about the books than about that private concentration. The space between them feels calm rather than cold.")])

A('Q18693452','fi:Emigrantti',"""A thin, fair young woman looks aside with a guarded expression, her pale figure barely separated from the coarse ground of the canvas.
Schjerfbeck painted Emigrant in 1918, a year of civil war in Finland and upheaval in Russia. Research has identified the sitter as a Russian countess, Marina de Heyden, known also as Marina Chichagov. The title speaks of a person uprooted by the times and far from home. The painter's sparing means, with drawn contours, dry paint and touches of red, convey both elegance and uncertainty.""",[
sp(.45,.3,.15,"Averted eyes","The glance slides away from the viewer. It suggests reserve, and perhaps the watchfulness of someone in unfamiliar surroundings. The finely drawn brows and nose give the face a mask-like stillness."),
sp(.42,.43,.06,"Red lips","The small vivid mouth is the sharpest colour in the picture, a sign of poise kept up in hard times. Painted on a narrow face, it draws the eye at once."),
sp(.5,.75,.24,"Pale dress","The body is scarcely modelled. Its soft outline fades into the background, making the figure seem fragile. Only a few lines mark the shoulder and neck."),
sp(.82,.2,.18,"Bare weave","Thin paint lets the texture of the canvas show all over. The rough surface is part of the image, not merely its support. The painter often scraped her surfaces to reach this worn effect.")])

A('Q10669351','sv:Självporträtt (Eugène Jansson)',"""Eugène Jansson stands full length in a white suit and straw hat at an open-air bathing place, with sunbathing men behind him.
The life-size self-portrait dates from 1910. Jansson had made his name with blue night views of Stockholm, then turned to painting athletes and bathers in bright light. Here he presents himself as a dandy, a refined type of manhood that stood apart from conventional roles at a time when homosexuality was illegal in Sweden. The Nationalmuseum received the painting as a gift in 1918, three years after his death.""",[
sp(.5,.45,.2,"White suit","The immaculate jacket and trousers make a strong upright of light. Fully dressed among bathers, the artist sets himself apart. The bright clothing also shows off his skill with white paint."),
sp(.5,.24,.11,"Straw hat","The summer hat shades a direct, serious gaze. He faces the viewer squarely, claiming both the place and his identity. A small dark moustache and tie sharpen the elegant effect."),
sp(.2,.35,.18,"Bathers","Tanned figures stand and sit in the sun behind him. Open-air bathing was linked then with health and vigour. Their relaxed nudity contrasts with the formality of the man in front."),
sp(.5,.85,.17,"Sunlit boards","The wooden deck is painted in broken strokes of blue and ochre, showing how far his colour had brightened since the night scenes. Water and sky beyond complete a scene full of summer light.")])

A('Q18573992','sv:Hornsgatan nattetid',"""A broad Stockholm street curves away through the night, marked by a chain of glowing lamps under a swirling blue sky.
Jansson painted the view in 1902. Born in the city and living on its southern heights, he became known as the blue painter for his dusk and night scenes of Stockholm. The same year he painted a related version of Hornsgatan, now in the Thiel Gallery. Rhythmic strokes make lamplight and darkness seem to move, turning an ordinary thoroughfare into something dreamlike. It has been in the Nationalmuseum since 1915.""",[
sp(.11,.47,.13,"Street lamp","A halo of pale light spreads in rings around the flame. Electric and gas lighting were transforming how cities looked after dark. Each globe is built up from concentric touches of paint."),
sp(.5,.6,.16,"Chain of lights","The lamps shrink as they recede, drawing a shining curve that measures the length of the street. The viewer's eye follows them around the bend into the distance."),
sp(.2,.2,.2,"Tall houses","The building fronts are a dark wall of blue, their windows barely suggested, so that the lights can do the work. The street seems deserted, without a single clear figure."),
sp(.62,.18,.25,"Moving sky","Long parallel strokes swirl overhead. This expressive handling has often been compared with that of Edvard Munch. The whole surface pulses with a restless rhythm, unlike the calm of earlier night views.")])

A('Q18574384','',"""The waters of Riddarfjärden lie deep blue under a night sky, with the lights of the far shore strung along the horizon and pools of lamplight close below.
Jansson painted this view of Stockholm in 1898. He lived high on Södermalm, the city's southern island, from which he looked across the bay toward the old town and beyond, and he painted the prospect repeatedly at dusk and by night. The nearly single colour and flowing brushwork reduce the city to atmosphere. The canvas belongs to the Nationalmuseum in Stockholm.""",[
sp(.5,.31,.25,"Far shore","A thin line of tiny lights divides water from sky. Spires and roofs are only hinted at in the dusk. The city is felt as a presence rather than described building by building."),
sp(.5,.48,.2,"Still bay","Long reflections drop from the distant lamps into the water. Their vertical flicker is the chief movement in a calm expanse. The broad dark water gives the picture its sense of silence."),
sp(.32,.76,.22,"Swirls of light","The lamps below spread into curling pale shapes. They turn the near shore into pure rhythm of paint. They are the nearest and brightest things in the view."),
sp(.45,.1,.2,"Night clouds","Short strokes build a restless sky in shades of blue. Painting the whole in one hue was the mark of his best-known period. A paler band along the horizon keeps the last of the daylight.")])

A('Q2831725','en:Albertine in the Police Doctor\'s Waiting-Room',"""Women in showy and sombre dress wait in a green room outside a door marked for the police doctor, watched by a constable.
Christian Krohg completed this large canvas in 1887, after publishing a novel about the same heroine, a poor seamstress drawn into prostitution. The book was seized by the police. In Norway, women registered as prostitutes then had to submit to compulsory medical inspection, and Krohg used naturalism to attack the system. The painting caused heated debate and is considered his chief work as a social painter. Public regulation was abolished soon afterwards.""",[
sp(.25,.46,.08,"Albertine","The plain young woman in a headscarf near the door is the newcomer. Her modest dress contrasts with the finery of those around her."),
sp(.52,.6,.15,"Woman in black","The imposing figure turns a hard, direct look outward, as if the viewer had intruded. She confronts rather than asks for pity. Her rich dress and feathered hat mark a long experience of this room."),
sp(.2,.37,.09,"The doctor's door","The sign on the door names the official examiner. The narrow entrance is what every woman in the room is waiting for. The viewer knows what the newcomer must soon face behind it."),
sp(.29,.4,.07,"Constable","The uniformed officer keeps order and stands for the authority that compels these visits. His presence removes any sense of choice. He watches from among the women, an ordinary part of the routine.")])

A('Q19398982','no:Kampen for tilværelsen',"""A crowd of ragged children and women presses toward a hand giving out bread on a freezing city street, their pails and baskets held close.
Krohg worked on this monumental version from 1888 and finished it in 1889, when the National Gallery in Oslo bought it. It shows a scene on Karl Johan, the main street of the capital, where bread left over from the day before was handed to the poor. It is one of the few of his social pictures to start from a specific, observed situation, and the empty street behind makes the huddle look more desperate.""",[
sp(.3,.67,.22,"The crush","Small bodies bunch and stretch toward the doorway. Seen from behind, most are anonymous, which makes them stand for many. Shawls, caps and thin coats offer little defence against the cold."),
sp(.08,.5,.09,"Outstretched arms","Hands reach up over the heads of others. The gesture sums up the competition that the title names. The small hand holding the bread is almost hidden at the edge."),
sp(.74,.58,.08,"Lone passer-by","A single figure walks far off, apparently unconcerned. The wide gap between him and the crowd is pointed. Comfortable city life goes on only a few steps from the hungry."),
sp(.53,.38,.11,"Street lamp","The tall lamp and pale winter facades give an exact urban setting, cold in colour, with snow underfoot. The pale light and muted colours add to the sense of a bitter winter morning.")])

A('Q55422772','sv:Håret flätas',"""Seen from behind, a woman in blue braids the long fair hair of a girl seated before her, against a rose-coloured wall.
Krohg painted the motif in two versions, probably in 1888. The sitters were Tine Gaihede, a fisherman's wife, and her eldest daughter Maren. Krohg knew the family from Skagen, the Danish fishing village where painters gathered each summer, and used them as models several times. The close, cropped viewpoint brings the viewer into the room. This larger version is in the Norwegian National Museum, the smaller one in Skagens Museum.""",[
sp(.3,.3,.14,"Mother","Her dark, neatly bound head bends to the task. By turning her away, the painter keeps all attention on the act itself. Her blue clothing links her closely with the chair and the foreground."),
sp(.67,.45,.15,"Fair hair","The loosened strands catch the light in warm, flickering strokes. They are the focus of the composition. The child sits patiently, her face partly hidden as the plait takes shape."),
sp(.3,.7,.22,"Blue blouse","Broad, vigorous brushwork builds the back into a solid form that fills much of the canvas. Folds and highlights are laid on with loose, confident touches that remain visible."),
sp(.75,.15,.2,"Rose wall","The plain warm ground sets off blue and gold. It keeps the space shallow and intimate. Its worn, uneven tone is painted with as much care as the figures.")])

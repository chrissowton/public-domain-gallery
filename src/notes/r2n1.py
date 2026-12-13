import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q6644913','en:A Nude Woman Doing her Hair before a Mirror',"""Seen from behind, a woman gathers up her hair before an oval mirror, a white cloth wrapped around her hips. The mirror returns part of her face, turned down and absorbed in the task.
The small canvas of 1841 is counted among the masterpieces of the Danish Golden Age. Eckersberg, a professor in Copenhagen, had begun to let his students work from female models, and several of them painted the same pose during the same sitting. The model's name was Florentine. The cool light and exact drawing turn an everyday gesture into a study of balanced form.""",[
sp(.72,.3,.16,"The oval mirror","The warm red frame is the strongest shape against the green wall. Its reflection supplies the face the pose hides, a device painters had long used to show two views at once."),
sp(.36,.27,.12,"Gathered hair","Both hands are busy pinning the dark knot. The raised arm sets the muscles of the back in play, giving a painter of the classical school a subtle anatomy to describe."),
sp(.3,.86,.17,"White drapery","The cloth recalls the drapery of ancient statues. Its crisp folds contrast with the smooth skin and give the composition a firm, pale base that steadies the whole figure."),
sp(.38,.48,.17,"The turned back","A back view avoids any direct exchange with the viewer. Eckersberg models it with gentle gradations of light, the product of close observation rather than idealised formulas.")])

A('Q3079004','en:A View through Three of the North-Western Arches of the Third Storey of the Coliseum',"""Three arches of the Colosseum frame a bright view over the roofs, towers and gardens of Rome. Grass and small plants have taken hold on the broken masonry in the shade below.
Eckersberg painted the picture in 1815 or 1816, during his years in Rome, as part of a series on the ancient ruins. The stonework is observed with great precision, but the city beyond is a construction: the artist joined three separate views into one harmonious panorama. The work later earned a place in the official Danish canon of art, and it shows the clear, sober way of looking that he passed on to his pupils.""",[
sp(.18,.45,.16,"A composed view","What appears to be one glance through one opening was assembled from different outlooks. The painter rearranged the city so that each arch would hold a satisfying picture of its own."),
sp(.5,.22,.15,"Ancient masonry","Brick and travertine are recorded block by block, with their cracks and repairs. Before modern clearing and restoration, the ruin was a favourite open-air studio for visiting northern artists."),
sp(.5,.82,.2,"Wild growth","Plants sprouting from the old building were a familiar part of the Colosseum then, so abundant that botanists published studies of its flora. Most of them were later removed."),
sp(.82,.6,.13,"Roman roofs","Small, clear shapes of houses and towers stay sharp far into the distance. This even focus reflects the artist's interest in perspective, a subject he went on to teach and write about.")])

A('Q4883392','en:Bella and Hanna. The Eldest Daughters of M. L. Nathanson',"""Two sisters pose in an elegant room with a parrot in a tall gilded cage. One stands and turns to the viewer while the other sits in profile, reaching toward the bird.
The merchant Mendel Levin Nathanson, an early supporter of Eckersberg, commissioned two large family portraits from him. This one was painted in 1820. The painter placed his sitters in two quite different poses yet made them look strikingly alike, as if they were two variations on a theme. The clear outlines, polished surfaces and careful spacing show the lessons he had learned in Paris from Jacques-Louis David.""",[
sp(.18,.2,.16,"The parrot's cage","The caged bird may stand for the daughters' longing to leave a sheltered home for a life of their own. Its gilded bars echo the refinement of the room around them."),
sp(.48,.22,.12,"Standing sister","Facing outward, she is the point of contact with the viewer. Her high-waisted pale dress follows the fashion of the early century, inspired by ancient Greek costume."),
sp(.66,.55,.22,"Green gown","The deep green silk is the largest block of colour in the picture. Its sharp folds and soft sheen give Eckersberg an occasion to display exact, patient handling of materials."),
sp(.3,.9,.15,"Patterned carpet","The geometric floor is drawn in strict perspective. It measures out the shallow space and adds a lively note to an otherwise calm and carefully ordered interior.")])

A('Q7761901','en:The Russian Ship of the Line "Asow" and a Frigate at Anchor in the Roads of Elsinore',"""A great Russian warship and a frigate lie at anchor off Elsinore under a high, clouded sky, while a small sailing boat heels across the choppy water.
Painted in 1828, the scene looks like a faithful record but is a careful construction. Eckersberg had inspected such ships at Copenhagen and then moved them to Elsinore, where the castle of Kronborg appears in the distance. He studied the vessels in advance and borrowed technical drawings from the naval dockyard, and his diary documents the preparations. Marine painting was one of his lasting passions, pursued with the same exactness as his portraits and views.""",[
sp(.34,.6,.22,"Ship of the line","The towering hull and web of rigging were drawn with help from dockyard plans. Ships of the line were the largest warships of their age, built to fight in formation."),
sp(.72,.75,.12,"Small sailing boat","The nimble craft supplies scale and movement. Its slanting sail shows the direction and strength of the wind, a detail a careful student of weather and sea would not neglect."),
sp(.62,.3,.22,"Clouded sky","More than half the canvas is given to moving cloud. Eckersberg noted the weather daily in his diary and made many studies of skies to get such formations right."),
sp(.07,.8,.1,"Elsinore shore","The distant coast and Kronborg castle fix the location at the narrow entrance to the Baltic, where passing ships had long paid a toll to the Danish crown.")])

A('Q7750274','sv:Marmortrappan som leder till Santa Maria in Aracoeli i Rom',"""A long flight of marble steps climbs to the plain brick front of Santa Maria in Aracoeli on the Capitoline Hill. Small figures sit, stroll and climb in clear southern light.
Eckersberg painted the view between 1814 and 1816, during a three-year stay in Rome. He chose a low standpoint that gives him strong diagonals and verticals, and shows the morning hour, when the unfinished church front still lies in shadow. Rather than the famous monuments, he dwells on the anonymous medieval buildings along the slope, painted with a freshness that made his Roman views a turning point for Danish landscape painting.""",[
sp(.68,.22,.17,"Bare church front","The brick facade never received a marble covering. The church has stood here since the early Middle Ages, on a hill that was once the religious centre of ancient Rome."),
sp(.35,.62,.18,"The great stair","The steps were completed in the fourteenth century, traditionally as a thank offering connected with the plague. Their steep rise gives the composition its main diagonal."),
sp(.45,.72,.09,"Stone lions","The dark beasts at the foot of the neighbouring ramp are ancient sculptures turned into fountains. They add a note of antiquity to an otherwise everyday street scene."),
sp(.65,.82,.13,"Passers-by","A few figures in bright clothes give scale to the masonry and suggest an ordinary morning. Such unforced incidents set the picture apart from grander, more theatrical views of Rome.")])

A('Q21980572','en:Winter at the Sognefjord',"""A tall standing stone rises from a snowy shore beside the Sognefjord, with dark cliffs and white peaks beyond under a pale evening sky.
Dahl painted the picture in 1827 in Dresden, where he had settled after travels in Italy. From 1826 he took a new, more truthful approach to Norwegian scenery, fed by journeys through his homeland, including the western fjords. Though Norwegian by birth, he spent most of his working life in Germany, close to Caspar David Friedrich, and the solitary stone in a wintry waste shares something of his friend's solemn, reflective mood.""",[
sp(.69,.55,.14,"The standing stone","Memorial stones raised in the Viking age and earlier still stand in western Norway. Here one becomes a sign of the nation's distant past, outlasting every season."),
sp(.3,.27,.16,"Snowy peak","The high summit catches the last warm light. Dahl's travels gave him direct knowledge of the mountains, which he used to replace invented scenery with recognisable Norwegian forms."),
sp(.3,.65,.16,"Cold fjord","The dark, still water deepens the sense of silence. The Sognefjord is the longest and deepest fjord in Norway, reaching far inland between steep walls of rock."),
sp(.43,.73,.08,"Bare shrub","The wiry little plant is the only trace of growth in the frozen ground. Such closely observed details come from the artist's habit of sketching outdoors.")])

A('Q6856683','en:Shipwreck on the Coast of Norway',"""A wrecked ship is flung against the rocks of a wild coast. Heavy surf breaks over it, and survivors gather what they can on the shore beneath a darkening sky.
Dahl painted this canvas in 1832, returning to a subject he had first treated in 1819 and would repeat several times. His voyages along the Norwegian coast had given him first-hand knowledge of such waters. Shipwrecks were a favourite theme of Romantic painters: besides the drama, they could stand for human frailty before the power of nature. The work came to the National Gallery in Oslo as a bequest in 1931.""",[
sp(.64,.64,.11,"The broken ship","The hull lies heeled over with its mast gone. Its small size against cliffs and sea drives home how little human craft can do once the weather turns."),
sp(.3,.74,.11,"Survivors","Tiny figures busy themselves on the rocks. They shift the story from destruction to endurance, a reminder that life on this coast depended on the sea despite its dangers."),
sp(.5,.22,.22,"Storm sky","Banks of heavy cloud press down on the scene, with light breaking through only in places. Dahl was a tireless sketcher of clouds, often working in quick oils outdoors."),
sp(.8,.83,.15,"Breaking surf","Green water and white foam are handled with loose, energetic strokes, unlike the firmer painting of the rocks, so that the sea seems to remain in motion.")])

A('Q10430515','no:Birk i storm',"""A single birch clings to a rocky slope and bends before the gale, its foliage streaming under a troubled sky. The white trunk gleams against the darkness.
Dahl painted the picture in 1849, probably working from a much older sketch. It has become one of his best-loved works. Around the time Norway left its union with Sweden, many began to read the tree as a symbol of the nation, holding firm through shifting political weather. The canvas once belonged to Christian Michelsen, who led the government during that break, and it now hangs in the art museums of Bergen.""",[
sp(.45,.68,.14,"White trunk","The pale bark catches what light remains and draws the eye at once. Slender yet rooted among stones, the trunk carries the whole idea of resistance."),
sp(.55,.28,.25,"Streaming crown","Leaves and thin branches are swept in one direction, making the invisible wind visible. The dense, varied touch shows how closely the artist had studied the habits of trees."),
sp(.5,.86,.17,"Rocky foothold","The birch grows where there seems to be hardly any soil. This hardiness is typical of the tree in the Norwegian mountains and helped make it a patriotic emblem."),
sp(.12,.28,.13,"Glow in the sky","A band of warm light opens beside the dark cloud. It softens the drama and suggests that the storm will pass, leaving the tree standing.")])

A('Q6854974','en:Frogner Manor',"""The white buildings of Frogner Manor sit among lawns and trees beside quiet water, under a large sky of piled clouds.
Dahl painted the view in 1842 for Benjamin Wegner, the owner of the estate, during one of his rare visits to Norway. By then he was internationally famous and was received almost as if on a state visit; while staying as a guest at Frogner he was asked to record the place. The picture was shown by the Art Association of Christiania in 1852. It combines the portrait of a particular property with the airy breadth of his landscape studies.""",[
sp(.24,.5,.1,"The manor house","The pale house with its little tower is kept small within the park. The estate lay just outside Christiania and is today part of Oslo, famous for its sculpture park."),
sp(.13,.3,.18,"Dark spruces","The tall conifers act as a curtain that pushes the sunlit grounds into depth. Framing a view with a dark tree was a long-established device of landscape composition."),
sp(.55,.2,.22,"Open sky","Luminous cloud takes up much of the canvas. Weather was a constant interest of the artist, who treated the sky as a living part of any view rather than a backdrop."),
sp(.42,.82,.13,"Still water","The pond mirrors the trees and light, and waterfowl ruffle it here and there. It brings calm to a picture made to celebrate a well-kept country home.")])

A('Q18686613','en:View of Dresden by Moonlight',"""Dresden rises in silhouette beside the Elbe under a full moon. The domes and spires are dark against the clouded sky, and the river carries a broad path of light.
Dahl made Dresden his home and, with Caspar David Friedrich, became one of the city's best known painters of Romantic landscape. This canvas of 1839 returns to a subject he had treated in 1823. Night scenes let him explore subtle tones and reflections while still setting down the landmarks clearly, among them the Church of Our Lady, the cathedral and the Augustus Bridge. It now belongs to the Dresden state collections.""",[
sp(.47,.5,.09,"Church of Our Lady","The great bell-shaped dome was the emblem of the city. Destroyed in 1945, the church was rebuilt and reconsecrated in 2005, so the old silhouette can be seen again."),
sp(.65,.36,.11,"The moon","Breaking through thin cloud, the moon is the single strong light. Romantic painters favoured it as a source of quiet feeling, inviting long and contemplative looking."),
sp(.65,.82,.14,"Light on the Elbe","The reflection is laid on in short bright touches that shimmer against the dark water. It carries the eye from the near bank across to the town."),
sp(.45,.83,.1,"Riverside figures","A rider and waiting people can just be made out. Their small dark shapes give the nocturne a human scale and suggest the river's daily traffic has not quite ended.")])

A('Q19399016','en:The Stugunøset in the Filefjell',"""A broad rocky mountain rises under a sweeping sky, its slopes patched with moss, scree and sunlight. Reindeer move across the high ground.
Dahl painted the view in 1851, when he was 62, working from a sketch made on his last trip to the Valdres district the year before. The summit, about 1433 metres high, is seen across country north of Lake Otrøvatnet. The painting brings together the accuracy of an outdoor study and the grandeur he wished to claim for Norway's mountains, which he did much to establish as a subject for art. It is in the National Gallery in Oslo.""",[
sp(.65,.35,.16,"The summit","Sunlight picks out the rounded crown of the mountain against blue-grey cloud. Its shape is that of a real and identifiable peak, not an ideal alpine invention."),
sp(.5,.82,.1,"Wild reindeer","Small herds appear both near and on the heights. The animals belong to the high plateaus of southern Norway, among the last refuges of wild reindeer in Europe."),
sp(.2,.78,.17,"Lichen and boulders","The broken stones and low plants are painted with patient variety of colour. They record the thin vegetation that survives above the tree line."),
sp(.25,.22,.22,"Moving weather","Clouds trail across the ridge and hide part of the distance. Their movement gives the solid landscape a sense of changing time, typical of days in the mountains.")])

A('Q4276901','en:Autumn Morning on Lake Sortedam',"""A man walks alone along a path beside Lake Sortedam. A bare tree and a clump of willows stand against a soft, pale sky, and the water lies flat and still.
Købke painted the picture in 1838. For some ten years he lived with his parents close to the lake, then on the rural edge of Copenhagen, and found many of his subjects within a short walk of home. The thin light and nearly leafless branches convey a November morning with remarkable restraint. The work hangs in the Ny Carlsberg Glyptotek and is included in the Danish Culture Canon of 2006.""",[
sp(.82,.75,.08,"Solitary walker","The dark figure adds a touch of melancholy to the quiet morning. Heading away along the bank, he gives the viewer a companion and a measure of the distance."),
sp(.32,.35,.25,"Bare branches","The fine tracery of twigs is drawn with great care against the light. Its intricate pattern is the richest thing in an otherwise spare and simple composition."),
sp(.83,.57,.16,"Willows","The dense brush of young shoots, warm in tone, balances the open tree. Pollarded willows were a common sight along Danish banks and field edges."),
sp(.55,.73,.15,"Calm water","The lake returns the colour of the sky in a smooth band. The sun itself is veiled, so light seems to spread evenly from the whole horizon.")])

A('Q19630834','sv:Utsikt från Dosseringen vid Sortedamssøen mot Nørrebro',"""Two women stand on a little wooden jetty on a summer evening and watch a boat on Lake Sortedam. A flagpole with the Danish flag rises beside them into a wide, warm sky.
Købke painted this view in 1838, a few years after moving with his parents to Østerbro, then countryside just outside Copenhagen. It is ranked among the chief works of the Danish Golden Age and was acquired for the royal collection, now Statens Museum for Kunst, the year after it was made. Ordinary scenery from the painter's own neighbourhood is given a calm, almost monumental order by the strong upright of the pole.""",[
sp(.46,.3,.16,"The Danish flag","The red flag with its white cross hangs slack in the still air. Its tall pole splits the sky and gives a modest scene a firm, ceremonial axis."),
sp(.48,.66,.1,"Watching women","Turned away from the viewer, the pair invite us to share their view across the water. Their quiet poses set the tempo of the whole picture."),
sp(.15,.79,.1,"Rowing boat","The boat drawing away, or coming in, is the only movement on the lake. It gives the women a reason to linger and hints at a small story."),
sp(.77,.55,.16,"Leafy bank","The full foliage is painted leaf by leaf and marks the season. Such patient observation was a hallmark of the pupils of Eckersberg, Købke's teacher.")])

A('Q27576682','fr:Portrait d\'Adolphine Købke, sœur de l\'artiste',"""A young girl looks straight out from a dark background, in a red and green checked dress with a broad white collar. Her expression is serious, even a little sulky.
Købke painted his younger sister Adolphine in 1832, when she was about eleven, and signed and dated the canvas along its edge. It was shown at the Royal Danish Academy of Fine Arts in 1833 and stayed in the family for many years before eventually entering the Louvre. The artist often painted relatives and friends, and his portraits of them are admired for their directness and lack of flattery.""",[
sp(.48,.33,.17,"Steady gaze","The frank, unsmiling look avoids the sweetness common in pictures of children. It suggests a sitter who is patient but not entirely pleased to keep still."),
sp(.48,.62,.24,"Ruffled collar","The wide white collar lights the face from below and is painted with soft, broad touches. It forms the brightest shape in the composition."),
sp(.3,.82,.18,"Checked dress","Red and green, opposite colours, make the fabric glow against the dark ground. The pattern bends with the body and helps to give it volume."),
sp(.5,.18,.16,"Parted hair","The smooth, centrally parted hair frames the face with a simple symmetry, in keeping with the calm and ordered manner of Danish Golden Age portraiture.")])

A('Q20268761','da:Parti af Østerbro i morgenbelysning',"""Morning light falls along a country road lined with handsome houses and tall poplars. Carts, cows and walkers share the way beneath a wide sky.
This large canvas of 1836 shows Østerbrogade when it still ran through open country outside Copenhagen, past the properties called Rosendal and Petersborg. Fishwives from Skovshoved rest on their way into town to sell their catch, farmers in Sunday clothes drive toward the city, cows head for the common and townspeople stroll in the shade. Købke, who lived nearby, turned the everyday traffic of his own district into a picture of unusual size and dignity.""",[
sp(.38,.83,.13,"Resting fishwives","The women had walked from a fishing village along the coast. Pausing before the last stretch into town, they give the painting a glimpse of working life."),
sp(.66,.86,.09,"Cows on the road","The animals are being taken to the common grazing. Their presence shows how rural the district still was, long before it was built over as part of the city."),
sp(.77,.47,.17,"Tall poplars","The dark upright trees break the long horizontal line of the road and houses. Planted along avenues, poplars were a fashionable feature of country properties."),
sp(.3,.3,.24,"Morning sky","Warm-edged clouds spread the early light over the scene. The broad sky gives air and calm to a picture crowded with small, carefully drawn incidents.")])

A('Q20537703','en:In the garden door. The artist\'s wife',"""Sigrid Ring stands in a white dress at an open door, one hand resting on her body, and looks out toward a garden in spring blossom.
L. A. Ring painted this life-size portrait in 1897, the year after he married Sigrid Kähler, who was then expecting a child. The door marks a threshold between the sheltered house and the burgeoning world outside. The twisted, almost stunted stems and branches have been read as a reminder of the fragility that goes with new life. The meeting of warm and cool colours gives depth to the space. It belongs to the National Gallery of Denmark.""",[
sp(.31,.42,.14,"Expectant pose","The profile stance and resting hand quietly announce the coming child. Pregnancy was rarely shown so openly and calmly in a formal portrait of the period."),
sp(.68,.15,.22,"Blossom","The flowering branches link the young woman with the season of growth. Ring, often a painter of hard rural life, here finds a gentler symbolism in an ordinary garden."),
sp(.83,.82,.14,"Potted shrub","The slender, crooked little tree has been seen as an emblem of vulnerability. Set close to the sitter, it tempers the hopeful mood with a thoughtful note."),
sp(.3,.3,.09,"Yellow bodice","The warm band of colour stands out against the white gown and the fresh greens. It gathers the eye on the figure before it wanders into the garden.")])

A('Q4310543','en:Sommerdag ved Roskilde Fjord',"""Low green meadows with shallow pools stretch down to the calm water of Roskilde Fjord, where a few boats lie near a rounded headland under an immense clear sky.
L. A. Ring painted this view of western Zealand in 1900. It is regarded as one of the masterpieces of Danish culture and was included in the Culture Canon of 2006. The wide panorama draws the eye slowly to the horizon, and the even light has been read as suggesting infinity. Ring avoids any anecdote, trusting the proportions of land, water and air to hold attention. The painting hangs in the Randers Museum of Art.""",[
sp(.5,.22,.28,"Vast sky","Most of the canvas is nearly empty, shading from deeper blue to a warm haze. This daring simplicity lets the viewer feel the size and stillness of the day."),
sp(.25,.73,.17,"Winding pools","The patches of water catch the blue of the sky and lead the eye back through the marsh. Tidal meadows like these were used for grazing."),
sp(.05,.56,.08,"Boats at rest","The vessels and their reflections give scale to the fjord. Roskilde Fjord had carried shipping since the Viking age, when the town was a royal centre."),
sp(.2,.5,.13,"Headland","The long ridge is the one strong form on the far side. Its gentle outline is typical of the landscape shaped in Denmark by the ice age.")])

A('Q15392270','da:Ved frokostbordet og morgenaviserne',"""A woman in a flowered gown sits at the breakfast table reading the morning paper, while light pours in from an open door and garden.
Ring painted his wife Sigrid in their home at Karrebæksminde in 1898, two years after their marriage. The newspaper is folded to show its masthead, a discreet sign of the painter's political sympathies, and the pottery on the dresser comes from the Kähler workshop of his wife's family. The canvas has belonged to the Nationalmuseum in Stockholm since 1946 and has been compared with the domestic interiors of Carl Larsson.""",[
sp(.45,.38,.13,"Morning paper","Showing the name of a particular newspaper let Ring state his allegiance without a word. He was closely concerned with social questions and the lives of the rural poor."),
sp(.35,.17,.17,"Kähler pottery","The vases record the craft of the family workshop, known for its glazed ceramics. They tie the quiet scene to a household where art and making were everyday matters."),
sp(.66,.7,.18,"Blue chair","The painted rush-seated chair is a simple country piece. Its strong blue answers the dresser and balances the warm tones of the floor and gown."),
sp(.83,.25,.17,"Open door","Summer light and greenery enter the room together. The device of an interior opened to the garden was one the artist returned to in pictures of his wife.")])

A('Q20355494','da:I høst',"""A reaper swings his scythe through ripe grain under a pale sky. His whole body leans into the stroke as the cut stalks gather behind the blade.
The man is Ole Peter Andersen, the painter's brother, at work on his farm in southern Zealand. Ring painted the large canvas in 1885 over an abandoned picture of drain-pipe diggers, basing it on studies of his brother's movement, an unusual degree of preparation for him. The model was Jean-François Millet's images of hard and frugal country life. It is regarded as one of Ring's principal works.""",[
sp(.5,.3,.17,"The working body","Ring studied the motion with drawings and painted sketches. The twist of shoulders and arms makes a familiar farm task look both skilled and exhausting."),
sp(.3,.79,.18,"Scythe and cradle","The blade carries a light frame that collects the stalks and lays them in an even row, ready for binding. Such tools were soon displaced by machines."),
sp(.8,.45,.19,"Standing grain","The golden field fills the picture almost to the horizon. Its height suggests both a good year and the amount of labour still ahead."),
sp(.5,.14,.1,"Rust-coloured cap","The small warm accent sets off the weathered face. Ring came from a poor rural family himself and painted such workers without any sentimentality.")])

A('Q21044818','nl:Het meisje in de keuken (Anna Ancher)',"""A young woman stands with her back to the viewer at a kitchen window, busy with her work. Sunlight glows through the thin curtain and spills across the tiled floor.
Anna Ancher painted the picture between 1883 and 1886. She lived in Skagen, at the northern tip of Denmark, where an artists' colony grew up around the fishing community. The kitchen is bare and practical, typical of local households, with fish and vegetables set out on the table. Her real subject is light and colour: the red skirt, dark blouse and yellow curtain carry the whole composition. It is in the Hirschsprung Collection.""",[
sp(.5,.28,.19,"Glowing curtain","The thin fabric turns the daylight into a warm yellow glow that seems to fill the whole room. Ancher became especially admired for studies of sunlight indoors."),
sp(.42,.62,.14,"Red skirt","The strong red is the boldest colour in the dim kitchen. Set against black and ochre, it fixes the eye on the figure without any need for a face."),
sp(.12,.87,.17,"Food on the table","Vegetables and fish show the meal in preparation and point to the livelihood of Skagen, where nearly every household depended in some way on the sea."),
sp(.82,.5,.14,"Open door","The dark panel of the door frames the lit window and adds depth. It gives the impression of glimpsing an ordinary moment from the next room.")])

A('Q20491541','',"""Mourners in dark clothes crowd a low room around a bier heaped with greenery, while a clergyman stands beneath wreaths hung on the pink wall.
Anna Ancher painted the scene in 1891. Born in Skagen, she was the only one of the painters associated with its artists' colony who had grown up there, and she knew its homes and customs from childhood. She records the gathering without theatre: heads are bowed, bodies press close, and daylight from the window moves softly over black cloth. The colour of the walls and the blue shadows keep the picture luminous despite its subject. It is in the Danish National Gallery.""",[
sp(.45,.38,.09,"The clergyman","His white collar and upright stance make him the still centre of the room. A home service before burial was customary in many rural communities."),
sp(.4,.54,.14,"Greenery","Branches and wreaths cover the bier, a common mark of respect where garden flowers were scarce or out of season. They are the freshest colour in the scene."),
sp(.45,.17,.14,"Hanging wreaths","The circles of leaves repeat against the pink wall. Without any grand symbols they signal that an ordinary living room has been given over to mourning."),
sp(.72,.6,.2,"Dark clothing","The mass of figures is painted in blues and near blacks rather than flat black, so that light can still play across shoulders and folds.")])

A('Q20054627','da:Juledag 1900',"""Five women in dark dresses sit and stand around a table covered with a white cloth, a closed book before them. Each is lost in her own thoughts.
Michael Ancher worked on this large group portrait for three years and finished it in 1903. The Skagen painters often drew on their families and friends, and although they championed open-air painting, Ancher never gave up the ideals of classical art. He was rooted in Dutch seventeenth-century painting, and the arrangement of sitters round a central table recalls the group portraits of Frans Hals and Rembrandt. It is in Skagens Museum.""",[
sp(.57,.5,.11,"Elderly woman","Seated frontally with folded hands, she forms the quiet centre of the group. The others are arranged around her like supporting figures in an old Dutch portrait."),
sp(.5,.8,.2,"White tablecloth","The broad pale cloth reflects light up toward the faces and gives the sombre dresses something to stand against. Its creases are carefully recorded."),
sp(.32,.77,.09,"Closed book","The large volume on the table suggests that something has just been read aloud, fitting a holiday afternoon given to reflection rather than festivity."),
sp(.69,.35,.09,"Standing girl","Her lighter blouse and higher head break the row of dark figures. The youngest face introduces a sense of generations gathered in one household.")])

A('Q20355597','da:Den druknede',"""Fishermen stand in heavy silence around a table on which a drowned man lies, still in yellow oilskins, as daylight falls from a small window.
Michael Ancher painted the scene in 1896. It was prompted by the death of the Skagen fisherman and lifeboatman Lars Kruse, who drowned at work together with another man. Kruse had become known throughout Denmark after the writer Holger Drachmann told of his exploits, and many newspapers reported his funeral. Ancher had long painted the rescuers and fishers of Skagen as modern heroes; here he shows the price of their trade.""",[
sp(.64,.54,.14,"Yellow oilskins","The bright coat catches the light and makes the dead man the focus of the dim room. It was the working dress of fishermen in foul weather."),
sp(.4,.45,.12,"Bearded fisherman","Standing tall with lowered eyes, this figure sets the tone of restrained grief. No one gestures or weeps openly, which makes the weight of the moment stronger."),
sp(.83,.57,.13,"Seated mourner","Bent in his dark cap and coat, the man closes the group. His stillness suggests exhaustion as much as sorrow, the weariness of a community used to such losses."),
sp(.8,.28,.12,"Small window","A single source of daylight organises the whole composition, picking out the faces and hands one by one. The method recalls the Dutch masters whom Ancher admired.")])

A('Q22443298','en:Stetind in Fog',"""The sheer peak of Stetind looms through mist above a dark sea, painted almost entirely in greys, whites and browns. Surf breaks on a stony shore.
Peder Balke painted the picture in 1864. He had found the motif on his first long journey to northern Norway in 1832, when the dramatic coast made a deep impression on him, and he returned to the mountain several times in later life. Stetind stands at the head of the Stefjorden in Tysfjord, and in a public broadcasting poll it was chosen as Norway's national mountain. Balke's thin, swift handling was highly unusual for his time.""",[
sp(.45,.35,.16,"The peak","The blunt, towering granite summit is unmistakable to anyone who knows it. Balke reduces it to a few decisive strokes so that it seems to float free of the ground in the fog."),
sp(.7,.5,.22,"Veiling mist","Paint is thinned and wiped so the pale ground shines through. This economical technique creates atmosphere with very little material and looks strikingly modern."),
sp(.35,.8,.2,"Northern sea","A dark band of water and foam firmly anchors the pale, airy upper part of the picture. Few southern painters had then seen the Arctic coast for themselves."),
sp(.37,.95,.08,"Shore stone","The single warm-brown rock close by gives a measure for the distance. It is one of very few solid accents in an almost monochrome picture.")])

import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q1523789','en:Self-Portrait with Death Playing the Fiddle',"""The painter pauses with brush and palette and tilts his head, as a grinning skeleton leans over his shoulder to play a violin close to his ear.
Arnold Böcklin, a Swiss painter of the Symbolist generation, made this self-portrait in 1872 and showed it that year at the Munich art society, where it helped to establish his reputation. The idea of Death as a companion at work goes back to older northern pictures, notably a portrait then thought to be by Holbein. It is one of his best-known images and hangs in the Alte Nationalgalerie in Berlin.""",[
sp(.45,.3,.15,"Listening painter","Böcklin does not turn round to look. His eyes are fixed and attentive, as though he hears the music and lets it guide the next stroke of the brush."),
sp(.73,.17,.14,"Death","The skull presses close with an eager, open grin. Placed right behind the artist, it is a reminder that every work is made within a limited span of life."),
sp(.8,.33,.13,"Single string","Death bows a fiddle on which only the lowest string is often noted to remain. The detail suggests a thread of life that may break at any moment."),
sp(.2,.82,.16,"Brush and palette","The tools of the trade are held steady and ready. Against the skeleton's tune they stand for the artist's answer: to keep working while there is still time.")])

A('Q1194961','en:War (Böcklin)',"""Riders sweep across a dark sky on wild horses above a town, while flames and smoke rise from the buildings below.
Böcklin painted two versions of War in quick succession in 1896, near the end of his life. This first one is in the Galerie Neue Meister in Dresden; the second, regarded as unfinished, is in Zürich. The subject draws on the horsemen of the Book of Revelation, but the painter arranges them as a single rushing mass. Nightmares of war, pestilence and death occupied him increasingly in these years.""",[
sp(.7,.17,.17,"Death as rider","A skeletal figure leads among the horsemen, the plainest of the personifications. Its bony head stands out against the darker shapes that crowd around it in the sky."),
sp(.35,.45,.2,"Leaping horses","The animals stretch at full gallop without touching any ground. Their diagonal sweep carries the eye downward and makes the calamity seem impossible to halt."),
sp(.45,.83,.2,"Threatened town","Roofs, arches and towers of an Italian-looking town lie in the path of the riders. Such buildings recall the country where the painter spent many years."),
sp(.7,.6,.16,"Fire and smoke","Red glows and billowing smoke link the sky with the ground. Colour does much of the work of conveying destruction without showing individual violence.")])

A('Q7200559','en:Plague (painting)',"""Death rides a great bat-winged creature down a village street, swinging a scythe, while people fall beneath its path.
Böcklin painted the panel in tempera in 1898, only three years before he died. It shows how strongly visions of war, disease and death had taken hold of him. The narrow street acts like a funnel, driving the monster straight toward the viewer. The painting was left in a rough, urgent state, with flat shapes and stark contrasts that strengthen its nightmarish force. It belongs to the Kunstmuseum in Basel.""",[
sp(.47,.2,.14,"Rider with scythe","The gaunt figure wields the traditional weapon of Death. Seen head on above the rooftops, it appears to aim at whoever stands where the viewer stands."),
sp(.3,.42,.22,"Black wings","The spread of dark membrane cuts across the whole width of the street. It blots out the light and turns an illness into a visible, flying monster."),
sp(.4,.83,.18,"The fallen","A figure in red and another in white lie collapsed on the paving. Their bright clothes make them the most vivid things in a drained setting."),
sp(.85,.25,.14,"Village houses","Plain pale walls and small windows close in on both sides. The ordinary architecture makes the intrusion of the monster all the more frightening.")])

A('Q22330066','en:Roger Freeing Angelica',"""A chained woman stands against a tree while an armoured knight approaches on a strange mount and a huge blue serpent coils around her feet.
Böcklin painted this small picture in 1873. It illustrates an episode from Orlando Furioso, the sixteenth-century poem by Ariosto, in which the knight Ruggiero, or Roger, saves the princess Angelica from a sea monster. The motif is closely related to the ancient legend of Perseus and Andromeda, and to Saint George. Glowing colour and a playful fantasy are typical of the painter. It is in Berlin's Alte Nationalgalerie.""",[
sp(.25,.18,.17,"The knight","Dressed in red with a plumed helmet, the rescuer rides in from the side. His steed evokes the winged hippogriff on which the hero of the poem travels."),
sp(.6,.25,.14,"Angelica","Bound to the trunk, the princess turns her face away from the beast. Her pale figure and golden drapery form the bright centre of the composition."),
sp(.3,.65,.24,"Blue serpent","The monster's scaly coils are painted in shimmering blues and whites. It is as decorative as it is menacing, filling much of the small panel."),
sp(.55,.86,.15,"Monster's head","The jaws rest low near the water and rocks, with a watchful eye. The threat is still alive as help arrives. Its blue body loops back to this point.")])

A('Q749201','de:Die bösen Mütter',"""A woman hangs entangled in the branches of a bare, twisted tree that rises from a vast snowfield, with cold mountains on the horizon.
Giovanni Segantini painted the work in 1894. It is one of his best-known pictures and the last of four in which a woman appears in a tree. The motif draws on a poem presented as a translation from Indian literature, in which mothers who refused their children atone in a frozen waste before being redeemed. The clear Alpine light and landscape come from the mountains where the painter lived. It is in the Belvedere in Vienna.""",[
sp(.66,.32,.15,"Woman in the tree","Her hair is caught in the branches and her body arches in pale drapery. The pose mixes suffering with the beginnings of release, as an infant seeks her breast."),
sp(.68,.6,.2,"Twisted trunk","The gnarled tree bends like a living creature over the snow. Its curving line unites it with the figure so closely that the two seem one form."),
sp(.35,.75,.22,"Snowfield","An unbroken expanse of blue-white snow is built from fine parallel strokes. This divided technique gives the cold surface its glitter and depth. No other figure breaks the stillness."),
sp(.15,.42,.16,"Alpine range","The mountains glow faintly under an evening sky. They are observed from nature, anchoring a visionary subject in a real and recognisable world. Their ridges run in a long quiet band.")])

A('Q1121644','en:Roman Carts',"""Three horse-drawn carts wait by a long sunlit wall, while a man sits resting in the shade and an animal lies on the dusty ground.
Giovanni Fattori painted this small panel around 1872 to 1873, during a stay in Rome. He was a leading member of the Macchiaioli, Tuscan painters who built their pictures from bold patches of light and dark, often on small wooden supports, working close to what they saw. The simple shapes of wall, carts and shadows make a modest roadside pause into a strong design. It is in the Palazzo Pitti in Florence.""",[
sp(.77,.45,.14,"White horse","The pale animal stands with lowered head, catching the full force of the sun. It provides the brightest accent against the warm ochre of the wall."),
sp(.35,.4,.18,"Covered carts","The high hoods form dark rounded shapes that repeat along the road. Their silhouettes give the composition its steady rhythm and suggest the heat of the day."),
sp(.68,.8,.15,"Resting animal","Lying flat on the earth, the dark horse or mule is a single compact patch. Nothing moves, and the scene records pure waiting. Its shadow clings closely to it on the pale ground."),
sp(.5,.14,.22,"Sunlit wall","The plain diagonal of masonry fills much of the panel. It closes off the distance and serves as a screen on which light and shadow can play.")])

A('Q3795550','en:The Rest (Fattori)',"""A tired farmer sits on the ground in the shade of two great white oxen, next to a red cart, with flat land stretching to the sea or horizon.
Fattori painted the work in 1887 and counted it among his best. It comes from his long observation of the Maremma, the then poor coastal country of southern Tuscany, where cattle and herdsmen gave him many subjects. The low horizon and broad shapes give the humble pause a monumental quality without any sentiment. The canvas is in the Pinacoteca di Brera in Milan.""",[
sp(.16,.7,.12,"Weary farmer","Hat pulled down and legs stretched out, the man sits almost motionless. His small dark figure measures the size of the animals that share his rest."),
sp(.48,.4,.2,"White ox","The great horned beast is modelled in cool greys and whites. Its broad flank dominates the picture and speaks of patient strength. Its long horns curve against the sky."),
sp(.85,.18,.17,"Red cart","The painted wood of the cart and its wheel add the strongest colour. It is the working tool that man and oxen have just left standing."),
sp(.2,.25,.2,"Open country","The land runs flat and bare to a distant band of blue under a pale sky. The emptiness conveys heat, silence and the loneliness of the work.")])

A('Q28547106','en:Cousin Argia',"""A young woman in a grey jacket sits sideways in a chair and turns to look out, a small flower in her folded hands.
Fattori painted this portrait in oil on card in 1861. A label on the back records that it was made for his dear cousin Argia in that year. The painter, one of the Macchiaioli group in Florence, reduces the setting to a plain pale wall and builds the figure from clear areas of tone. The result is frank and quiet, far from the flattering polish of fashionable portraits. It is in Florence's Gallery of Modern Art.""",[
sp(.57,.28,.14,"Direct look","Dark eyes meet the viewer calmly over the turned shoulder. The unforced expression suggests a sitter at ease with someone she knew well. It is the look of a relative rather than a client."),
sp(.3,.66,.2,"Grey jacket","Broad planes of grey with a white edge define the body. Such simple masses of tone show the method that the painter and his friends championed."),
sp(.18,.82,.13,"Flower in hand","The tiny bloom held in the lap is the one delicate accent. It softens the sober costume and gives the hands something to do. A white cuff frames the hands."),
sp(.82,.15,.18,"Bare wall","The empty light ground sets off the dark hair and clear profile of the shoulders. Nothing distracts from the person herself. The plainness was a deliberate choice.")])

A('Q1213594','en:The Hülsenbeck Children',"""Three children fill the foreground of a garden: two stride along, one flourishing a whip, while the smallest sits in a little wooden cart and grasps a sunflower leaf.
Philipp Otto Runge painted the group in 1805 and 1806. It is often considered his masterpiece. A leading German Romantic who died of tuberculosis at only 33, he shows the children of a Hamburg business associate at their own eye level, so that they appear large and self-possessed. Instead of small adults, they are presented as vigorous beings close to nature. The canvas is in the Hamburger Kunsthalle.""",[
sp(.52,.4,.15,"Raised whip","The boy lifts his toy with a bold gesture and looks straight out. His energy sets the tone for a portrait without any formal posing. His curls and buttoned suit are painted with care."),
sp(.2,.75,.17,"Child in the cart","The youngest sits wide-eyed and solid, holding tightly to a leaf. The cart links all three in a single game. The bright cheeks and white frock stand out in the corner."),
sp(.15,.17,.16,"Sunflowers","The tall plants tower like trees beside the children. Runge was interested in plant life as a symbol of growth, which childhood shares. Their heads are as large as the children's faces."),
sp(.82,.62,.17,"Fence and house","The white palings lead back to buildings of the town. This exact record of a real place anchors the group in ordinary daily life. Every slat is clearly drawn.")])

A('Q20355259','da:Kalkemanden. Det gamle hus bliver pudset op',"""A man in worn work clothes stands with his whitewash brush and bucket beside an old cottage, while a woman leans from the open window to speak with him.
L. A. Ring painted the picture in 1908. The woman, known as Old Ane, has thrown open her window into the strong sunlight to exchange a few words with Per Nilen, who is freshening her house for spring. Ring, born to a rural family, painted village people throughout his life with close knowledge and no condescension. The work is in the Danish National Gallery.""",[
sp(.4,.38,.14,"The whitewasher","He pauses with one hand on his hip, in no hurry to return to work. His spattered jacket and trousers record many such jobs. His brush rests while the talk goes on."),
sp(.93,.33,.1,"Woman at the window","Only her head and shoulders appear as she leans out. Her presence turns a study of a labourer into a moment of neighbourly talk. The open casement catches the light beside her."),
sp(.66,.85,.11,"Bucket of limewash","The pail holds the lime used to coat walls each year. Painted with a bright gleam, it is a small still life in itself. Splashes of white mark the ground around it."),
sp(.2,.15,.18,"Early spring trees","Bare branches rise against a pale sky. They fix the season in which old houses were cleaned and made ready for summer. Sunlight throws their shadows across the path.")])

A('Q20268661','da:Forår i Hals',"""An old man with two sticks makes his way along a winding village road under a grey sky, past a stream, bare trees and farm buildings.
Ring painted the view in 1892, during a summer journey to North Jutland that took him to Hals and other places and on to Skagen to visit Anna and Michael Ancher. The title speaks of spring, yet the colour is restrained and the air still cool. The slow walker and the awakening landscape set age beside renewal, a contrast that the painter often explored. It belongs to the Danish National Gallery.""",[
sp(.77,.7,.11,"Old walker","Stooped and careful, the man leans on his sticks as he comes toward us. His effort gives the quiet landscape its human measure. His shadow is faint under the cloudy sky."),
sp(.62,.82,.18,"Winding road","The pale sandy track curves from the distance to the near edge. It carries the eye through the village and suggests a long way travelled. A stream and a little bridge run beside it."),
sp(.6,.4,.18,"Budding trees","Thin branches show only the first signs of life. Their fine tracery is painted with patient accuracy against the overcast sky. They lean a little, shaped by coastal winds."),
sp(.18,.38,.14,"Windmill and house","Dark roofs and the mill stand along the horizon. Such buildings marked the life of a small community by the coast. Smoke and distance soften their outlines.")])

A('Q21014963','da:Forår (L.A. Ring)',"""Two young women stand talking on a garden path among flowering trees, one of them holding a straw hat.
L. A. Ring painted this large canvas in 1895 in a garden at Næstved. It shows Sigrid Kähler and her younger sister Ebba, then fifteen. The picture marks a turning point in Ring's life and art: Sigrid, daughter of a noted potter, became his wife the following year. After years of sombre social subjects, he brings in fresh light, spring growth and a mood of quiet expectation. It is in the Hirschsprung Collection.""",[
sp(.6,.28,.13,"Sigrid","The taller figure in a dark dress with a wide lace collar bends her head to listen. Her calm bearing anchors the pair. Her folded hands add to the composure."),
sp(.4,.5,.16,"Ebba","The younger sister in a checked dress turns toward her companion. The bold pattern is the liveliest colour note in the picture. She stands close, her hair tied back."),
sp(.43,.73,.11,"Straw hat","The round pale hat hangs from her hand, catching the light. It suggests a walk interrupted for conversation. Its broad brim makes a bright circle against the dark skirts."),
sp(.25,.2,.22,"Blossoming trees","Young leaves and flowers spread along the path. The season stands for youth, and for the new hopes that the painter himself then felt. Grass and small yellow flowers edge the path.")])

A('Q18600294','da:Banevogteren',"""A railway watchman stands in clogs with his back half turned and looks along the empty line that runs toward the horizon.
Ring signed the picture in 1884, having begun it the year before. It is his first important landscape composition and shows the area of the village of Ring, from which he took his name. A blue-grey tone runs through the whole, giving it a melancholy air. The railway, a sign of the modern world, passes through the countryside while the man waits beside it. It is in the Nationalmuseum in Stockholm.""",[
sp(.55,.42,.16,"The watchman","Upright in cap and long jacket, he is seen from behind and to one side. We share his long look down the line without knowing his thoughts."),
sp(.25,.28,.18,"Converging rails","The tracks run to a point in the distance. Their sharp perspective speaks of places far from this quiet spot. They seem to lead on without end through the flat land."),
sp(.87,.25,.13,"Watchman's hut","The small dark red building is his shelter and post. Its hard edge frames one side of the view. A sign or notice is fixed beside its door."),
sp(.3,.82,.2,"Long shadows","Low sunlight throws stripes across the gravel. They suggest the end or start of a day spent waiting for trains. The man's own shadow joins them on the ground.")])

A('Q21044798','',"""An elderly woman in dark clothes and a hood sits quietly beside a small table as warm light falls on the wall behind her.
Anna Ancher painted this picture in 1883. She had grown up in Skagen, where her family ran the hotel that became a meeting place for visiting artists, and she knew the older people of the town well. Sunlight on a plain wall was one of her great subjects. Here the woman cannot see it, yet it surrounds her, giving the humble room a sense of stillness and dignity. It is in the Hirschsprung Collection.""",[
sp(.58,.25,.15,"Hooded face","The head is bowed under a dark covering, the features in shadow. Without sight, the sitter seems turned wholly inward. Her stillness invites a respectful look."),
sp(.24,.3,.2,"Sunlit wall","A broad patch of yellow light is the liveliest part of the picture. Ancher returned again and again to the way sun colours a bare surface."),
sp(.28,.52,.1,"Cup on the table","A simple yellow vessel stands within reach. Such a few objects are enough to describe a modest daily life. It catches the same warm light as the wall."),
sp(.55,.7,.2,"Dark dress","The heavy garment merges with the shadows below, making a solid shape that sets the glow above in relief. Her hands rest quietly in her lap.")])

A('Q21505107','',"""A woman in a red blouse sews while two fair-haired girls bend over their own work, against a wall alive with sunlight and leaf shadows.
Anna Ancher painted this scene around 1910. By then her colour had grown bolder and her brushwork freer than in her early years at Skagen. A sewing lesson was part of the ordinary upbringing of girls, but the painter's real attention goes to the play of warm and cool patches on the wall, where the shadows of a climbing plant make a pattern of blue. It is in Skagens Museum.""",[
sp(.5,.4,.14,"Teacher in red","Head lowered over her needle, the woman shows by example. Her glowing blouse is the strongest colour and the focus of the group. Her hands and the white cloth catch the sun."),
sp(.57,.73,.14,"Fair-haired girl","Seen from above and behind, the child concentrates on her stitches. Light catches her hair and turns it gold. Another head bends close beside her in the foreground."),
sp(.8,.25,.17,"Leaves and shadows","A trailing plant and its shadows dapple the wall. These cool shapes are painted as freely as the figures. Small leaves are set down in single touches."),
sp(.18,.4,.18,"Patches of sun","Broad strokes of cream and blue describe light falling through a window. Such effects made the painter a pioneer of colour in Denmark. The warm and cool patches shift across the whole wall.")])

A('Q52084579','',"""A small table with a jar of dark clematis stands before a window hung with thin blue curtains, as yellow light fills the room.
Anna Ancher painted this interior in 1913. No person is shown, only a chair drawn near, a cloth, flowers and daylight. In her later work she often reduced a room to a few shapes so that colour could carry the mood: here blue and yellow answer each other across the whole surface. The rooms of her Skagen home gave her many such motifs. The painting belongs to Skagens Museum.""",[
sp(.38,.68,.17,"Clematis","The deep violet-blue flowers form the darkest mass in a pale room. Their loose heads spill over the jar in quick touches. The painted jar beneath has its own blue pattern."),
sp(.55,.25,.14,"Yellow window","Light and autumn or summer foliage beyond the glass glow warmly. It is the source of brightness for everything inside. Small panes divide the glow into neat squares."),
sp(.22,.25,.18,"Blue curtains","The sheer fabric hangs in long strokes and tints the daylight. It frames the window like the wings of a small stage. Their pale folds let the sunshine through."),
sp(.83,.75,.15,"Empty chair","The curved back of a chair enters at the edge. It implies someone who has just left or is about to sit down. Its pale wood almost melts into the light.")])

A('Q20275891','da:Pigen med solsikkerne',"""A young woman in a mustard bodice stands between two rooms and holds a copper bowl crowded with sunflowers.
Michael Ancher painted the picture in 1889. The model was Maren Brems, a maid in the household of Michael and Anna Ancher, shown in their own house at Skagen in her second-best dress, with flowers from the garden. The doorway frames her against a dim blue room, and the yellow blooms glow in front of her. The quiet, clear arrangement shows his admiration for Dutch painting. It is in the Danish National Gallery.""",[
sp(.45,.18,.11,"Pensive face","The girl looks past the viewer with a calm, slightly distant expression. She holds still, as if caught on her way through the door. Her hair is drawn simply back."),
sp(.67,.45,.2,"Sunflowers","Large heads turned in different directions burst from the bowl. They are painted thickly and form the chief splash of colour. Leaves of red and green are mixed among the yellow."),
sp(.57,.62,.11,"Copper bowl","The polished metal reflects warm light. Its solid shape shows the painter's pleasure in household objects. It catches a gleam beneath the mass of flowers she holds."),
sp(.2,.25,.17,"Room beyond","A curtained window glows faintly in cool blue. The contrast of temperatures pushes the figure and flowers forward. A white panelled door balances it on the other side.")])

A('Q20475412','sv:Räddningsbåten förs genom sanddynerna',"""A crowd of fishermen in oilskins and sou'westers, helped by horses, move a heavy lifeboat over snowy sand dunes toward the sea.
Michael Ancher painted this large canvas in 1883, and the Danish National Gallery bought it the same year. Born on the island of Bornholm, he first came to Skagen in 1874 and made the lives of its fishermen his great subject. The rescue service there was manned by local men who put out into violent weather. Ancher shows them without heroics, as a slow, determined group bent to a common task.""",[
sp(.42,.14,.18,"The lifeboat","The long white hull rides above the heads of the men on its carriage. It is the focus of all their effort. Its oars and lines are stowed ready for use."),
sp(.7,.55,.18,"Bent backs","Figures lean and trudge in heavy boots, seen from many angles. Together they convey weight and urgency better than any single gesture. Some turn to speak or look back as they go."),
sp(.94,.16,.08,"Ship in trouble","Far out beyond the dunes a sailing ship lies close to shore in the heaving sea. It explains why the boat must be brought down to the water without delay."),
sp(.3,.88,.2,"Snow and sand","The broken white ground shows the season and the difficulty of the route. Its cool tones set off the browns and blacks. Deep tracks show where others have passed.")])

A('Q21747201','',"""In a plain church lit by a tall window, a family in formal dress gathers as a woman holds an infant in a long white christening robe before the minister.
Michael Ancher painted the picture in 1888. It records an ordinary and solemn occasion with the gravity of a history painting, on a canvas some two and a half metres wide. Each member of the party is individually characterised, and the pale daylight gives the scene its calm. The large scale and frieze of standing figures show his wish to unite realism with classical order. It is in the art museum at Ribe.""",[
sp(.6,.74,.13,"Christening gown","The long white robe falls in soft folds and is the brightest thing in the picture, marking the child as the centre of the day. It reaches far below the arms that hold the child."),
sp(.56,.5,.1,"Woman with the infant","Dressed in ochre, she looks down with quiet care. Her warm colour sets her apart from the dark coats around. Another young woman stands just behind, watching closely."),
sp(.89,.48,.13,"Minister","The bearded man in black holds a book and faces the family. His upright figure balances the group opposite. The space between him and the family lends weight to the rite."),
sp(.68,.15,.18,"Tall window","The grid of small panes admits a cool even light. It gives the church interior its sense of space and stillness. Its light picks out the faces below.")])

A('Q20354992','en:A View towards the Swedish Coast from the Ramparts of Kronborg Castle',"""From the ramparts of Kronborg, the view runs across the Sound to the low Swedish coast, with ships sailing and the Danish flag flying beneath banks of white cloud.
Eckersberg painted the picture in 1829. Kronborg, at Elsinore, guards the narrowest point of the passage into the Baltic and is famous as the setting of Hamlet. The painter records stonework, rigging and sky with equal care, the result of his close study of perspective and of weather. A calm clarity of this kind became the mark of the Danish Golden Age.""",[
sp(.65,.6,.11,"Danish flag","The red flag with its white cross snaps in the breeze. It is the sharpest colour in the view and shows the direction of the wind."),
sp(.13,.3,.17,"Castle towers","The turrets and walls of the fortress rise at one side. Built in Renaissance style, the castle once collected tolls from passing ships. Small figures stroll on the grassy ramparts below them."),
sp(.77,.67,.14,"Ships in the Sound","Vessels under sail are drawn with a marine painter's exactness. They recall how busy this narrow strait was. The far Swedish shore lies as a low blue line behind."),
sp(.6,.22,.25,"Piled clouds","Rounded white clouds recede toward the horizon in careful order. Eckersberg made many studies of the sky and noted the weather daily. Their shadows fall softly on the water.")])

A('Q26532282','en:View of the Forum in Rome',"""Ancient columns and arches stand among later houses under a clear blue sky, with the Palazzo Senatorio on the Capitol closing the view and small figures crossing the open ground.
Eckersberg painted this view in 1814, during his stay in Rome. The ancient complex was then still being excavated, and ruins, farm animals and everyday life mingled there. He worked in front of the motif, a practice that gave his Roman pictures their fresh light and exact detail. He later taught a generation of Danish painters to look in the same way. The painting is in the National Gallery in London.""",[
sp(.1,.45,.17,"Standing columns","Tall shafts still carry part of their carved entablature. They survive from a temple and tower over the buildings around. Their capitals are drawn with an architect's care against the sky."),
sp(.47,.36,.2,"Palazzo Senatorio","The long palace with its bell tower crowns the Capitol. It has been the seat of Rome's civic government since the Middle Ages. Its warm stucco walls rise above older foundations of dark stone."),
sp(.76,.64,.13,"Ancient arch","The half-buried triumphal arch shows how high the ground had risen over the centuries before the diggers came. Houses crowd close beside it, built right up against the ancient stones."),
sp(.83,.84,.14,"Figures and animals","Tiny people go about their business on the bare earth. They give scale and remind us that the ruins were part of a living city. A figure in blue walks near the front.")])

A('Q112273800','en:The Death of Balder (painting)',"""The young god Balder lies struck down in the foreground as the other Norse gods, gathered round Odin's seat, react with horror and grief.
Eckersberg painted the work in 1817 as his admission piece for membership of the Royal Danish Academy of Fine Arts. In the myth, Balder is made safe from every harm except the mistletoe, and dies when an arrow of it is shot at him. The painter treats the northern legend in the clear neoclassical manner he had learned in Paris under David, with firm outlines and theatrical gestures. It remains with the Academy.""",[
sp(.56,.87,.18,"Fallen Balder","The god lies full length with the fatal shaft in his breast. His pale body stretches across the foot of the composition. A blue cloth lies beneath him."),
sp(.56,.4,.13,"Odin","Seated in red and white with his spear, the father of the gods stares in shock. He is the still point among agitated figures. His beard and golden crown mark his rank."),
sp(.82,.66,.15,"Mourning woman","A woman sinks in grief beside the body. Her bowed pose draws on the language of classical sculpture. Others behind her lift their hands in dismay."),
sp(.57,.17,.2,"Darkening sky","Heavy clouds and dark foliage gather overhead. In the myth this death was an omen of the final doom of the gods. A gap of light opens toward the distance.")])

A('Q20355625','da:En korvet på stabelen',"""The hull of a warship under construction rests on its slip, shored up by a forest of timber props, under a plain grey sky.
Eckersberg painted this view in 1828 at Nyholm, the naval dockyard in Copenhagen, with the mould loft behind. The corvette stands on the ramp that will carry it into the harbour when finished. He was deeply interested in ships and in exact construction, studying how hulls were built as well as how they sailed. The loosely painted surroundings keep all the attention on the curving form of the vessel.""",[
sp(.5,.35,.26,"Unfinished hull","The swelling sides show the rows of planking and gun ports. Its complex curves are a demanding exercise in perspective. The raised stern stands high against the empty sky."),
sp(.42,.68,.24,"Timber props","Slanting beams hold the great weight upright. Their repeated lines make a lively pattern against the dark underside. Some are propped from the ground, others braced against one another."),
sp(.84,.55,.14,"Dockyard buildings","A red-roofed building stands at the side, part of the naval works. It gives a measure of the ship's size. Its plain walls contrast with the intricate timbers."),
sp(.3,.87,.2,"Slipway","The sloping ramp will take the hull to the water at launch. Loose planks and offcuts show work still going on. Puddles and mud suggest a working yard in ordinary weather.")])

A('Q21994841','en:Two Men Before a Waterfall at Sunset',"""Two small figures stand in a rocky glade among dark firs, facing a tall waterfall as the sunset glows behind the hills.
Dahl painted this work in 1823 in Dresden. The men are thought to be the artist himself and his friend Caspar David Friedrich, and the landscape is inspired by Dahl's native Norway. It pays homage to Friedrich's picture of 1819, Two Men Contemplating the Moon. Where Friedrich is hushed and symbolic, Dahl adds the movement of water and a closer observation of rocks and trees. It is in the Metropolitan Museum of Art.""",[
sp(.15,.82,.11,"Two friends","Seen in dark coats, the pair pause to look and talk. Their small size invites the viewer to share their contemplation of nature. One wears a cap and leans a little toward the other."),
sp(.2,.45,.17,"Waterfall","A white ribbon drops through the shadowed cliff. It is a Norwegian motif that the painter made his own. Its foam is the brightest note in the dark left side."),
sp(.62,.3,.22,"Tall firs","The pointed trees stand black against the evening sky. Their vertical rhythm frames the scene like pillars. They are painted branch by branch from close study."),
sp(.4,.43,.14,"Sunset glow","A band of orange lingers on the horizon. The fading light sets a mood of reflection and friendship. Clouds above are touched with pink and grey.")])

A('Q78637493','en:Copenhagen Harbor by Moonlight',"""Moonlight falls through long bands of cloud onto the harbour of Copenhagen, where masts, spires and tall warehouses stand in silhouette and men work on a quay.
Dahl painted the view in 1846. Born in Bergen and settled in Dresden, he had studied at the Academy in Copenhagen as a young man and kept ties with the city. Moonlit scenes were among his favourite subjects, allowing him to combine Romantic mood with exact knowledge of places and ships. The canvas belongs to the Metropolitan Museum of Art in New York.""",[
sp(.44,.48,.1,"The moon","The bright disc breaking through cloud is the source of the silver light. Its reflection runs down across the water below. It hangs low, just above the roofs."),
sp(.37,.45,.09,"Church spire","The slender tower rises against the sky as a landmark of the city. It helps to fix a place amid the shadows. Masts of moored ships echo its upright line."),
sp(.9,.4,.14,"Warehouses","Tall gabled buildings line the waterfront. Such storehouses held the goods of a busy trading port. Their many windows are barely visible in the dusk."),
sp(.35,.83,.2,"Workers on the quay","Dark figures move among barrels, ropes and timber. Their activity shows that the harbour does not sleep with nightfall. Small boats cross the gleaming water beyond them.")])

import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q4396378','en:Rye (Shishkin)',"""A field of ripe rye stretches to the horizon under a broad summer sky. A rutted track winds into the grain, and tall pines stand over the field like sentinels.
Shishkin finished the picture in 1878. It shows country near the village of Lekarevo, west of Yelabuga in Tatarstan, the region where he was born in 1832 into a merchant family. He returned there often, and the landscape of his childhood shaped his idea of Russian nature as generous and vast. The canvas, nearly two metres wide, is in the Tretyakov Gallery in Moscow and ranks among his most familiar images.""",[
sp(.79,.3,.17,"The great pine","One veteran tree towers above the others. Shishkin studied conifers so closely that their bark, limbs and crowns can be told apart, like the features of individual people."),
sp(.22,.4,.17,"Lone pines","Trees left standing in cultivated land recall the forest that once covered it. Their scattered rhythm leads the eye back toward the distant horizon."),
sp(.5,.78,.16,"Ripe grain","The golden rye is rendered with countless fine strokes. Rye was the staple of peasant life, so a heavy crop spoke of plenty as well as beauty."),
sp(.45,.9,.11,"Winding track","The path dips and disappears among the stalks. It invites the viewer into the space and hints at people who work this land, though none are shown.")])

A('Q4311015','ru:На севере диком…',"""A solitary pine laden with snow stands on a cliff edge in blue moonlight, with a dim northern distance falling away below.
Shishkin painted the canvas in 1891 as an illustration to a poem by Lermontov, itself a rendering of verses by Heinrich Heine, in which a lonely pine dreams of a palm in a far southern desert. The commission came from a Saint Petersburg publisher preparing a richly illustrated edition of Lermontov for the fiftieth anniversary of the poet's death, with Vrubel among the other artists. The painting is now in the Kyiv National Art Gallery.""",[
sp(.38,.45,.24,"Snow-bound pine","The branches sag under their white load, turning the tree into a single cloaked form. In the poem the snow is likened to a rich garment that wraps it."),
sp(.3,.82,.2,"The cliff","Rounded masses of snow cap the rock at the very edge of a drop. The precipice stresses how cut off the tree is from anything around it."),
sp(.8,.55,.17,"Blue distance","A nearly featureless expanse of night occupies the other half of the picture. The emptiness carries the theme of longing across impossible distances. The tree is utterly alone."),
sp(.7,.14,.16,"Night sky","Deep blue with faint bands of cloud, the sky keeps the colour range cold and narrow. Such restraint is unusual for a painter known for bright summer woods.")])

A('Q16346518','ru:Дождь в дубовом лесу',"""Rain sifts through a misty oak forest. A couple shelter under an umbrella on the muddy path, while another figure walks on farther off.
Shishkin painted the scene in 1891. The damp air and fine drizzle separate the nearer trunks from those dissolving in the distance, and the soft range of silvery greens and browns is admired for its delicacy. The light is diffuse, with no strong shadows. Though best known for exact, sunlit studies of woodland, the painter here shows his command of atmosphere. The canvas hangs in the Tretyakov Gallery.""",[
sp(.51,.62,.08,"Couple with umbrella","The two walkers, seen from behind, give scale to the great trees. Figures are rare in Shishkin's woods, and these add a quiet human story to the weather."),
sp(.45,.22,.2,"Misty distance","Trunks grow paler the farther back they stand until they merge with the white air. This gradual fading creates depth without any need for strong contrast."),
sp(.55,.88,.14,"Puddles and mud","Water standing in the ruts reflects the trees and sky. The wet path is as carefully observed as the foliage above it. The fog does the work of perspective."),
sp(.82,.38,.18,"Dark oaks","The heavy, moss-toned trunks frame the clearing. Oak forests of this kind were valued as a distinct landscape, very unlike the pine woods the artist painted so often.")])

A('Q9339735','pl:Sosny w słońcu',"""Slender pine trunks rise from sandy, sunlit ground and cast long shadows toward the viewer. Behind them the forest glows in a warm haze.
Shishkin painted this study of 1886 as one of many on a theme that had fascinated him since youth, the pine wood in sunshine. Though he called it a study, it has the completeness of a finished picture. The artist worked repeatedly outdoors, observing how light filtered through needles and struck bark, and these observations fed his larger forest compositions. The canvas is kept in the Tretyakov Gallery in Moscow.""",[
sp(.68,.45,.2,"Lit trunk","Sunlight catches the flaking bark, warming it to pink and ochre. The vertical trunk is the backbone of the design and runs almost the whole height of the canvas."),
sp(.3,.35,.17,"Second pine","A companion trunk repeats the upright a little farther back. The pair measure the depth of the clearing and set up a calm, steady rhythm. Its companion stands nearer."),
sp(.45,.8,.2,"Long shadows","Dark stripes lie across the dry ground and show how low and strong the sun is. They also lead the eye from the foot of one tree to another."),
sp(.82,.62,.16,"Distant wood","The farther trees are painted more loosely, in a bright blur of greens. This softness lets the two main trunks stand out crisply. Sandy ground and low plants complete the scene.")])

A('Q4400244','en:The Mermaids (Kramskoi)',"""Pale young women in white gather by a dark pond under moonlight, sitting and standing among reeds and fallen branches. A cottage can be made out on the slope beyond.
Kramskoi painted the picture in 1871. It shows rusalki, water spirits of Slavic belief who came out at night as young women to sing and dance; some traditions held them to be the souls of girls who had drowned or died unmarried. The subject is linked with Gogol's tale of a May night. Kramskoi, a leader of the realist painters known as the Wanderers, set himself the challenge of making moonlight and legend feel convincing.""",[
sp(.45,.55,.18,"The water maidens","The figures are scattered in quiet, listless poses. Their white shifts gather what light there is, so that they seem to glow faintly and belong to another world."),
sp(.82,.18,.12,"Cottage on the hill","The dim house marks the boundary of ordinary village life. Its nearness to the spirits adds to the unease of the scene. Its windows show no welcome."),
sp(.8,.85,.15,"Reeds and driftwood","A tangle of broken branches fills the near bank, painted with a realist's care. The solid detail helps make the supernatural company believable. The place feels remote and still."),
sp(.2,.25,.18,"Dark slope","Deep shadow swallows the trees and hillside. By keeping the colour nearly monochrome, the painter captures the way moonlight drains the world of its hues. Only the pale figures stand out clearly.")])

A('Q16685049','fr:L\'Apiculteur (Kramskoï)',"""An old man sits resting on a log in a sunny, overgrown bee yard, leaning on his stick among tall weeds and flowers. Hives stand on the slope behind him.
Kramskoi painted the picture in 1872 and showed it at the third exhibition of the Wanderers, the group of realist painters who took their shows from town to town. It was also known by such titles as Old Man at the Apiary and Grown Old. Peasant subjects were central to the movement, which sought to treat country people with seriousness. The work belongs to the Tretyakov Gallery in Moscow.""",[
sp(.45,.38,.14,"The old beekeeper","White hair, loose shirt and bowed shoulders describe a long working life. His pause seems less a pose than a moment of real tiredness."),
sp(.32,.14,.18,"Hives","Simple wooden hives on stumps dot the hillside. Beekeeping had long been part of Russian village economy and was often left to older people."),
sp(.75,.62,.2,"Wild growth","Tall plants and flowers surround the man, painted with great variety. Their lush summer vigour makes a gentle contrast with his age. It is the height of the honey season."),
sp(.4,.8,.12,"Walking stick","The long staff steadies him and draws a diagonal across the lower part of the picture, tying the figure to the ground on which he has spent his years.")])

A('Q4369769','fr:Le Garde-forestier (Kramskoï)',"""A forest watchman with a long red beard looks warily from the canvas, a battered cap on his head and a heavy stick on his shoulder.
The picture, known in Russian as Polesovshchik, belongs to a kind of painting that spread in Russia in the 1870s: the portrait of a type, a particular face that also stands for a whole class of people. It has been given other names, including Man with a Cudgel and Man in a Hat Pierced by Bullets. Kramskoi, the guiding spirit of the Wanderers, made several such studies of peasants. It is held by the Tretyakov Gallery.""",[
sp(.45,.34,.14,"Searching eyes","The pale, alert gaze is the focus of the whole work. It gives the man a guarded intelligence and resists any picture of the peasant as simple. He seems to be sizing up a stranger."),
sp(.5,.18,.13,"Holed cap","The worn cap is pierced, a detail behind one of the picture's alternative titles. It hints at dangers met while guarding the woods against poachers and thieves."),
sp(.38,.58,.2,"Red beard","The long beard is painted in flowing, warm strokes that stand out against the grey-green coat and muted surroundings. It suggests a man used to being out in all weathers."),
sp(.8,.68,.15,"Coarse coat","The plain rough garment is treated broadly, leaving the finish for the head. This difference in handling directs attention where the painter wants it.")])

A('Q4426802','fr:Le Contemplatif (Kramskoï)',"""A man in a worn coat and fur hat stands motionless on a snowy forest path, arms folded across himself, lost in thought.
Kramskoi painted the picture in 1876, one of a series from the 1870s and early 1880s showing peasants and other plain people absorbed in their own inner lives. The figure is not doing anything, and that is the point: the painter asks what goes on behind such a face. Dostoevsky later made this picture famous by describing it in The Brothers Karamazov. It is now in the national art museum in Kyiv.""",[
sp(.52,.3,.13,"Absent gaze","The eyes look without seeming to see. The expression suggests a mind turned inward, gathering impressions that it may not yet be able to put into words."),
sp(.5,.48,.17,"Folded arms","The arms are drawn close, against the cold or out of habit. The closed posture makes the man self-contained and separate from the viewer. He seems unaware of being watched."),
sp(.18,.6,.18,"Winter thicket","Bare stems and young growth are dusted with snow. The fine, pale tangle leaves the dark figure as the one solid shape. The season seems caught between snowfall and thaw."),
sp(.52,.9,.13,"Snowy path","Worn boots stand in trampled snow. The track suggests a journey interrupted, as if the walker had simply stopped where a thought took hold of him.")])

A('Q18689412','en:Portrait of Fyodor Dostoevsky',"""Dostoevsky sits in a drab overcoat against a plain dark ground, his hands locked around one knee and his eyes turned down and aside.
Perov painted the portrait in 1872 on commission from the collector Pavel Tretyakov, who was assembling likenesses of the leading figures of Russian culture; others in the series included Turgenev and the playwright Ostrovsky. The painting was well received and has become the most familiar image of the writer. By leaving out furniture and props, Perov concentrates entirely on the face, the hands and the sense of a man deep in thought.""",[
sp(.5,.25,.14,"The bowed head","Light falls on the high forehead and leaves the eyes shadowed. The writer does not meet the viewer, as though following an idea of his own."),
sp(.34,.82,.13,"Clasped hands","The interlaced fingers form a closed circle with the arms. The tense grip is often seen as an outward sign of concentration and inner strain."),
sp(.6,.56,.22,"Grey coat","The heavy, unadorned garment is painted in muted browns and greys. Its plainness suits a sitter whose life had included penal servitude in Siberia."),
sp(.14,.3,.16,"Bare background","Nothing distracts from the figure. The dark, even space isolates the writer and gives the portrait much of its gravity. The same economy marks Perov's other portraits of writers.")])

A('Q16518912','ru:Тройка (картина Перова)',"""Three children harnessed like a team of horses drag a sledge with a great barrel of water along a frozen street, while a man pushes from behind.
Perov painted the picture in 1866. Its full title calls the children apprentices carrying water, and its short title borrows the word for a team of three horses, a bitter joke. It is the largest of his genre scenes and one of the most emotional. Perov believed that painting should speak of the hardships of ordinary people, and this work became one of the best-known indictments of child labour in Russian art. It hangs in the Tretyakov Gallery.""",[
sp(.53,.62,.14,"The young team","The three lean forward into the rope, their faces raised against the wind. Each is given a different expression of effort and weariness. Their mouths are open, as if gasping in the cold."),
sp(.74,.47,.12,"Water barrel","The huge cask, crusted with ice, dwarfs those who haul it. Before piped supply, water had to be carried through town by hand or cart."),
sp(.24,.72,.1,"Running dog","The dog bounding beside the sledge adds movement and a note of free energy that sharpens the contrast with the harnessed children. It is the only willing runner of the group."),
sp(.22,.22,.22,"Bleak wall","A long blank wall and grey winter air close off the background. The empty street offers no help or comfort to the little procession. Hoarfrost and drifting snow tell how bitter the day is.")])

A('Q4340473','ru:Охотники на привале',"""Three hunters rest on the autumn steppe among their guns and game. One tells a tale with spread fingers, one scratches his head doubtfully and the youngest leans in to listen.
Perov painted the scene in 1871, late in his career, when he had turned from the grim subjects of his earlier work toward gentler observation of character. The picture is a comedy of types: the seasoned boaster, the sceptic and the eager novice. It quickly became one of the most loved and most often reproduced images in Russian art. The canvas is in the Tretyakov Gallery in Moscow.""",[
sp(.3,.42,.13,"The storyteller","Wide eyes and clawed hands show him at the climax of some improbable adventure. His gestures make the tale almost audible. The others have become his audience."),
sp(.49,.45,.1,"The sceptic","Stretched out with his cap pushed back, the middle man smirks and scratches behind his ear. He has clearly heard stories like this before."),
sp(.62,.47,.12,"The novice","The young man in a red shirt leans forward, caught up completely. His belief is what keeps the narrator going. His whole attention is fixed on the speaker."),
sp(.18,.86,.16,"Guns and game","Birds, a hare and hunting gear lie in the grass, painted as a still life. They record a day's sport on open country under a cloudy sky. Nothing suggests that they mean to move soon.")])

A('Q18114400','cs:Vesnické křížové procesí na Velikonoce',"""A ragged Easter procession straggles through the mud of a village. Banners and icons lean at odd angles, while some of the company can barely stay upright.
Perov painted the picture in 1861, the year serfdom was abolished. A committed realist, he used his art to show the hardship and backwardness of village life, and here he turned a solemn feast into a sharp satire on drunkenness and on the conduct of the clergy. The work caused a scandal, and it was judged improper for public exhibition. It is now one of the best-known of his early paintings, held by the Tretyakov Gallery.""",[
sp(.71,.43,.11,"Unsteady priest","The cleric lurches down the porch steps in his vestments. This disrespectful figure was the chief reason the picture gave offence. One hand fumbles at the rail for support."),
sp(.54,.6,.12,"Woman with an icon","She walks at the head of the group, singing or calling with raised face, holding the sacred image against her apron. Her earnestness sets off the confusion behind."),
sp(.38,.42,.13,"Tilted banner","The red church banner and the other holy objects sway out of line. Their disorder mirrors that of the people who carry them. Nobody seems to notice or care."),
sp(.18,.18,.2,"Bare tree and sky","Leafless branches against a heavy grey sky give a raw early spring. The dreary weather offers none of the joy the festival should bring. Slush and puddles underfoot complete the picture of neglect.")])

A('Q4343804','fr:Pan (Vroubel)',"""The god Pan sits on a mossy stump at dusk, an old, shaggy being with pale blue eyes and gnarled hands, holding his pipes. A crescent moon rises behind him.
Vrubel painted the canvas in 1899. The character comes from Greek myth, but he is set in a northern Russian landscape of bog, birches and river, so that he resembles the leshy, the forest spirit of Slavic folklore. The picture belongs to a group of fantastic subjects the artist painted in these years and is often considered the finest of them. It is in the Tretyakov Gallery.""",[
sp(.4,.2,.14,"Watery eyes","The clear blue eyes seem to reflect the marsh water. They give the ancient creature a gaze that is at once childlike and very old. This mixture was typical of the artist's imaginary beings."),
sp(.4,.4,.15,"Gnarled hand","The thick fingers look like roots or knots of wood. Vrubel builds flesh and bark from the same broken patches, so that the god grows out of the land."),
sp(.82,.14,.1,"Crescent moon","The dull orange moon is low over the flat country. It sets the hour when, in folk belief, spirits were likely to appear. It is the only warm light."),
sp(.12,.81,.13,"Reed pipes","Pan's traditional instrument identifies him. According to myth he made it from reeds into which a nymph he pursued had been changed. Its sound was said to fill lonely places.")])

A('Q18238631','fr:Le Démon volant',"""A great winged figure lies stretched along an extremely long canvas, flying above snowy mountain peaks in cold greys and whites.
Vrubel painted it in 1899 and left it unfinished, for reasons unknown. He had returned to Lermontov's poem The Demon eight years after illustrating it, when he produced an image of the Demon with Tamara. The hero is not a simple devil but a proud, solitary spirit condemned to wander. Vrubel abandoned academic proportion, which makes the figure hard to read at first glance, its body and wings merging with rock and sky. It is in the Russian Museum.""",[
sp(.67,.45,.1,"The Demon's head","A dark mass of hair frames a brooding face. The spirit looks outward with the melancholy that runs through all of Vrubel's versions of the theme."),
sp(.3,.45,.14,"Outstretched body","The elongated limbs run with the shape of the canvas. Their horizontal sweep conveys endless, weightless flight more than any beating of wings could."),
sp(.15,.3,.1,"Mountain peaks","The snowy ranges of the Caucasus, where the poem is set, pass below. Their facets are painted in the same crystalline manner as the figure."),
sp(.82,.55,.12,"Dark wings","Broad, fractured planes of paint suggest feathers and stone at once. This broken surface is a hallmark of the artist and was admired by later painters.")])

A('Q4378834','fr:La Princesse Grioza',"""A dying troubadour in the bow of a ship gazes toward a vision of his distant princess, while sailors and billowing sails fill a vast arched panel.
Vrubel designed the work in 1896 on Edmond Rostand's verse play The Faraway Princess, about the poet Jaufré Rudel, who loves a lady he has never seen and sails to find her. Made as a huge decorative panel about fourteen metres wide, it is among the most celebrated works in Moscow. A majolica version decorates the facade of the Metropol Hotel, and the painted panel hangs in the Tretyakov Gallery.""",[
sp(.3,.4,.14,"The vision","A pale, flowing figure floats toward the poet, half woman and half wave. She is the dream he has followed across the sea. Her long hair and veils dissolve into the foam."),
sp(.53,.45,.11,"The troubadour","Stretched back with his harp, the sick poet raises himself to see. In the play he reaches his beloved only as his life is ending. His companions watch the sea and sails around him."),
sp(.65,.3,.1,"Figure in red","The tall sailor or companion in a red cloak stands at the helm. His strong colour and upright pose balance the rush of the vision."),
sp(.85,.65,.13,"Curving design","Hull, sails and sea are flattened into sweeping ornamental rhythms, a language close to Art Nouveau and suited to a panel seen from far below.")])

A('Q4389943','fr:Première Neige (Polenov)',"""An early fall of snow lies over the banks of a winding river, while bushes still hold their autumn colour and a slender tree rises into a slate sky.
Polenov made the sketch for this view in 1890 at the village of Bekhovo, above the Oka river in the Tula region, when snow arrived unexpectedly in September, and finished the painting in 1891. He had settled on this stretch of the river and painted it many times. The meeting of two seasons gives him a delicate scheme of white, ochre and blue. The canvas is in the Tretyakov Gallery.""",[
sp(.25,.45,.14,"The Oka","The dark ribbon of water curves away into the distance. The river was the artist's favourite motif, and his estate stood close by. Its cold surface answers the colour of the clouds."),
sp(.73,.3,.16,"Solitary tree","The thin bare tree is the one tall accent in a horizontal view. It marks the edge of the slope and measures the height of the sky. Its branches stand out clearly against the grey."),
sp(.3,.66,.18,"Autumn bushes","Yellow and brown foliage still shows through the snow, evidence that winter has come before autumn was over. The warm tones are all the richer against white and slate."),
sp(.75,.77,.17,"New snow","The thin white cover leaves grass and stems poking through. Its broken surface is painted with quick touches and soft blue shadows. The first fall is light and unlikely to last.")])

A('Q18408214','fr:Automne doré (Polenov)',"""Yellow birches and russet woods line the broad bend of a river under a soft September sky. A path runs across the meadow and a small church shows on the far height.
Polenov painted the view in 1893, three years after settling at his country estate on the Oka, later named Polenovo. It shows the river from the side of the hill. He designed his house there as a place for art and opened its collections to local people, and it survives as a museum, which holds this canvas. The picture is one of the most cherished images of the Russian autumn.""",[
sp(.32,.62,.17,"Golden birches","The young trees are painted as flickering columns of yellow. They give the picture its title and its warmth. Their leaves are touched in with small, separate dabs."),
sp(.48,.35,.16,"River bend","The pale water sweeps back into the distance, reflecting the sky. It opens the space and connects near hillside to far shore. Its gentle curve sets the calm mood of the whole view."),
sp(.9,.19,.08,"Distant church","A tiny white building crowns the ridge. Such a marker was a familiar feature of the countryside and adds a human presence to an empty view."),
sp(.7,.87,.12,"Meadow path","A faint track crosses the grass toward the trees, offering the viewer a way into the scene and suggesting daily walks along the bank.")])

A('Q4074575','ru:Бабушкин сад',"""An old woman in black walks arm in arm with a young woman in pink through an overgrown garden, before a faded wooden mansion with a columned porch.
Polenov painted the picture in 1878, soon after moving from Saint Petersburg to Moscow, where he rented rooms in the old centre. It was shown at the seventh exhibition of the Wanderers in 1879, and in 1892 Sergei Tretyakov, one of the founders of the gallery, presented it to the Tretyakov collection. The scene gently sets old age beside youth and a vanishing way of gentry life beside fresh summer growth.""",[
sp(.3,.64,.12,"Two generations","The bent figure leans on the upright one. Their dark and pale dresses state the contrast of past and future without any need for drama."),
sp(.52,.28,.18,"Old mansion","Peeling columns and weathered boards show a house past its prime. Wooden manor houses with classical porches were typical of old Moscow. Flowers in the grass add small notes of colour."),
sp(.73,.55,.2,"Untrimmed garden","Shrubs and weeds grow freely around the path. Their vigour is painted with the fresh colour Polenov developed from working in the open air."),
sp(.45,.9,.14,"Sandy path","The bright walk leads from the porch toward the viewer, carrying the slow pair forward out of the shade of the house. The viewer stands as if waiting for them to arrive.")])

A('Q4518724','ro:Marea Neagră (pictură de Aivazovski)',"""Ranks of dark waves roll toward the viewer across the Black Sea under a heavy, brightening sky. There is no shore, and barely a sign of human life.
Aivazovsky, born to an Armenian family in Feodosia, painted the canvas in 1881. It is also known by a title that says a storm is beginning to break. He produced more than six thousand works, most of them of the sea, usually painting from memory in his studio. This picture is admired for its restraint: without wrecks or heroes, the motion of water and air is enough to convey the coming weather.""",[
sp(.45,.83,.2,"Gathering waves","Each crest is shaped and lit differently, yet all follow one steady pulse. The painter had watched this water since childhood. Their rhythm was what made the picture famous."),
sp(.5,.22,.25,"Charged sky","Low cloud lies above a band of pale light. The calm upper air and restless sea below create the sense that something is about to happen. Light breaks through in one broad zone."),
sp(.53,.51,.09,"Far horizon","A faint speck of sail or smoke is the only hint of a vessel. Its smallness makes the expanse of water feel immense. It gives the eye a single point of rest."),
sp(.13,.65,.13,"Deep colour","Dark greens and greys replace the glowing effects for which the artist was famous. The sober range gives the sea weight and depth. The palette suits a cold day.")])

A('Q4387907','fr:Arc-en-ciel (Aïvazovski)',"""Survivors crowd a small boat in a raging sea as their ship founders behind them. Spray fills the air, and the faint arc of a rainbow appears in the murk.
Aivazovsky painted the picture in 1873. Critics had accused him of repeating himself, and this work, so delicate in its pearly colour, has been read as his reply. For more than sixty years his seascapes held a leading place in Russian painting. Here the violent subject is treated with unusual lightness: water, mist and sky merge, and the rainbow hints that the men in the boat may yet be saved.""",[
sp(.47,.79,.13,"Crowded boat","The rowers and passengers are packed together, some gesturing toward the light. They give the viewer a point of human sympathy amid the spray."),
sp(.68,.47,.16,"Foundering ship","The vessel tilts with its masts askew, half hidden by the storm. Aivazovsky returns to shipwreck often, but here keeps it ghostly and pale. Their fate is still in doubt."),
sp(.25,.3,.2,"The rainbow","The bands of colour are so faint that they seem part of the mist. An old sign of hope, the bow changes the meaning of the scene."),
sp(.18,.82,.16,"Foaming water","Thin glazes and whipped white paint make the surf translucent. This skill in rendering light through water was his special gift. He was said to paint such effects with great speed.")])

A('Q7234368','ru:Лунная ночь на Босфоре',"""Moonlight silvers the Bosphorus at Istanbul. A mosque with slender minarets stands by the water, ships lie at anchor and people stroll along the quay.
Aivazovsky painted the view in 1894, during the last decades of his life, which he spent in his house at Feodosia, where he had his studio. He had visited the Ottoman capital several times and knew it well, and worked from memory. The picture was first shown in Saint Petersburg in 1896 under the title On the Bosphorus. Its narrow range of colour makes the single disc of the moon all the more telling.""",[
sp(.56,.38,.07,"The full moon","The pale disc is the source of the light that unifies the whole scene. The painter was celebrated for nocturnes that seemed to glow from within."),
sp(.3,.45,.2,"Mosque and minarets","The dark silhouette by the shore recalls the mosque at Ortaköy. Its tall towers break the horizon and identify the city. Their reflections shimmer below."),
sp(.56,.68,.14,"Path of light","Broken reflections lie across the strait in small bright strokes, leading the eye from the quay toward the farther shore. Ships ride dark at either side of the gleam."),
sp(.3,.86,.16,"People on the quay","Small dark figures walk and linger by the water. They give the grand view the air of an ordinary evening in the city. Such nocturnes were among his most sought-after works.")])

A('Q4384735','ru:Пушкин на берегу Чёрного моря',"""The poet Pushkin reclines on a dark rock above breaking surf, looking out to sea beneath a glowing evening sky and a thin moon.
Aivazovsky met Pushkin at an exhibition in Saint Petersburg in 1836, when he was still a young student. He revered the poet, and after that meeting returned to him as a source of inspiration, devoting a series of works to him around 1880. This large canvas of 1887 imagines Pushkin during his southern exile beside the sea that entered his verse. It is in the art museum of Mykolaiv in Ukraine.""",[
sp(.7,.5,.09,"The poet","Small against the coast, Pushkin lies propped on the rock in contemplation. The sea, not the man, fills most of the canvas. His face is turned toward the horizon."),
sp(.3,.72,.2,"Breaking surf","Waves curl and foam against the stones. The restless water stands for the freedom that the poet associated with the sea. Spray flies up where the water strikes the rock."),
sp(.25,.2,.2,"Evening sky","Warm orange melts into cool grey, with the slender crescent above. The painter's command of such transitions was much admired. The hour is one of pause between day and night."),
sp(.83,.3,.16,"Coastal cliffs","The long flat-topped headland fades into haze. It gives the imagined moment a real southern setting that the artist knew from home. Its steep face still catches the last of the light.")])

A('Q16699900','fr:La Descente de Noé du mont Ararat',"""Noah leads his family and a long line of animals away from Mount Ararat across the still, drying earth after the Flood, in a pale pearly light.
Aivazovsky, who came from an Armenian family, painted this biblical subject in the late 1880s. Ararat holds a central place in Armenian identity, and the painter shows its twin peaks hazy and serene behind the procession. The work was first exhibited abroad in Paris. Unlike his storms, it is quiet and luminous, with water lying in calm sheets. It belongs to the National Gallery of Armenia in Yerevan.""",[
sp(.64,.35,.2,"Mount Ararat","The great cone rises softly out of the mist. Tradition holds that the Ark came to rest on these heights when the waters fell."),
sp(.57,.79,.1,"Noah","The old patriarch walks ahead with his staff, leading the way into the cleared world. Family members follow close behind. His staff and white beard mark him out."),
sp(.4,.68,.13,"Line of animals","The creatures saved in the Ark stream back along the wet ground, growing smaller until they blur into a single ribbon. They move in pairs and groups toward the open plain."),
sp(.2,.72,.17,"Retreating water","Thin pools reflect the sky and show that the flood has only lately withdrawn. Their calm suggests a new beginning. The air itself seems washed clean.")])

A('Q16698908','ru:Смотр Черноморского флота в 1849 году',"""A long line of warships under full sail passes in review, while officers watch from the deck of a steamer in the near corner.
Aivazovsky painted the scene in 1886, recalling a review held off Sevastopol in 1849. The line is led by the Twelve Apostles, a ship of 120 guns, followed by the Rostislav, Sviatoslav and Yagudiil, each of 84. Emperor Nicholas I takes the salute aboard the steam frigate Vladimir. By the time of painting, the days of such sailing fleets were over, and the canvas has the air of a tribute to a lost age.""",[
sp(.28,.35,.19,"Flagship","The Twelve Apostles leads the column with its towering spread of canvas. The painter renders the sails as bright shapes against the sky. It heads the column nearest the viewer."),
sp(.6,.45,.17,"Line of battle","Ship follows ship at even intervals until they dwindle to the horizon. The regular spacing displays the discipline on show at a review. It is a picture of order as much as of the sea."),
sp(.92,.8,.1,"Officers watching","The dark group on the steamer's deck includes the emperor. Their vantage point is also the viewer's, looking along the whole fleet. Their uniforms are dark against the bright water."),
sp(.45,.88,.18,"Glittering sea","A broad track of light runs across the swell and sets off the dark hulls, adding splendour to the formal occasion. Their number suggests a solemn occasion.")])

A('Q18683417','fr:Femme de marchand prenant le thé',"""A young merchant's wife in a low-necked gown sips tea from a saucer on a balcony, with a samovar, watermelon and pastries before her and a cat rubbing at her shoulder.
Kustodiev painted the picture in 1918, in the hungry years after the Revolution, as an affectionate fantasy of provincial abundance that had vanished. He chose a model, not a real merchant's wife: Galina Aderkas. By then an illness had confined him to a wheelchair, yet his colour was never brighter. The canvas is one of the best-loved images in the Russian Museum.""",[
sp(.5,.4,.14,"Tea from a saucer","Cooling tea in a saucer was a familiar custom among merchant families. The raised little finger adds a touch of would-be refinement. The samovar beside her keeps the pot supplied."),
sp(.12,.38,.13,"Samovar","The gleaming urn that keeps water hot is the centre of Russian tea drinking and a sign of a comfortable home. Its polished body catches reflections from the whole table."),
sp(.83,.38,.12,"The cat","The plump striped cat arches against its mistress, sharing her well-fed contentment and echoing her soft curves. Cats were a favourite motif in his pictures of merchant women."),
sp(.35,.85,.18,"Fruit and bread","Split watermelon, apples, grapes and baked goods crowd the white cloth. Painted in a time of shortage, the spread is a dream of plenty.")])

A('Q18683418','fr:Maslenitsa (Koustodiev)',"""A sleigh races across snowy slopes above a town of towers and domes, under a sky streaked with pink, green and gold.
The subject is Maslenitsa, the week of festivities before Lent that marks the approaching end of the long Russian winter, with sleigh rides, fairs and pancakes. Kustodiev returned to it several times, reconstructing from memory and imagination the holidays of old provincial Russia. He saw in popular celebrations an expression of the creative energy of the people. The bright, patterned colour owes something to folk prints and painted toys.""",[
sp(.38,.68,.14,"The sleigh","The dashing horse and crowded sledge cut across the snow. Fast rides were among the chief pleasures of the holiday week. Its harness and painted bow are part of the holiday display."),
sp(.57,.35,.22,"Festive sky","Bands of unlikely colour glow over the town. The sky is as decorative as the scene below and sets a mood of celebration. Snow below takes up the same violet and pink reflections."),
sp(.4,.47,.14,"Town churches","Domes and bell towers rise among snow-covered roofs, an idealised picture of a provincial town rather than a portrait of one place. The panorama is seen from a height, as in folk pictures."),
sp(.83,.28,.2,"Frosted trees","Tall bare birches and rimed branches form a lacy screen. Their fine tracery contrasts with the broad curves of the drifts. Winter here is a time of beauty rather than hardship.")])

A('Q29458467','fr:Le Bolchevik',"""A giant figure strides through a snowbound city carrying an immense red banner, while crowds surge through the streets around his boots.
Kustodiev painted the picture in 1920, three years after the Revolution. It was his attempt to grasp the causes and force of the upheaval he had lived through, seen from the room to which illness largely confined him. The man towers over houses and churches and seems to march toward a promised future without looking down. The image can be read as triumphant or as threatening, and that ambiguity has kept it alive.""",[
sp(.43,.3,.15,"The giant","The stern marcher is many times the height of the buildings. He embodies a force rather than a particular person. His dark coat and cap are those of a working man."),
sp(.77,.26,.18,"Red banner","The flag billows over the rooftops like a river. Its vivid sweep links the striding figure to the whole city. Red was the colour of the revolution, seen everywhere in those years."),
sp(.62,.7,.18,"The crowd","Thousands of tiny dark figures fill the streets, some armed. Seen together they move like a single current. Buildings and snow frame the surge on either side."),
sp(.1,.55,.13,"Church dome","The star-studded dome stands for the old order. The giant is about to step past it, barely noticing. Its bright paint and snow recall the artist's earlier festive towns.")])

A('Q4205253','fr:Midi italien',"""A young woman raises her face and hand to a heavy bunch of grapes, lit by warm southern sun filtering through the vine leaves.
Bryullov reached Italy in 1821 and began to paint scenes of everyday life there alongside historical and religious subjects. After the success of Italian Morning, he painted this companion on the theme of midday in 1827. It shows a model with a fuller, more ordinary figure than academic taste preferred, which drew criticism in Saint Petersburg, where some felt the ideal of beauty had been neglected. The picture is in the Russian Museum.""",[
sp(.52,.14,.16,"Cluster of grapes","The translucent fruit catches the light and draws the eye up. Harvest suits the hour of the day and the fullness of summer. Its leaves form a green canopy overhead."),
sp(.6,.4,.16,"Sunlit face","Warm reflected light models the upturned features. Bryullov was especially interested in the effect of strong sun seen through foliage. Her parted lips suggest pleasure in the moment."),
sp(.55,.74,.19,"White blouse","The loose sleeves and bodice are painted with fluent strokes, their brightness set against the deep greens around them. A red skirt adds a warm counterpoint below."),
sp(.18,.86,.14,"Basket","The woven basket waits for the cut fruit and places the scene in the middle of work rather than in an allegory. It is a plain country object, painted with care.")])

A('Q4205261','fr:Matin italien',"""A young woman bends over a fountain in a shaded garden and gathers water in her cupped hands to wash, while the early sun lights her from behind.
Bryullov painted the picture in 1823, soon after arriving in Italy. The handling of light was its great novelty. He explained that he had lit the model from the sun so that the face and chest lie in shadow, brightened again by reflections from the water. The work made a strong impression on his contemporaries in Saint Petersburg for its freshness. It is now in the Kunsthalle in Kiel.""",[
sp(.6,.35,.14,"Reflected light","The face is turned from the sun yet glows softly, lit from below. Catching this second-hand light was a demanding problem for a young painter."),
sp(.7,.76,.13,"Cupped hands","Water held in the palms shines where the light strikes it. The simple gesture gives the picture its sense of a passing moment. The action is quiet and entirely absorbed."),
sp(.86,.77,.12,"Fountain","The stone spout and basin, grown with moss, supply both the water and the cool setting of the morning. Its cold stone contrasts with warm skin."),
sp(.3,.12,.18,"Dark foliage","The deep shade behind the figure makes the rim of sunlight on hair and shoulder stand out sharply. Glints among the leaves suggest a bright day beyond.")])

A('Q4089068','fr:Riche chasseur kirghize avec un faucon',"""A hunter in a richly patterned robe raises a falcon on his gloved hand inside a felt tent, its lattice wall behind him.
Vereshchagin painted the picture in 1871. The model was his friend Baitik Kanaev, a prominent figure among the nomads of Turkestan, whom he had met in 1867 and who was among the representatives of the region invited to Saint Petersburg to be received by Alexander II. The artist had travelled in Central Asia and recorded its dress and customs with a documentary eye. The canvas is in the Tretyakov Gallery.""",[
sp(.45,.1,.14,"The falcon","The bird spreads its wings on the raised hand. Hunting with birds of prey was a prized skill and a mark of standing on the steppe. The hunter's eyes follow it closely."),
sp(.5,.45,.18,"Striped robe","Bold stripes and ornament are set down exactly. Such robes were valuable garments, often given as tokens of honour. Its colours rise against the plain felt and wood."),
sp(.48,.72,.17,"Embroidered trousers","The wide decorated leather or cloth trousers suit a life on horseback. Their warm ochre glows against the dim interior. A broad sash gathers the layers at the waist."),
sp(.83,.55,.14,"Tent lattice","The crossed wooden frame belongs to a yurt, a dwelling that could be taken down and moved with the herds. Felt coverings were stretched over it against heat and cold.")])

A('Q4424346','fr:Blessé mortellement',"""A soldier in a white tunic runs forward clutching his side, his rifle dropped behind him on the dusty ground beneath a pale wall.
Vereshchagin painted the picture in 1873 as part of his Turkestan series. He had gone to Central Asia in 1867 and served there under the governor general, seeing combat for himself, and many of his canvases record the horror of the battlefield. Here he shows the instant after a fatal shot, when the man is still moving. There is no glory and no enemy in view, only the suffering of one person.""",[
sp(.5,.45,.17,"Clutching the wound","Both hands press against the body and the head is bowed. The running figure has not yet fallen, which makes the moment hard to look at. His face is hidden, so he could be anyone."),
sp(.25,.92,.12,"Dropped rifle","The abandoned weapon on the ground shows that the soldier's part in the fight is over. It lies where it fell as he ran on."),
sp(.75,.7,.13,"Fallen comrade","A second body lies farther off, small in the glare. It shows that this is not an isolated loss. The white uniform blends into the pale ground."),
sp(.3,.19,.19,"Sunlit wall","The crenellated mud wall of a fortress stands in haze. The harsh, bright light of Central Asia leaves no shelter or shadow. Smoke and dust soften everything beyond the foremost figure.")])

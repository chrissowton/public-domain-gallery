import urllib.parse
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def A(i,wiki,about,spots):
    src=[["Wikidata: "+i,"https://www.wikidata.org/wiki/"+i]]
    if wiki:
        l,t=wiki.split(':',1); src.append(["Wikipedia (%s): %s"%(l,t),"https://%s.wikipedia.org/wiki/%s"%(l,urllib.parse.quote(t.replace(' ','_')))])
    N[i]=dict(src=src,about=about,spots=spots)

A('Q2646680','en:The Stoning of Saint Stephen (Rembrandt)',"""A young deacon in richly coloured vestments kneels and looks upward while a crowd closes around him with heavy stones raised in their hands.
This is the first signed painting by Rembrandt, made in 1625 when he was nineteen. The story comes from the Acts of the Apostles, where Stephen becomes the first Christian martyr. The strong contrast of a dark foreground against a bright distance already shows the young painter's feeling for drama. The panel is in the Museum of Fine Arts in Lyon. The colours are bright and lively.""",[
sp(.71,.62,.13,"Saint Stephen","On his knees in a red and white robe, he lifts his face and opens one hand towards the sky, accepting death while he prays for his attackers. His pale face stands out clearly among the attackers."),
sp(.68,.3,.13,"Raised stone","A man with arms high above his head is about to bring down a large rock. His stretched body forms the most violent line in the picture. His companions bend and twist around him with more stones."),
sp(.15,.3,.2,"Mounted figure","A horseman wrapped in deep shadow fills one side. His dark bulk acts as a screen that makes the lit group behind seem brighter. The horse's head is turned towards the scene."),
sp(.52,.16,.14,"Seated onlookers","Higher up, turbaned men watch and discuss. The Bible says that the young Saul, later the apostle Paul, approved of the killing. Their calm contrasts with the fury of the crowd below."),
sp(.78,.12,.14,"City of Jerusalem","Towers and domes rise in the hazy distance, an imagined skyline that places the event just outside the walls. The sky behind them is pale and cloudy.")])

A('Q3119110','en:Orphan Girl at the Cemetery',"""A young woman in a loose white blouse turns her head sharply and gazes upward, with wet eyes and parted lips, against an evening sky.
Eugène Delacroix painted this around 1823 or 1824. It is generally believed to be a study made while he prepared his large picture of the massacre at Chios, yet it is admired as a work in its own right for its immediacy and feeling. Behind the sitter a few grave markers establish the setting. It is in the Louvre. The handling is free and vivid.""",[
sp(.6,.32,.17,"Upturned gaze","Her eye, bright and brimming, looks towards something outside the frame. Grief, fear and appeal mix in the expression without any explanation. Her brows are slightly raised and her nose is flushed."),
sp(.45,.18,.17,"Dark hair","The hair is gathered loosely at the back with strands escaping, painted with quick strokes that set off the warm skin of her face and neck. A comb or knot holds part of it in place."),
sp(.62,.57,.17,"Slipping blouse","The white cloth falls from one shoulder. It is brushed broadly in cool and warm tones and catches most of the light. Its loose folds are painted with quick, confident strokes."),
sp(.35,.83,.15,"Resting hand","One hand lies limp on her lap. Its stillness contrasts with the tense twist of the neck above and suggests exhaustion. The fingers are slightly curled against the grey cloth."),
sp(.07,.9,.1,"Graves","Small crosses can be made out low in the distance. They tell us where she is and why she is weeping. The bare ground around them adds to the loneliness.")])

A('Q3784247','en:La Bella (Titian)',"""A woman in a sumptuous blue and plum dress with slashed sleeves stands against a dark ground and looks calmly out, one hand at her waist.
Titian painted this around 1536; a letter of that year speaks of a portrait of a woman in a blue dress, apparently for the duke of Urbino. Her name is unknown, and she answers closely to the ideals of beauty of the time. The canvas is in the Palazzo Pitti in Florence. The plain background throws the whole figure forward with great clarity.""",[
sp(.51,.27,.12,"Her face","Smooth, evenly lit features and auburn braids wound round the head give an ideal of composed beauty, with just enough individuality to seem a real person. Her cheeks are faintly pink against the pale skin."),
sp(.46,.5,.11,"Gold chain","A long chain falls from the neck and draws the eye down the bodice. The goldsmith's work is rendered with small, bright touches. A second, shorter string of gold hangs around her neck."),
sp(.2,.73,.17,"Slashed sleeves","Plum coloured velvet is cut to show white linen pulled through in puffs, a showy fashion that let the painter contrast textures. Small ornaments fasten the openings along the arm."),
sp(.5,.85,.18,"Blue gown","The deep blue dress with gold embroidery was evidently what struck contemporaries. It has a rich, soft depth of colour. It is cut low and square above a white chemise."),
sp(.82,.62,.11,"Marten fur","A dangling fur hangs by her hand, a fashionable and costly accessory that signals wealth and refinement. Her other arm hangs relaxed beside her.")])

A('Q94006','en:Saint Praxedis (painting)',"""A kneeling woman in a red dress squeezes a sponge into an ornate vessel, her head bowed in quiet concentration.
This picture, dated 1655, follows closely a composition by the Florentine painter Felice Ficherelli. Its attribution to the young Vermeer has been questioned, although technical study announced in 2014 supported it. Praxedis was an early Roman saint who was said to gather the blood of martyrs. It is in the National Museum of Western Art in Tokyo. The colours are strong, clear and solemn. The mood is still.""",[
sp(.5,.18,.15,"Bowed head","Her eyes are lowered to her task and her mouth is still. The calm of the face turns a grim duty into an act of devotion. A wreath of loose brown hair frames her cheeks."),
sp(.48,.55,.13,"Hands and sponge","She wrings the sponge while holding a small crucifix, so that the blood of the martyr is linked to the sacrifice of Christ. The white sleeves are turned back from her wrists."),
sp(.32,.86,.14,"Vessel","A dark jar with gilded handles receives what flows from the sponge. Its polished surface is painted with glints of light. It stands on the stone floor beside her knees."),
sp(.17,.73,.12,"Fallen martyr","In the shadow behind her lies the body of the person whose blood she gathers, with the head shown apart, easily overlooked. The violent cause of death is shown quietly."),
sp(.45,.65,.22,"Red dress","A broad mass of crimson fills the centre of the canvas and stands out against the blue sky and grey stone. Its folds are broad and heavy where she kneels.")])

A('Q797902','en:La Scapigliata',"""A woman's head tilts downward with lowered eyes and the hint of a smile, while loose strands of hair drift around the delicately modelled face.
This small unfinished panel, painted in oil, umber and white lead on poplar, is generally given to Leonardo da Vinci and dated to the early sixteenth century, though some experts assign it to a pupil. Its name means the dishevelled one. Face and hair are left at very different stages. It is in the National Gallery of Parma. It is widely admired for its delicacy.""",[
sp(.48,.42,.2,"Lowered eyes","The heavy lids and inward glance give a mood of gentle withdrawal. Soft gradations of light model the face without any hard outline. Nothing in her look acknowledges a viewer."),
sp(.47,.62,.12,"Mouth","The lips curve very slightly. As in other works connected with the artist, the expression seems to change as one looks at it. The chin and lips are shaped with delicate shadow."),
sp(.8,.3,.17,"Loose hair","Curling locks are sketched with a few free brush lines on the bare ground, so that they seem stirred by a breath of air. No other part of the work is so free."),
sp(.4,.22,.18,"Brow and crown","The forehead is highly finished, while the hair above it is only indicated. The contrast shows how the image was built up. The parting of the hair is lightly marked."),
sp(.45,.88,.2,"Unpainted panel","Below the chin the warm tone of the preparation is left almost bare, and the neck and shoulders are barely suggested. The bare wood gives the whole image its warm colour.")])

A('Q1627187','en:Aha Oe Feii?',"""Two nude women rest on pink sand beside the sea, one sitting with her knees drawn up and the other lying on her back behind.
Paul Gauguin painted this in Tahiti in 1892. He wrote of two sisters lying on the shore after bathing and talking about love, when one of them asked the other whether she was jealous; the Tahitian words of the title are written in the corner. The flat, strong colours owe nothing to strict observation. The canvas is in the Pushkin Museum in Moscow.""",[
sp(.5,.45,.2,"Seated sister","She sits in profile with a wreath of white flowers in her hair. Her solid, simplified form is the anchor of the whole design. Her gaze is lowered and her shoulders catch the light."),
sp(.75,.3,.16,"Reclining sister","Lying with arms raised behind her head, she is turned the other way, so that the two bodies interlock in the composition. Her face is turned away into deep orange shadow."),
sp(.2,.6,.22,"Pink sand","The beach is painted a flat, unreal pink that pushes the figures forward and sets up bold contrasts with greens and oranges. A red cloth lies on the ground in front of them."),
sp(.17,.2,.2,"Reflections in water","Dark, irregular patches swirl in the upper part like a decorative pattern, close to abstraction yet suggesting water and foliage. Orange, black and blue shapes break up its surface."),
sp(.13,.93,.11,"Title","The question in Tahitian is lettered on the picture itself, inviting the viewer to imagine the conversation between the two. The letters are small and painted in a dark colour.")])

A('Q1652981','en:Tarquin and Lucretia (Titian)',"""A man with a raised dagger forces himself upon a woman who has been surprised in bed and who lifts her hand to ward him off.
Titian completed this in 1571, when he was in his eighties, for Philip the Second of Spain. The story comes from Roman history: the king's son Tarquin violated Lucretia, who later took her own life, and the outrage led to the overthrow of the monarchy. The painting is signed and is in the Fitzwilliam Museum in Cambridge. It is a violent and troubling scene.""",[
sp(.45,.25,.14,"Tarquin","His face set and his knee thrust onto the bed, he looms over her. The painter gives the attack a frightening sense of speed and force. A dark curtain hangs behind his raised arm."),
sp(.77,.37,.12,"Lucretia's face","Tears and open eyes show terror as she looks up at him. The picture places the viewer's sympathy wholly with her. A pearl hangs from her ear as she twists away."),
sp(.18,.13,.1,"The dagger","Held high in his fist, the blade is the threat by which, according to the story, he overcame her resistance. His whole arm is drawn back high above her head."),
sp(.25,.65,.17,"Red breeches","The brilliant crimson of his clothing burns against the white linen, and carries the violence of the action into the colour. His orange stocking presses against the edge of the bed."),
sp(.8,.75,.2,"White bed","Rumpled sheets and pillows are painted with loose, thick strokes, evidence of the freedom of the artist's late handling. The soft bedding contrasts with the struggle upon it.")])

A('Q2619037','en:Portrait of Madame Récamier (David)',"""A young woman in a plain white gown reclines on a couch and turns her head to look at us, in a bare and spacious room.
Jacques-Louis David began this in 1800. The sitter, Juliette Récamier, was a celebrated Paris hostess, and she is shown at the height of the new antique fashion, with short curled hair and bare feet. The painting was never finished. Its spare elegance made it one of the defining images of the neoclassical style. It is in the Louvre. The colour is quiet and restrained.""",[
sp(.3,.27,.1,"Her glance","She looks over her shoulder with composure and a certain reserve. The distance between sitter and viewer is part of the portrait's effect. Her dark curls are tied with a narrow black band."),
sp(.5,.55,.22,"White gown","The simple high waisted dress falls to the floor in long folds, imitating the drapery of ancient statues. The pale fabric stands out against the dull floor and wall."),
sp(.77,.55,.15,"Couch","A sofa with curving ends and bronze fittings follows Roman models, a style that shaped furniture of the period. A round cushion supports her arm at one end."),
sp(.08,.3,.14,"Tall lamp","A slender antique style stand rises at the side, the only vertical accent against the long horizontal of the figure. A small bowl or burner sits at its top."),
sp(.75,.15,.22,"Unfinished wall","The background is left as a mottled, open field of brushwork, which now seems strikingly modern in its emptiness. The floor below is equally plain and quiet.")])

A('Q2479220','en:Judith at the Banquet of Holofernes',"""A richly dressed woman sits at a table with a hand on her breast while a young servant offers her a cup in the form of a shell.
Rembrandt signed this and dated it 1634. Who she is was long uncertain: she has been called Artemisia, drinking her husband's ashes, and Sophonisba, receiving poison, and is now presented as Judith. The sumptuous costume and the fall of light from one side show the painter's Amsterdam manner. It is in the Prado. The colours glow softly against the darkness.""",[
sp(.55,.25,.13,"Her face","Pale and full, framed by loose golden hair and pearls, she looks ahead with a thoughtful rather than a triumphant air. A jewelled ornament sits at the crown of her head."),
sp(.56,.48,.14,"Fur and satin","An ermine collar and a pale satin gown shimmer in thick, lively paint, the chief display of the painter's skill. The fabric spreads wide around her seated body."),
sp(.3,.75,.14,"Shell cup","The servant presents a polished nautilus vessel, a precious kind of object that collectors of the time prized. A clear glass stands on the patterned cloth nearby."),
sp(.07,.68,.11,"Young servant","Seen from behind in shadow, the girl gives depth to the scene and leads our eye up to her mistress. Her dark dress almost merges with the background."),
sp(.2,.38,.13,"Old woman","Barely visible in the darkness, a second figure waits. She is easy to miss until the eye adjusts. The darkness around her gives the scene a secret air.")])

A('Q3751961','en:The Wounded Man (Courbet)',"""A man with dark hair and beard lies back against a tree with closed eyes, a red stain on his white shirt and a sword beside him.
Gustave Courbet painted himself as this wounded hero, working on the canvas at intervals between about 1844 and 1854. A woman originally leaned on his shoulder; before May 1854 he painted her out and added the sword and wound, turning a scene of love into one of loss. It is in the Musée d'Orsay. The mood is quiet, dark and intensely personal.""",[
sp(.45,.22,.14,"The face","With head thrown back and lips parted, the painter gives himself a romantic pallor. It is hard to say whether he sleeps or is dying. His dark hair spills against the rough bark."),
sp(.5,.55,.14,"The wound","A small patch of red on the white shirt is the only sign of violence, placed close to the heart. The white collar lies open around his neck."),
sp(.16,.45,.13,"Sword","The hilt rests against the trunk, added when the artist reworked the picture, and suggests that a duel has taken place. A thin gleam of light picks out the metal."),
sp(.68,.75,.13,"Hand","His hand grips the dark cloak that covers him, one of the few signs that life and feeling remain. The fingers are strong and carefully painted."),
sp(.85,.25,.22,"Dark wood","Foliage and a strip of evening sky close around him, in deep tones that owe something to older Spanish and Venetian painting. The painter's signature appears in red at the lower corner.")])

A('Q3203447','en:The Deer Hunt - The Kill',"""A stag lies brought down in the snow, surrounded by baying hounds, while one hunter cracks a long whip and another sits on a rearing white horse.
Gustave Courbet, himself a keen hunter, painted this enormous canvas in the winter of 1866 and 1867. It is more than five metres wide, a size once reserved for history painting, and gives a country pursuit that grandeur. It is now in the museum of fine arts at Besançon. The result is large, cold and full of noise and movement.""",[
sp(.4,.68,.17,"The fallen stag","Head thrown back and legs folded, the exhausted animal is the centre of the drama and draws every hound towards it. Dark blood stains the trampled snow beneath the body."),
sp(.7,.45,.14,"Whipper in","A man in a dark coat swings the whip in a great loop to hold back the pack until the hunt is formally ended. His horse is nowhere near, for he stands on foot."),
sp(.86,.45,.15,"Rider","Seated on a pale horse that shies and tosses its head, the second huntsman watches from the edge of the group. His mount's mane and tail are brushed with free strokes."),
sp(.45,.88,.22,"Hounds","A crowd of spotted dogs barks, sniffs and presses in, each painted in a different attitude across the foreground. Their white and tan coats stand out against the snow."),
sp(.22,.25,.2,"Winter wood","Frosted trees and a cold blue sky set a sharp, silent landscape against the noise of the kill. A thin line of hills closes the distance.")])

A('Q3940915','sv:Romulus och Remus (målning)',"""A she wolf lies beside a stream while two infants play and feed at her side, watched by a river god, a nymph and a shepherd.
Peter Paul Rubens painted this around 1612 to 1616, a few years after his long stay in Italy. It shows the legendary founders of Rome, abandoned on the banks of the Tiber and saved by the wolf. The poses recall ancient sculpture that the artist had studied there. It is in the Capitoline Museums in Rome. The colour is warm and the paint lively.""",[
sp(.4,.65,.16,"The she wolf","She turns her head protectively and lets the children come close. Her rough coat is painted with great vigour against their pale skin. Her ribs and teats are clearly shown."),
sp(.65,.68,.16,"The twins","One drinks from the wolf while the other looks up and raises a hand. They are Romulus and Remus of Roman legend. Both are plump and pale in the soft light."),
sp(.17,.4,.17,"River god","A bearded old man reclines with an urn, the traditional personification of the Tiber on whose bank the story takes place. He holds his place among the reeds and roots."),
sp(.77,.27,.14,"Shepherd","A man comes through the trees and starts at the sight. In the legend a herdsman finds the boys and brings them up. His staff and hat mark him as a countryman."),
sp(.62,.42,.13,"Woodpecker","Birds flutter near the fig tree and bring food, a detail from the ancient accounts of how the infants survived. Their wings flash red and white against the leaves.")])

A('Q5526647','en:Gassed (painting)',"""A line of soldiers with bandaged eyes moves slowly forward, each holding on to the man in front, while others lie heaped on the ground around them.
John Singer Sargent completed this very large canvas in March 1919, after visiting the Western Front the year before as an official war artist. It shows the aftermath of a mustard gas attack, with the injured being led to a dressing station. It is one of the best known images of the First World War and belongs to the Imperial War Museum in London.""",[
sp(.42,.4,.16,"Blinded line","Hands on shoulders and packs, the men feel their way in single file. The frieze like procession has a solemn, ancient quality. A low yellow sky lies behind their helmeted heads."),
sp(.3,.38,.09,"The guide","An orderly turns to steady the leaders as one raises his foot high, unable to judge the step before him. He wears no bandage and can see the way ahead."),
sp(.2,.82,.18,"Men on the ground","Wounded soldiers lie tangled together, some with cloths over their eyes, one drinking from a water bottle. Their packs and helmets are piled in the same dull khaki."),
sp(.87,.5,.11,"Second file","Farther off another chain of injured men approaches, showing that the group in front is only part of the number. They move towards the same unseen station."),
sp(.79,.54,.06,"Low sun","A pale disc hangs low in the hazy yellow sky behind the second file of men, casting a dull, even light over the whole field.")])

A('Q325981','en:The Family Reunion (Bazille)',"""A well dressed family sits and stands on a shaded terrace under a great tree, most of them turning to look straight out at the viewer.
Frédéric Bazille painted this in 1867, showing his own relations at their summer home near Montpellier. It is the largest of his surviving pictures, more than two metres wide. The figures seem caught as if by a photographer, under the hard clear light of the south. It is in the Musée d'Orsay. The clear light and formal poses give the gathering an unusual stillness.""",[
sp(.18,.6,.17,"Women on the bench","A blue skirt spreads widely beside a dark gown. The older couple and their companion are painted with firm, sculptural clarity. Lace and dark ribbons trim the fuller gown."),
sp(.04,.35,.12,"The painter","The tall young man squeezed in at the edge is usually identified as Bazille himself, who added his own figure to the group. He stands very straight and looks directly out."),
sp(.48,.6,.16,"Table group","A woman in a pale striped dress turns in her chair beside the table, one of several who meet our gaze. A man in a pale suit leans back beside her."),
sp(.87,.55,.13,"Seated girls","Two young women in light summer dresses sit by the low wall, slightly apart, with the valley behind them. One rests her hands quietly in her lap."),
sp(.65,.88,.13,"Hat and flowers","A straw hat, a bouquet and a parasol lie on the gravel, a small still life in the foreground. They lie where the sunlight breaks through the leaves.")])

A('Q490312','en:Crucifixion (Tintoretto)',"""Christ hangs high on the cross against a glow of light, while across a vast field men haul up other crosses, dig, ride and gather round.
Tintoretto signed this immense painting in 1565 for the Scuola Grande di San Rocco, a Venetian brotherhood, where it fills the wall of a meeting room and is more than twelve metres wide. The crowd seems to revolve around the central figure. It is among the most dramatic treatments of the subject and remains where it was painted. Its energy is overwhelming.""",[
sp(.48,.18,.11,"Christ","Raised above everyone and seen against a pale halo, he bends his head towards the people below, the one still point in the turmoil. Rays of light spread around his head and arms."),
sp(.47,.8,.11,"The mourners","At the foot of the cross a tight knot of women and disciples collapses in grief, forming a solid base to the design. One woman has fallen back in a faint."),
sp(.3,.5,.13,"Raising a cross","Men strain with ropes to lift one of the thieves, whose cross is shown at a slant, still on its way up. A ladder and ropes show the labour involved."),
sp(.72,.55,.13,"The other thief","Another condemned man is being fastened to wood lying on the ground, so that the stages of execution are seen together. Tools and timber are scattered across the stony ground."),
sp(.12,.55,.14,"Horsemen","Riders and officials look on from the sides, their horses and banners helping to frame the wide space. Some turn to talk while others look up.")])

A('Q1022046','fr:Le Crépuscule (Bouguereau)',"""A nude woman wrapped loosely in a dark gauze veil descends through the air above the sea, under a thin crescent moon.
William Bouguereau painted this in 1882 and showed it at the Salon that year. It belongs to a series of four canvases he made around that time to stand for the phases of the day, a long tradition in decorative art. Here the figure personifies dusk. It now belongs to the National Museum of Fine Arts of Cuba. The colouring is soft and cool throughout.""",[
sp(.5,.19,.16,"Downcast head","With eyes closed and head resting towards one shoulder, she has the drowsy air suited to the end of the day. Her dark red hair is loosely bound."),
sp(.3,.15,.14,"Floating veil","Thin dark fabric billows above her and winds about her hips, like evening shadow beginning to cover the light. It loops over one raised hand and streams downward."),
sp(.12,.08,.1,"Crescent moon","A slender new moon curves in the upper corner and tells us that night is coming on. The sky around it is still pale and clear."),
sp(.5,.87,.18,"Sea","Her feet barely touch the darkening waves. Rocks and a low horizon are painted in soft mauve and grey. Small waves break gently around the rocks at the side."),
sp(.62,.5,.18,"Cool light","The pale flesh is modelled in pearly tones that reflect the fading sky, with the smooth finish typical of the painter. The dark veil makes the pale skin seem brighter.")])

A('Q1282978','en:Bonaparte at the Pont d\'Arcole',"""A young general with long hair strides forward holding a flag and a sword, looking back over his shoulder through the smoke of battle.
Antoine-Jean Gros painted this in 1796, soon after the fighting at Arcole in northern Italy that November, when Napoleon Bonaparte led his troops to storm a bridge. The painter shows him as a fearless leader, and the image helped to build his legend. In fact the assault was far less decisive. This canvas is in the Louvre. The dark palette heightens his pale face.""",[
sp(.53,.23,.14,"Backward look","Turning his head to urge on the men we do not see, he combines motion and calm command in a single glance. His long hair is blown about his serious face."),
sp(.2,.22,.18,"The flag","He grips the standard by its pole as the cloth swirls behind, the sign around which soldiers were expected to rally. Its pale folds catch the light above his shoulder."),
sp(.25,.72,.13,"Sabre","The drawn blade points downward in his other hand, ready for action though he is not striking anyone. The curved steel gleams against his dark uniform."),
sp(.62,.65,.14,"Sash","A tricolour belt with a heavy fringe and gold embroidery marks his rank and carries the colours of the republic. The high collar is stitched with the same gold."),
sp(.8,.45,.18,"Smoky ground","A murky mass of brown and green stands in for the battlefield, so that the figure stands out alone. A few faint shapes suggest distant buildings or trees.")])

A('Q1523506','en:Red Cavalry Riding',"""A tiny file of red horsemen gallops along the horizon beneath a deep blue sky, above a ground laid out in bands of colour.
Kazimir Malevich painted this around 1932, though he dated it to an earlier time on the canvas. It is regarded as his one venture into the official subject of the revolution's mounted army. The stripes of the earth keep something of the abstract language of Suprematism that he had founded. It is in the Russian Museum in Saint Petersburg. The effect is simple, bold and strangely quiet.""",[
sp(.45,.58,.12,"The riders","Small silhouettes in groups race from one side towards the other. Their identical shapes make them seem a single unstoppable force. Their tiny banners and horses are barely distinguished."),
sp(.5,.18,.3,"Great sky","The blue deepens towards the top and fills well over half the picture, dwarfing the horsemen below. No cloud or bird disturbs its smooth gradation."),
sp(.5,.75,.2,"Striped earth","Flat bands of green, red, white, blue and black stand for fields, yet read at once as pure geometry. The bands vary in width from thin lines to broad fields."),
sp(.5,.64,.2,"Horizon","A line of strong red and dark stripes marks where land meets air, the track along which the cavalry moves. The riders appear to float just above it."),
sp(.93,.95,.07,"Inscription","Small red lettering at the corner carries the artist's mark, and his dating places the work earlier than it was made. It is easy to overlook beside the broad stripes.")])

A('Q1762826','en:Contarini Madonna',"""The Virgin in a blue mantle holds the Child upright on a ledge in front of her, with a walled town and mountains behind.
Giovanni Bellini painted this in the later 1470s. His signature appears on a small label fixed to the parapet. The Child raises one hand in blessing while his mother's hands steady him, a tender, grave type that the painter developed in many versions. The panel takes its usual name from a former owner and is in the Accademia in Venice. The colour is clear and calm.""",[
sp(.45,.27,.14,"Mary","Her head tilts and her eyes look out with a pensive sadness, as if she already foresaw what lay ahead for her son. A thin halo circles her hooded head."),
sp(.2,.45,.1,"Blessing gesture","The Child lifts two fingers. Even as an infant he is presented with the authority of the Saviour. His other hand holds something close to his body."),
sp(.37,.63,.14,"Supporting hands","Mary's long fingers close gently round the small body, one of the most closely observed passages in the picture. Her hand is large and warmly modelled."),
sp(.5,.97,.1,"Signed label","A painted slip of paper on the ledge bears the artist's name in Latin capitals, a favourite device of his. The label is shown slightly curled and creased."),
sp(.13,.3,.14,"Town and hills","Towers, fields and blue ridges under a sky with clouds give a real and luminous setting to the holy pair. The landscape is painted in soft blues and browns.")])

A('Q1994442','en:Portrait of a Woman inspired by Lucretia',"""A woman in a splendid orange and green dress holds up a drawing and points to it, looking directly at us.
Lorenzo Lotto painted this around 1533. The drawing shows the Roman heroine Lucretia about to stab herself, and a note on the table quotes in Latin the saying that no unchaste woman should live by her example. The sitter evidently wished to be associated with that virtue; who she was is not certain. It is in the National Gallery, London. The broad format is unusual for a portrait.""",[
sp(.5,.25,.13,"Direct gaze","With her head crowned by an elaborate headdress and tilted slightly, she meets the viewer firmly, as though making a statement. Her brown eyes are steady and serious."),
sp(.82,.38,.13,"The drawing","The sheet shows Lucretia with a dagger. By holding it out the sitter declares the standard by which she wishes to be judged. The drawing is made in fine lines on white paper."),
sp(.82,.73,.12,"Latin note","A slip of paper on the red cloth spells out the moral, taken from the Roman historian Livy. A small sprig of flowers lies close by."),
sp(.3,.55,.2,"Striped dress","Broad bands of orange and dark green with full sleeves fill much of the canvas with rich colour. The fabric shines where the light falls upon it."),
sp(.47,.55,.1,"Pendant","A jewelled ornament hangs from chains on her chest, a sign of wealth and perhaps a gift on her marriage. She holds the chain lightly with her fingers.")])

A('Q3038406','en:Doña Juana la Loca (Pradilla)',"""A woman in black stands by a coffin on a windswept plain, staring at it, while attendants huddle round smoking fires.
Francisco Pradilla painted this in Rome in 1877 and sent it to Spain, where it was a great success. It shows Queen Joanna of Castile accompanying the body of her husband Philip on the long journey to burial, a grief that earned her the name of the Mad. The huge canvas is in the Prado. Its cold realism made a strong impression on viewers.""",[
sp(.57,.55,.14,"The queen","Upright in widow's dress, she gazes fixedly at the coffin, unaware of the cold, the smoke and those around her. Her black gown and hood are blown by the wind."),
sp(.3,.74,.16,"Coffin","Draped with a rich heraldic cloth and set on a bier between tall candles, it is the object of the whole gathering. The tall candle flames lean in the strong gusts."),
sp(.83,.7,.16,"Weary attendants","Women and courtiers sit and crouch on the ground, their faces showing boredom, pity or exhaustion. A kneeling man reads or prays close beside them."),
sp(.7,.9,.12,"Campfire","A fire of branches burns low and its smoke is blown sideways, showing the strength of the wind. Embers glow red at the edge of the grass."),
sp(.78,.15,.18,"Bare tree and sky","A leafless trunk and heavy clouds make a bleak winter setting that matches the mood of mourning. A distant building stands on the hill behind.")])

A('Q3212033','en:Presentation at the Temple (Mantegna)',"""The Virgin holds her tightly wrapped child over a stone sill while the aged Simeon reaches to take him, within a painted marble frame.
Andrea Mantegna painted this around 1455, while still a young man in Padua. The story comes from the Gospel of Luke. The half length figures are packed close against a dark ground, with the sharp outlines of carved relief. The two onlookers at the edges are often thought to be the painter and his wife. It is in Berlin. The close grouping makes a quiet and solemn scene.""",[
sp(.3,.42,.14,"Mary","In profile, she presses her cheek close and holds the baby firmly, reluctant to let him go. A white veil falls from her head over her shoulder."),
sp(.41,.45,.11,"Swaddled child","Bound in white bands and crying, the infant is shown with unusual realism. The wrappings may call to mind a burial shroud. His mouth is open and his eyes are shut tight."),
sp(.73,.4,.14,"Simeon","The old man with a long white beard and embroidered robe stretches out his hands to receive the one he had waited to see. His halo is a fine gold ring behind his head."),
sp(.53,.48,.11,"Joseph","Behind the two, a bearded head looks out with a wary expression, closing the gap between mother and priest. His dark eyes add a note of unease."),
sp(.93,.38,.1,"Young man","At the edge a youth looks away from the group. He is often taken to be a self portrait of the artist. His plain dress differs from that of the others.")])

A('Q3696827','en:The Creation of the Sun, Moon and Vegetation',"""God sweeps across the sky with outstretched arms beside a great golden disc, and appears a second time, seen from behind, flying away.
Michelangelo painted this fresco in 1511 on the ceiling of the Sistine Chapel in Rome. It is one of nine scenes from the Book of Genesis and brings together the third and fourth days of creation: the lights of heaven and the plants of the earth. The force of the movement fills the narrow field. The colours were revealed afresh by modern cleaning of the ceiling.""",[
sp(.68,.3,.18,"The Creator","With a fierce glance and flowing white beard, he points and commands, the cloth of his mantle billowing around him. His body twists forward as he flies."),
sp(.4,.16,.13,"The sun","A large warm disc appears at the reach of his right hand, shown as a simple solid circle newly set in place. It glows orange against the pale sky around it."),
sp(.2,.5,.2,"Turned away","The second figure of God is seen from the back, reaching down towards the greenery that he calls into being. The soles of the feet and the back are boldly foreshortened."),
sp(.53,.55,.13,"Attendant figures","Young companions cling within the folds of the cloak, one shading the eyes against the brightness of the sun. Their poses answer the sweeping movement of the Creator."),
sp(.13,.92,.13,"First plants","A dark cluster of leaves at the lower corner stands for all the vegetation of the earth. A few broad shapes are enough to suggest them.")])

A('Q3709305','en:Descent from Mount Sinai',"""Moses appears several times in a crowded landscape: receiving the law on a mountain, bringing the tablets down and confronting the worship of a golden calf.
Cosimo Rosselli and his assistants painted this fresco in 1481 and 1482 on a wall of the Sistine Chapel, where a team of Florentine and Umbrian painters set scenes from the lives of Moses and Christ facing one another. The story is taken from the Book of Exodus. Bright colours and orderly groups help the viewer to follow the story.""",[
sp(.5,.18,.11,"On the summit","Kneeling on the rocky peak, Moses receives the tablets while God appears in a glory of angels. Joshua waits lower down on the slope."),
sp(.3,.65,.15,"Breaking the tablets","In the foreground the prophet raises the stones to dash them to the ground on seeing what the people have done. His yellow and green robes make him easy to find."),
sp(.57,.52,.1,"Golden calf","The idol stands on a tall altar with worshippers around it, the cause of the leader's anger. A crowd in bright clothes turns towards it."),
sp(.88,.4,.12,"Punishment","Farther back, on the other side, those who turned to the idol are struck down, completing the story. The figures there are very small in the distance."),
sp(.11,.27,.14,"Palm and camp","Trees, tents and soft hills give the scenes a single continuous setting, though they happen at different times. White tents rise among the trees behind the people.")])

A('Q3766167','sv:Ung kvinna gör toalett',"""A young woman sits unclothed on a rug, arranging her hair covering with the help of two mirrors, before a dark wall and an open landscape.
Giovanni Bellini painted this around 1515, when he was very old. Most of his work was religious, and only in his last years did he turn to a few secular and mythological subjects. The calm, idealised figure and soft light show him responding to the younger Venetian painters. It is in the Kunsthistorisches Museum in Vienna. The mood is calm and poised.""",[
sp(.5,.22,.12,"Her face","Smooth and serene, she looks into the hand mirror with quiet attention, apparently unaware of being watched. Her eyes are calm beneath fine brows."),
sp(.62,.3,.12,"Two mirrors","A small mirror in her hand and a round one on the wall let her see the back of her head. The double reflection lets her adjust the cloth."),
sp(.45,.14,.11,"Headdress","A patterned blue and gold cloth covers her hair, painted with close care as a note of rich colour. A string of pearls or beads edges the fabric."),
sp(.17,.45,.18,"Window view","Fields, buildings and blue hills under soft clouds open beside her, a landscape in the painter's finest manner. A white cloud drifts above the distant mountains."),
sp(.12,.72,.1,"Glass vase","A clear bowl on the ledge catches the light, an object that shows the skill for which Venice's glass makers were famed. It stands quietly beside her on the sill.")])

A('Q3817178','en:Miracle of the Relic of the Cross at the Ponte di Rialto',"""The Grand Canal of Venice is busy with gondolas and crowds, with a wooden bridge in the middle and a ceremony taking place on a raised balcony.
Vittore Carpaccio painted this around 1496 for the hall of the Scuola Grande di San Giovanni Evangelista. The patriarch of Grado, holding the brotherhood's relic of the True Cross, heals a man possessed. The miracle is tucked to one side, and the city itself takes most of the canvas. It is in the Accademia. The wealth of detail makes it a vivid record.""",[
sp(.2,.37,.13,"The miracle","On an upper loggia the churchman holds up the reliquary before the afflicted man, surrounded by clergy and brothers. White robes and candles make the group easy to pick out."),
sp(.62,.55,.2,"Rialto Bridge","The old bridge is shown in timber, with a section that could be raised for masts, before the stone arch replaced it. Crowds cross it and boats pass underneath."),
sp(.6,.85,.2,"Gondolas","Elegant boatmen pole their craft along the water, carrying passengers dressed in the fashions of the day. A small white dog rides in one of the boats."),
sp(.13,.85,.15,"Procession","Members of the brotherhood in coloured robes gather with tall candles on the quay below the loggia. Their banners and candles rise above the heads of the crowd."),
sp(.45,.2,.2,"Chimneys and roofs","Funnel shaped chimneys and hanging cloths crowd the skyline, a precious record of how Venice then looked. Washing poles project from the windows of the houses.")])

A('Q3918344','en:The Toilette of Esther',"""A fair haired woman, bare to the waist, lifts her arms to dress her hair while two attendants offer jewels and perfumes.
Théodore Chassériau painted this small canvas in 1841. The subject is from the biblical Book of Esther: a young Jewish woman is prepared to be presented to the Persian king, who will make her his queen. The painter, a pupil of Ingres, joins clear drawing to the warm colour he admired in Delacroix. It is in the Louvre. The effect is jewel like.""",[
sp(.45,.25,.15,"Raised arms","The lifted arms frame a calm, distant face. Gold bands circle them, and her hands gather the long hair. Her eyes look out without seeming to see us."),
sp(.12,.4,.15,"Veiled attendant","A woman in blue holds a basket of precious things and looks down, quiet and watchful beside her mistress. Her patterned headscarf and robe are richly coloured."),
sp(.87,.3,.13,"Jewel bearer","On the other side a dark skinned attendant in red holds out a casket, adding a strong note of colour. A red cap and striped cloth complete the costume."),
sp(.6,.8,.22,"White cloth","Heavy folds of white and gold fabric spread about her seated form and provide a bright base for the figure. A gold patterned border runs along the edge."),
sp(.7,.45,.14,"Green drapery","A cool blue green curtain or garment behind her sets off the warm tones of skin and hair. Its folds are painted with soft, broken touches.")])

A('Q3947115','en:St. Francis in Ecstasy (Bellini)',"""A friar in a brown habit steps out from his rocky cell, arms open and face raised, into a clear morning landscape.
Giovanni Bellini painted this between about 1475 and 1480. Saint Francis of Assisi stands barefoot, with small marks of the wounds on his hands, and the scene has been linked both with that event and with his hymn praising creation. Every stone and plant is painted with loving care. It is in the Frick Collection in New York. The clear light unites the whole wide scene.""",[
sp(.6,.75,.13,"Saint Francis","Leaning back slightly with open hands, he seems to receive the light or to sing to it, absorbed in wonder. His rope belt and hood are plainly painted."),
sp(.82,.78,.14,"Writing desk","Under a shelter of branches stand a simple lectern, a book and a skull, the furnishings of a life of study and prayer. His wooden sandals lie beneath the desk."),
sp(.25,.57,.12,"Donkey and bird","A donkey waits in the field and a heron stands nearby, creatures suited to the friend of all living things. A rabbit peeps from a crevice in the rocks nearby."),
sp(.33,.22,.18,"Hill town","Walls and towers climb a distant slope under blue sky, the world the hermit has stepped away from. A shepherd tends a flock on the slope below."),
sp(.1,.12,.16,"Laurel tree","A young tree bends towards the light, and has been read as a sign that something more than sunrise is present. Its leaves are picked out one by one.")])

A('Q4944794','en:Boreas (painting)',"""A young woman in a slate blue dress walks through a spring landscape, bowing her head as the wind sweeps her drapery up around her.
John William Waterhouse painted this and exhibited it at the Royal Academy in 1904. The title names the Greek god of the north wind, who does not appear; he is felt only through his effect. A note at the time described a girl passing through a spring landscape in wind blown draperies. The picture is privately owned. The colours are cool and soft, with touches of pink.""",[
sp(.57,.28,.13,"Sheltered face","With eyes lowered and an arm raised to her head, she turns into the folds of cloth to shield herself. Her dark hair blows loose across her cheek."),
sp(.3,.25,.16,"Billowing veil","The fabric fills like a sail above and behind her, making the invisible wind the true subject. It twists in long grey blue curves around her."),
sp(.65,.17,.09,"Blossom in her hair","A single pale flower is tucked by her face, a small sign of the season. Its pale petals catch the eye against her hair."),
sp(.45,.82,.2,"Blue dress","Long patterned skirts are pressed against her legs and pulled aside, painted in loose, cool strokes. A small white pattern dots the dark fabric."),
sp(.12,.8,.14,"Spring meadow","Small yellow flowers and young trees in pink bloom show that the cold gust comes at the turn of the year. Slender trunks stand behind her against a pale sky.")])

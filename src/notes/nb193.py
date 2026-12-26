# Batch 193: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435596', 'Old Woman in an Armchair', "An elderly woman in black, with a starched white ruff and cap, sits upright in a wooden chair.\nJacob Backer was one of the leading portrait painters in Amsterdam during the 1630s and 1640s. He lets the light fall on face, collar and hands, so the sitter's age and quiet strength are shown frankly against a plain brown wall.", [
    sp(0.523, 0.25, 0.07, 'Steady face', 'Her lined features are painted with patient honesty and no flattery.'),
    sp(0.537, 0.344, 0.08, 'Broad ruff', 'The pleated white collar was a sober sign of respectable standing.'),
    sp(0.792, 0.678, 0.05, 'Resting hand', 'Relaxed fingers hang from the chair arm, showing her age.'),
], ['Metropolitan Museum of Art: Old Woman in an Armchair', 'https://www.metmuseum.org/art/collection/search/435596'])
A('MET435819', 'Portrait of a Woman', 'A young woman in a red cap and dark gown holds a single carnation in her folded hands.\nBarthel Bruyn the Elder was the foremost portrait painter of sixteenth century Cologne. The date is written across the arched top of the panel, and the flower may refer to betrothal or marriage, a common meaning at the time.', [
    sp(0.417, 0.271, 0.07, 'Calm face', 'Her eyes turn aside, giving the likeness a reserved dignity.'),
    sp(0.296, 0.692, 0.05, 'Carnation', 'The red bloom was often a token of love or engagement.'),
    sp(0.447, 0.48, 0.05, 'Gold chain', "A long chain and jewelled pendant display the family's prosperity."),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/435819'])
A('MET435820', 'Portrait of a Woman of the Slosgin Family of Cologne', "A woman in a white cap and fur-lined sleeves stands behind a ledge, holding gloves.\nBarthel Bruyn the Younger continued his father's successful portrait practice in Cologne. A coat of arms identifies the family, while the rings, chains and fine fur spell out wealth with careful, almost jewel-like detail. The dark green ground sets her apart.", [
    sp(0.853, 0.288, 0.06, 'Coat of arms', 'The bright shield tells viewers which family the sitter belongs to.'),
    sp(0.498, 0.839, 0.07, 'Ringed hands', 'Many rings and a pair of gloves show rank and refinement.'),
    sp(0.527, 0.153, 0.06, 'White headdress', 'A crisp cap frames her pale and composed face. It hides her hair.'),
], ['Metropolitan Museum of Art: Portrait of a Woman of the Slosgin Family of Cologne', 'https://www.metmuseum.org/art/collection/search/435820'])
A('MET435857', 'Landscape with a Cave', "A dark cave mouth opens in a rocky hillside under an intensely blue Italian sky.\nThéodore Caruelle d'Aligny travelled to Italy and became a friend of the young Corot. Sketches made outdoors like this one record rock, earth and light with clear outlines and firm shapes, building the whole view from simple masses.", [
    sp(0.366, 0.616, 0.07, 'Cave mouth', 'The deep shadow of the opening contrasts with the bright rocks.'),
    sp(0.536, 0.563, 0.08, 'Tumbled boulders', 'Broken stone spills down the slope in crisp, pale blocks.'),
    sp(0.395, 0.094, 0.07, 'Green trees', 'Small trees cling to the top of the steep bank.'),
], ['Metropolitan Museum of Art: Landscape with a Cave', 'https://www.metmuseum.org/art/collection/search/435857'])
A('MET435858', 'Cavalier and Shepherd', 'A rider on a chestnut horse pauses to speak with a man driving sheep and cattle.\nFrancesco Casanova, born in London and brother of the famous adventurer, made his name with lively scenes of horses and riders. Here the gestures of the two men and the broad, clouded sky give a chance meeting on the road real energy.', [
    sp(0.423, 0.373, 0.07, 'Rider', 'He points across the road from the back of his horse.'),
    sp(0.675, 0.474, 0.06, 'Shepherd', 'The man in yellow holds a long staff and answers him.'),
    sp(0.612, 0.740, 0.08, 'Flock', 'Sheep and cattle crowd along the dusty track together. They move slowly.'),
], ['Metropolitan Museum of Art: Cavalier and Shepherd', 'https://www.metmuseum.org/art/collection/search/435858'])
A('MET435948', 'Portrait of a Bearded Man in Black', 'A man with a greying beard and soft black cap looks out from a bright green background.\nCorneille de Lyon, born in The Hague, became a favourite portraitist in Lyons and painted for the French court. His small panels are prized for delicate modelling of the face and for the fresh green backdrop that sets it off.', [
    sp(0.526, 0.274, 0.08, 'Searching eyes', 'His direct glance feels close and alert across the centuries.'),
    sp(0.479, 0.108, 0.08, 'Black cap', 'The flat hat tilts across the head and frames the brow.'),
    sp(0.514, 0.496, 0.06, 'Greying beard', 'Fine strokes describe each soft tuft of the beard. It adds texture.'),
], ['Metropolitan Museum of Art: Portrait of a Bearded Man in Black', 'https://www.metmuseum.org/art/collection/search/435948'])
A('MET435993', 'Marianne Dorothy Harland (1759–1785), Later Mrs. William Dalrymple', 'A young woman in white plays a tall harp in an elegant drawing room.\nRichard Cosway was the most fashionable miniature painter in Georgian London, and also made small full-length portraits like this. Music, books, flowers and a sleeping dog present the sitter as cultivated, surrounded by the refined pastimes of her class.', [
    sp(0.423, 0.221, 0.06, 'The harp', 'The curved gilt instrument rises beside her as a graceful accent.'),
    sp(0.791, 0.893, 0.05, 'Sleeping dog', 'A small spaniel curls up on a cushion at her feet.'),
    sp(0.895, 0.387, 0.05, 'Vase of flowers', 'A bright bunch of blooms stands on the little table.'),
], ['Metropolitan Museum of Art: Marianne Dorothy Harland (1759–1785), Later Mrs. William Dalrymple', 'https://www.metmuseum.org/art/collection/search/435993'])
A('MET435998', 'Admiral Harry Paulet (1719/20–1794), Sixth Duke of Bolton', 'A naval officer in a blue coat with gold braid stands before a stormy evening sky.\nFrancis Cotes was one of the finest English portraitists of the mid eighteenth century and a founding member of the Royal Academy. The admiral rests his hand on a wooden support, and the distant sea alludes to his career afloat.', [
    sp(0.389, 0.282, 0.06, 'Confident face', 'Powdered hair frames a fresh and self-assured expression. He meets the viewer.'),
    sp(0.259, 0.689, 0.08, 'Gold braid', 'Rich trimming on the uniform marks his high naval rank.'),
    sp(0.778, 0.814, 0.08, 'Evening sea', 'A pale horizon and dark clouds evoke life on the water.'),
], ['Metropolitan Museum of Art: Admiral Harry Paulet (1719/20–1794), Sixth Duke of Bolton', 'https://www.metmuseum.org/art/collection/search/435998'])
A('MET436077', 'Portrait of a Woman', 'A woman in gold satin and a dark blue drape sits beside a basket of flowers and a greyhound.\nMichael Dahl, born in Stockholm, settled in London and rivalled Godfrey Kneller as a society portraitist. The classical column, landscape and flowing fabrics lend the sitter the poise expected of a grand full-length likeness.', [
    sp(0.484, 0.230, 0.06, 'Elegant head', 'A blue veil frames her face and falls to the shoulder.'),
    sp(0.791, 0.877, 0.07, 'Greyhound', 'The slender dog looks up loyally from the lower corner.'),
    sp(0.837, 0.511, 0.07, 'Flower basket', 'Roses and other blooms add colour beside her chair. It sits on a ledge.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436077'])
A('MET436096', 'The Annunciation', 'The angel Gabriel and the Virgin Mary face one another across two separate panels.\nGerard David was the leading painter in Bruges after Memling. The two wings belonged to a large altarpiece made for a church in Italy. Deep blues, a tiled floor and the descending dove create a calm, solemn meeting.', [
    sp(0.293, 0.225, 0.07, 'Gabriel', 'The angel raises a hand in greeting and holds a sceptre.'),
    sp(0.736, 0.097, 0.05, 'Holy Spirit', 'A dove in a burst of golden light hovers above.'),
    sp(0.800, 0.409, 0.06, 'Mary', 'She crosses her hands on her breast, accepting the message.'),
], ['Metropolitan Museum of Art: The Annunciation', 'https://www.metmuseum.org/art/collection/search/436096'])
A('MET436118', 'The Forge', 'Smiths and visitors gather in a dim workshop, lit by the glow of the furnace.\nLéonard Defrance of Liège painted scenes of local trades and industries with a sharp eye. Working aprons, tools and the warm firelight give an unusually direct view of craft in the years just before the age of factories.', [
    sp(0.132, 0.33, 0.05, 'Smith with hammer', 'A tall worker rests his tool on the shoulder while talking.'),
    sp(0.824, 0.435, 0.07, 'Furnace glow', 'Light from the fire catches the men working behind the window.'),
    sp(0.478, 0.699, 0.06, 'Anvil', 'The iron block on its stump stands ready for the next blow.'),
], ['Metropolitan Museum of Art: The Forge', 'https://www.metmuseum.org/art/collection/search/436118'])
A('MET436190', 'Louis-Félix Amiel (1802–1864)', 'A dark-haired man with a moustache looks out with quiet intensity against a red chair back.\nEugène Devéria was a leading figure of French Romanticism. His sitter was himself a painter, and the loose dark coat and black cravat suggest an artist among friends. The signature and date of 1837 are written at the right.', [
    sp(0.478, 0.303, 0.08, 'Intent gaze', 'Large dark eyes and a full moustache give him a romantic air.'),
    sp(0.415, 0.522, 0.07, 'Black cravat', 'The high knotted neckcloth was fashionable dress in the 1830s.'),
], ['Metropolitan Museum of Art: Louis-Félix Amiel (1802–1864)', 'https://www.metmuseum.org/art/collection/search/436190'])
A('MET436207', 'Don Quixote and Sancho Panza Entertained by Basil and Quiteria', 'A weary knight sits in a chair while a young couple and household crowd around him.\nGustave Doré is best known for his illustrations, and his pictures for Don Quixote shaped how later readers imagine the hero. This episode shows him welcomed by the newlyweds Basil and Quiteria after the knight had taken their side.', [
    sp(0.144, 0.517, 0.06, 'Don Quixote', 'The lean knight stretches out in his chair, telling his tales.'),
    sp(0.642, 0.48, 0.08, 'Young couple', 'Quiteria leans close to her husband in her bright festive dress.'),
    sp(0.838, 0.772, 0.06, 'Sancho Panza', 'The squire sits at the table, more interested in supper.'),
], ['Metropolitan Museum of Art: Don Quixote and Sancho Panza Entertained by Basil and Quiteria', 'https://www.metmuseum.org/art/collection/search/436207'])
A('MET436211', 'Portrait of a Man (Self-Portrait?)', "A young man in a broad black hat lays his hand on his chest and looks out.\nWillem Drost was a gifted pupil of Rembrandt who later moved to Venice and died young. The deep shadow, warm flesh and sharp white collar show his teacher's lessons, and many scholars suspect the sitter is the painter himself.", [
    sp(0.500, 0.259, 0.06, 'Young face', 'Soft light picks out a slender moustache and thoughtful eyes.'),
    sp(0.374, 0.743, 0.06, 'Hand on chest', 'The open hand suggests sincerity and lends the pose life.'),
    sp(0.118, 0.921, 0.05, 'Folded letter', 'A white paper glows at the lower corner of the picture.'),
], ['Metropolitan Museum of Art: Portrait of a Man (Self-Portrait?)', 'https://www.metmuseum.org/art/collection/search/436211'])
A('MET436216', 'Portrait of a Young Woman as a Vestal Virgin', 'A woman in white satin lifts a striped veil and holds a sprig of flowers.\nFrançois Hubert Drouais was a fashionable portraitist at the court of Louis XV. Dressing a sitter as a priestess of the goddess Vesta was a popular conceit that suggested purity while keeping the powder and rosy cheeks of modern society.', [
    sp(0.509, 0.271, 0.06, 'Painted face', 'Rouged cheeks and a small mouth follow the taste of court.'),
    sp(0.783, 0.209, 0.06, 'Striped veil', 'She raises the sheer fabric with a light, theatrical hand.'),
    sp(0.117, 0.637, 0.07, 'Flowers', 'A small posy gives a touch of colour to the white costume.'),
], ['Metropolitan Museum of Art: Portrait of a Young Woman as a Vestal Virgin', 'https://www.metmuseum.org/art/collection/search/436216'])
A('MET436630', 'Portrait of a Woman', 'A woman with loose curls and pearls stands in a black gown with a broad lace collar.\nAdriaen Hanneman of The Hague spent years in London and learned much from Anthony van Dyck. The graceful pose, soft flesh and fine lace show that influence, giving a middle-class sitter an air of aristocratic elegance.', [
    sp(0.504, 0.303, 0.06, 'Curls and jewels', 'Ringlets and a glittering clip frame her pale face. The effect is soft.'),
    sp(0.491, 0.501, 0.05, 'Pearls', 'A double strand of pearls lies close around her throat.'),
    sp(0.425, 0.95, 0.05, 'Folded hands', 'Delicate fingers gather the black fabric of her gown. The pose is composed.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436630'])
A('MET436631', 'Self-Portrait', 'A young man with tousled auburn hair turns toward us before a red curtain.\nGeorge Henry Harlow studied briefly with Thomas Lawrence and became a promising portraitist before dying at thirty-one. The warm colour and dashing brushwork show the Regency style, and his rosy, intent face has the freshness of youth.', [
    sp(0.508, 0.314, 0.07, 'Intent face', 'His alert eyes and flushed cheeks give a sense of vigour.'),
    sp(0.572, 0.179, 0.08, 'Tousled hair', 'Loose curls are painted with quick, confident strokes of the brush.'),
    sp(0.137, 0.814, 0.05, 'Paper in hand', 'A sheet held low may be a drawing or a letter.'),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/436631'])
A('MET436638', "Jacob Willemsz van Veen (1456–1535), the Artist's Father", 'A weathered old man in a fur cap looks out from above a painted inscription.\nMaarten van Heemskerck painted his own father in 1532, just before leaving for Rome. The lines of age, the firm mouth and the tight framing give the likeness remarkable power, and the text on the ledge records his age.', [
    sp(0.457, 0.369, 0.08, 'Weathered face', 'Every furrow is modelled with frank, affectionate precision. His eyes look aside.'),
    sp(0.505, 0.139, 0.09, 'Fur cap', 'A heavy dark hat crowns the head and frames the brow.'),
    sp(0.457, 0.938, 0.07, 'Inscription', 'Painted lettering along the bottom speaks about the sitter and date.'),
], ["Metropolitan Museum of Art: Jacob Willemsz van Veen (1456–1535), the Artist's Father", 'https://www.metmuseum.org/art/collection/search/436638'])
A('MET436667', 'Portrait of a Young Woman', 'A young woman in a French hood and black gown sits with her hands clasped.\nThis likeness is associated with Hans Holbein the Younger, the German master who served Henry VIII. Its crisp outlines and jewels are typical of the Tudor court. The sitter has often been linked with Catherine Howard, although the identity remains uncertain.', [
    sp(0.503, 0.302, 0.07, 'Poised face', 'Smooth, clear modelling gives her a calm, watchful expression. Her lips are closed.'),
    sp(0.530, 0.653, 0.05, 'Cameo', 'A gold-framed jewel hangs at the front of her bodice.'),
    sp(0.718, 0.905, 0.05, 'Clasped hands', 'Rings glint on fingers gently folded together. The pose is formal and still.'),
], ['Metropolitan Museum of Art: Portrait of a Young Woman', 'https://www.metmuseum.org/art/collection/search/436667'])
A('MET436687', 'Mrs. Richard Brinsley Sheridan and Her Son', 'A woman walks by a stream carrying her small son on her back.\nJohn Hoppner was a leading London portraitist and a rival of Thomas Lawrence. He shows the second wife of the playwright Sheridan in an informal, rustic manner, with a jug in hand and the countryside sweeping around mother and child.', [
    sp(0.489, 0.283, 0.07, 'Mother and child', 'The boy clings at her shoulder while she turns toward us.'),
    sp(0.464, 0.664, 0.05, 'Water jug', 'A brown pitcher hangs from her hand on the way to the stream.'),
    sp(0.314, 0.958, 0.06, 'Still pool', 'Dark water at her feet reflects the evening light. It is very quiet.'),
], ['Metropolitan Museum of Art: Mrs. Richard Brinsley Sheridan and Her Son', 'https://www.metmuseum.org/art/collection/search/436687'])
A('MET436709', 'Ingres (1780–1867) as a Young Man', 'A young painter with dark curls turns from his easel, chalk in one hand and cloth in the other.\nThis picture was painted by Madame Héquet, a pupil of the master, and repeats the self-portrait that Jean Auguste Dominique Ingres made at about twenty-four, as it looked before he later reworked it.', [
    sp(0.463, 0.228, 0.07, 'Young Ingres', 'His intent stare is that of an ambitious, serious student.'),
    sp(0.890, 0.448, 0.05, 'Cloth at the canvas', 'He reaches up to wipe the surface of the picture.'),
    sp(0.786, 0.773, 0.05, 'Chalk', 'A thin white stick is ready in his other hand.'),
], ['Metropolitan Museum of Art: Ingres (1780–1867) as a Young Man', 'https://www.metmuseum.org/art/collection/search/436709'])
A('MET436771', 'Michelangelo Buonarroti (1475–1564)', 'An ageing man with a dark beard sits in a rough cloak, gazing out from shadow.\nDaniele da Volterra was a close follower and friend of Michelangelo. This unfinished likeness records the great sculptor around seventy years old. The face and hand are brought to life, while the rest remains broadly laid in.', [
    sp(0.478, 0.23, 0.07, 'Watchful face', 'Deep lines and a searching look convey a lifetime of work.'),
    sp(0.826, 0.783, 0.06, 'Hand', "The sculptor's hand rests loosely at the edge of his cloak."),
], ['Metropolitan Museum of Art: Michelangelo Buonarroti (1475–1564)', 'https://www.metmuseum.org/art/collection/search/436771'])
A('MET436774', 'Springtime', 'A shepherdess stands with her sheep and lambs beneath a blossoming tree.\nCharles Jacque was one of the Barbizon painters and a specialist in sheep and farm life. The warm evening light, flowering branches and young lambs celebrate the season of new life in the French countryside with gentle affection.', [
    sp(0.864, 0.440, 0.07, 'Shepherdess', 'She stands with her back half turned, looking over the fields.'),
    sp(0.412, 0.543, 0.07, 'Ewe', 'The woolly sheep lifts its head toward the low branches.'),
    sp(0.426, 0.824, 0.08, 'Lambs', 'The young animals rest together in the warm grass. One dozes quietly.'),
], ['Metropolitan Museum of Art: Springtime', 'https://www.metmuseum.org/art/collection/search/436774'])
A('MET436789', 'Portrait of a Woman', 'A young woman in a black gown with white trim holds a plume-like fan before her.\nCornelis Jonson van Ceulen was born in London and moved to the Netherlands during the English Civil War, where he painted this in 1648. His smooth surfaces and quiet colour give sitters a reserved and refined presence.', [
    sp(0.443, 0.265, 0.06, 'Gentle face', 'A calm, direct look is framed by soft curls and pearls.'),
    sp(0.205, 0.804, 0.06, 'Feather', 'The pale plume stands out softly against the dark dress.'),
    sp(0.374, 0.719, 0.05, 'Crossed hands', 'Her hands rest together with a bracelet of pearls. The pose is poised.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436789'])
A('MET436863', "General Garibaldi's Residence at Caprera", 'A white house stands among rocks and green scrub, with the sea and mountains beyond.\nFrederick Richard Lee, an English landscape painter and keen sailor, visited the Mediterranean. The island of Caprera, off Sardinia, was the home of the Italian patriot Giuseppe Garibaldi, and the bright, open view shows his retreat.', [
    sp(0.631, 0.488, 0.05, 'White house', 'The simple villa sits on the rise above the shore.'),
    sp(0.753, 0.683, 0.08, 'Rocky ground', 'Pale granite outcrops break through the low green scrub. They glow in sunlight.'),
    sp(0.244, 0.511, 0.07, 'Distant sea', 'A band of blue water separates the island from the mountains.'),
], ["Metropolitan Museum of Art: General Garibaldi's Residence at Caprera", 'https://www.metmuseum.org/art/collection/search/436863'])
A('MET436866', 'Graziella', 'A young fisherwoman sits on a rock above the sea, holding a net and looking down.\nJules-Joseph Lefebvre was a respected academic painter in Paris. The title refers to the heroine of a well-loved novel by Alphonse de Lamartine, a girl from the Bay of Naples whose love story ends sadly.', [
    sp(0.613, 0.219, 0.06, 'Thoughtful profile', 'Red flowers in her dark hair accent her lowered gaze.'),
    sp(0.576, 0.689, 0.08, 'Fishing net', 'The brown mesh spills down the rock beside her. Her work is paused.'),
    sp(0.13, 0.417, 0.07, 'Evening sky', 'A soft glow over the water sets a wistful mood.'),
], ['Metropolitan Museum of Art: Graziella', 'https://www.metmuseum.org/art/collection/search/436866'])
A('MET436870', 'Choosing the Dinner', 'A cook in white and a man in a red cloak inspect game laid out in a courtyard.\nAlexandre-Louis Leloir painted small costume scenes with brisk, exact detail. The timbered walls, barrel and grindstone set the action in the past, and the birds and hare on the ground suggest a good meal to come.', [
    sp(0.549, 0.427, 0.06, 'Cook', 'He stands with hands on hips, waiting for a decision.'),
    sp(0.384, 0.644, 0.06, 'Red cloak', 'The seated customer in vivid red studies what is offered.'),
    sp(0.476, 0.819, 0.08, 'Game', 'A heron, pheasant and hare lie spread on the paving.'),
], ['Metropolitan Museum of Art: Choosing the Dinner', 'https://www.metmuseum.org/art/collection/search/436870'])
A('MET436872', 'Study for a Portrait of a Woman', 'A woman with dark curls turns her head to one side against a plain brown ground.\nSir Peter Lely, born to Dutch parents in Germany, was the chief painter at the court of Charles II. This study concentrates on the head and shoulders, with the dress barely indicated, so the fresh handling of the face stands out.', [
    sp(0.51, 0.271, 0.07, 'Face', 'Heavy-lidded eyes and red lips follow the court ideal of beauty.'),
    sp(0.353, 0.198, 0.07, 'Ringlets', 'Tight dark curls cluster around her face in the latest fashion.'),
], ['Metropolitan Museum of Art: Study for a Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/436872'])
A('MET436876', "Marion Lenbach (1892–1947), the Artist's Daughter", 'A girl with long fair hair stands in a bright red dress against a dark background.\nFranz von Lenbach was the most sought-after portraitist in Munich, famous for his likenesses of Bismarck. Here he paints his young daughter in 1900 with free, sketchy strokes, keeping the greatest finish for her steady face.', [
    sp(0.52, 0.177, 0.06, 'Fair hair', 'Loose golden hair surrounds a serious, direct little face. Her gaze is direct.'),
    sp(0.505, 0.459, 0.07, 'Red dress', 'Vivid scarlet fabric with a cream sash lights up the dark room.'),
    sp(0.564, 0.866, 0.05, 'Small shoes', 'Pale slippers stand lightly on the shadowed floor. One foot steps forward.'),
], ["Metropolitan Museum of Art: Marion Lenbach (1892–1947), the Artist's Daughter", 'https://www.metmuseum.org/art/collection/search/436876'])
A('MET436974', 'Canal Side', 'A horse and figures stand on a quay beside a canal under a vast cloudy sky.\nJacob Maris was a leading painter of the Hague school. He returned again and again to Dutch waterways and towns, where loose, thick brushwork and a great sweep of moving cloud matter more than any single detail.', [
    sp(0.234, 0.229, 0.1, 'Towering cloud', 'The huge bright mass of cloud dominates the whole scene.'),
    sp(0.366, 0.741, 0.05, 'Horse and man', 'A white horse waits on the path beside its driver.'),
    sp(0.331, 0.615, 0.05, 'Distant tower', 'A dark windmill or tower breaks the low skyline. It anchors the horizon.'),
], ['Metropolitan Museum of Art: Canal Side', 'https://www.metmuseum.org/art/collection/search/436974'])
A('MET436975', 'Reverie', 'A young woman in a green gown kneels in a dim wood, lost in thought.\nMatthys Maris, brother of the painter Jacob Maris, moved to London and developed a dreamy, private style far from his Dutch contemporaries. The veiled forms and muted colour make the figure seem like a memory or a fairy tale.', [
    sp(0.437, 0.198, 0.07, 'Flowing hair', 'Reddish hair with small blossoms falls around her bowed head.'),
    sp(0.503, 0.689, 0.09, 'Green gown', 'The soft folds of the dress spread across the ground.'),
    sp(0.185, 0.595, 0.05, 'White shapes', 'Pale forms at the left emerge faintly from the gloom.'),
], ['Metropolitan Museum of Art: Reverie', 'https://www.metmuseum.org/art/collection/search/436975'])
A('MET437041', 'Gathering Wood', 'A man loads branches onto a cart drawn by a white horse on a muddy track.\nAnton Mauve, a painter of the Hague school and an early teacher of Vincent van Gogh, showed rural work without drama. Bare young trees, grey sky and fresh green grass evoke a damp day at the edge of spring.', [
    sp(0.276, 0.629, 0.07, 'White horse', 'The patient animal waits in the shafts with lowered head.'),
    sp(0.570, 0.490, 0.05, 'Woodcutter', 'A figure in blue stands on the cart arranging the branches.'),
    sp(0.272, 0.196, 0.08, 'Bare trees', 'Slender trunks reach into the pale, overcast sky. Their branches are still bare.'),
], ['Metropolitan Museum of Art: Gathering Wood', 'https://www.metmuseum.org/art/collection/search/437041'])
A('MET437051', 'A General and His Aide-de-camp', 'Two officers in cocked hats ride side by side along a sunny coast road.\nErnest Meissonier was celebrated for small, meticulous military scenes set in the Napoleonic era. Painted at Antibes, this one delights in the bright Mediterranean light, the dusty ruts of the road and the glossy coats of the horses.', [
    sp(0.437, 0.365, 0.05, 'General', 'The rider on the dark horse leans slightly forward as he listens.'),
    sp(0.584, 0.600, 0.06, 'Grey horse', 'The pale mount shines in the strong southern sunlight. Its rider gestures.'),
    sp(0.875, 0.555, 0.07, 'Coastline', 'The blue bay and a walled town lie in the distance.'),
], ['Metropolitan Museum of Art: A General and His Aide-de-camp', 'https://www.metmuseum.org/art/collection/search/437051'])
A('MET437078', 'Waterfall at Mont-Dore', 'A white cascade plunges through a wooded gorge behind a great twisted tree.\nAchille-Etna Michallon was the first winner of the French prize for historical landscape and a teacher of Corot. This view in the Auvergne, painted in 1818, sets small figures and goats before the grandeur of rock, water and forest.', [
    sp(0.518, 0.365, 0.09, 'Cascade', 'The bright falling water is the focus of the whole gorge.'),
    sp(0.229, 0.477, 0.09, 'Old tree', 'A gnarled trunk leans across the foreground like a sentinel.'),
    sp(0.845, 0.811, 0.06, 'Resting figures', 'A traveller and animals sit small beneath the great cliffs.'),
], ['Metropolitan Museum of Art: Waterfall at Mont-Dore', 'https://www.metmuseum.org/art/collection/search/437078'])
A('MET437085', 'Margaretha van Clootwijk (born about 1580/81, died 1662)', 'A woman with dark hair and an enormous pleated ruff looks out beside a coat of arms.\nMichiel van Mierevelt of Delft was the most prolific Dutch portrait painter of his day, much employed by the court at The Hague. The smooth finish, exact lace pleats and heraldic shield record both likeness and lineage.', [
    sp(0.472, 0.334, 0.06, 'Face', 'A faint smile softens the formal and dignified pose. Her eyes are calm.'),
    sp(0.562, 0.523, 0.1, 'Great ruff', 'Hundreds of tiny folds form a brilliant white disc. It was high fashion.'),
    sp(0.896, 0.144, 0.05, 'Coat of arms', 'The diamond-shaped shield identifies her family. It hangs from a painted cord.'),
], ['Metropolitan Museum of Art: Margaretha van Clootwijk (born about 1580/81, died 1662)', 'https://www.metmuseum.org/art/collection/search/437085'])
A('MET437088', 'The Serenade', 'Musicians perform by torchlight at a doorway on a moonlit night.\nFrans van Mieris the Elder was a star of the Leiden school of fine painting. In this late work, the small torch and dim moon pick out faces and satin from deep darkness, turning an evening courtship into a theatrical moment.', [
    sp(0.396, 0.508, 0.06, 'Lute player', 'A woman with an instrument catches the warm light. She seems to sing.'),
    sp(0.424, 0.723, 0.05, 'Torch', 'The flame held by a young servant lights the group.'),
    sp(0.672, 0.375, 0.06, 'Plumed hat', 'A tall figure in red stands with feathers in his hat.'),
], ['Metropolitan Museum of Art: The Serenade', 'https://www.metmuseum.org/art/collection/search/437088'])
A('MET437090', 'Charles I (1600–1649), King of England', 'The king stands full length in red with a white ruff, beside his crown and orb.\nDaniël Mijtens, born in Delft, became the leading painter at the English court before Anthony van Dyck arrived. Painted in 1629, this portrait presents royal authority through rich costume, a green curtain and the emblems of rule.', [
    sp(0.530, 0.131, 0.05, 'Royal face', 'Long dark hair and a pointed beard frame a reserved expression.'),
    sp(0.104, 0.435, 0.06, 'Crown', 'The jewelled crown and orb rest on the table beside him.'),
    sp(0.505, 0.827, 0.07, 'Pale boots', 'Soft light boots with spurs stand on the checked floor.'),
], ['Metropolitan Museum of Art: Charles I (1600–1649), King of England', 'https://www.metmuseum.org/art/collection/search/437090'])

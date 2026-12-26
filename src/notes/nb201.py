# Batch 201: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA94979', 'Nathaniel Hurd', 'A man in a shimmering dressing gown leans on a table with his hands clasped.\nJohn Singleton Copley painted this Boston silversmith and engraver about 1765. Instead of formal dress, Hurd wears a soft cap, an open collar and a loose silk robe. The books and steady gaze suggest a craftsman proud of his learning and at ease with a friend.', [
    sp(0.461, 0.24, 0.08, 'Steady gaze', 'A direct and faintly amused look meets the viewer from under the dark cap.'),
    sp(0.51, 0.772, 0.07, 'Clasped hands', 'The linked fingers rest calmly and are modelled with careful attention to light.'),
    sp(0.237, 0.835, 0.07, 'Books', "Two bound volumes lie on the table and hint at the sitter's studies."),
], ['Cleveland Museum of Art: Nathaniel Hurd', 'https://clevelandart.org/art/1915.534'])
A('CMA98268', 'George Washington at Princeton', 'Washington stands with one hand resting on the barrel of a captured cannon.\nCharles Willson Peale had served as a soldier himself and painted the general many times. Made about 1779, the picture recalls the victory at Princeton. The relaxed pose, buff and blue uniform, starry flag and waiting horse present a confident commander after battle.', [
    sp(0.471, 0.209, 0.06, 'The general', 'A calm face and powdered hair give the commander an air of composure.'),
    sp(0.679, 0.814, 0.07, 'Cannon', 'His hand rests lightly on the gun, a sign of success in the field.'),
    sp(0.815, 0.417, 0.07, 'Horse', 'A soldier holds the horse, whose head appears just behind the general.'),
], ['Cleveland Museum of Art: George Washington at Princeton', 'https://clevelandart.org/art/1917.946'])
A('CMA124089', 'Portrait of a Woman', 'A young woman in black wears a broad white collar edged with fine lace.\nRembrandt painted this oval portrait in the 1630s, when he was much in demand among the prosperous citizens of Amsterdam. Soft light falls on her face and the intricate linen, while the dark dress melts into the background and keeps all attention on her quiet expression.', [
    sp(0.496, 0.397, 0.08, 'Face', 'Warm light and soft shadow give her a calm and thoughtful presence.'),
    sp(0.336, 0.610, 0.09, 'Lace collar', 'The delicate pointed border is described with small crisp touches of white.'),
    sp(0.458, 0.668, 0.03, 'Brooch', 'A dark jewel fastens the collar and marks the centre of the composition.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1944.90'])
A('CMA122338', 'The Annunciation', 'An angel with bright wings brings news to Mary in a neat tiled room.\nAlbert Bouts, the son of Dieric Bouts, ran a successful workshop in Louvain. In this panel of about 1480 the sacred event takes place in a comfortable Flemish home, with shuttered windows, red cushions and a prayer book that lend every detail a sense of order.', [
    sp(0.277, 0.334, 0.07, 'Angel', 'The messenger wears a richly patterned cope and holds a slender staff.'),
    sp(0.681, 0.292, 0.06, 'Mary', 'She lifts a hand in surprise and lowers her eyes toward the ground.'),
    sp(0.92, 0.48, 0.05, 'Open book', 'The pages she was reading lie on the desk at the right.'),
], ['Cleveland Museum of Art: The Annunciation', 'https://clevelandart.org/art/1942.635'])
A('CMA283088', 'Icon of the New Testament Trinity', 'Christ and God the Father sit side by side on a long cushioned bench.\nPainted in Constantinople about 1450, this icon shows the dove of the Spirit inside a starry shape between them. Two small figures look out from arched towers at either end. The glowing gold and formal symmetry invite slow and reverent attention.', [
    sp(0.508, 0.191, 0.06, 'Dove', 'The white bird hovers within a dark star above the two thrones.'),
    sp(0.366, 0.313, 0.07, 'Christ', 'He holds a red book upright and raises his other hand in blessing.'),
    sp(0.651, 0.313, 0.07, 'The Father', 'A white-haired figure in pale blue robes turns toward his companion.'),
], ['Cleveland Museum of Art: Icon of the New Testament Trinity', 'https://clevelandart.org/art/2016.32'])
A('CMA168322', 'Icon of the Mother of God and Infant Christ', "Mary presses her cheek to her child in a tender embrace against gold.\nThis icon is attributed to Angelos Akotantos, a leading painter on Crete in the first half of the fifteenth century. The type is known as the Virgin of Tenderness. Fine gold lines on the child's garment and Mary's sorrowful eyes combine affection with a hint of loss.", [
    sp(0.527, 0.271, 0.07, 'Sorrowful eyes', 'Her long gaze seems to look beyond the child toward what is to come.'),
    sp(0.613, 0.386, 0.05, 'Cheek to cheek', "The child tilts back his head and nestles against his mother's face."),
    sp(0.812, 0.626, 0.06, 'Her hand', 'Long slender fingers support the child with a gentle and formal gesture.'),
], ['Cleveland Museum of Art: Icon of the Mother of God and Infant Christ', 'https://clevelandart.org/art/2010.154'])
A('CMA141935', 'Samuel Williams', 'A gentleman sits in a red chair with an open book resting on his knee.\nWashington Allston, a leading American painter of the Romantic age, made this portrait in England about 1817. Williams was an American banker in London who helped many compatriots. A grand colonnade and a glowing evening sky add poetry to an otherwise sober likeness.', [
    sp(0.571, 0.344, 0.06, 'Sitter', 'His keen eyes look off to one side as though lost in thought.'),
    sp(0.425, 0.783, 0.05, 'Open book', 'He holds his place lightly, as if reading had only just paused.'),
    sp(0.159, 0.292, 0.09, 'Evening sky', 'Clouds lit with warm colour appear beyond the tall stone columns.'),
], ['Cleveland Museum of Art: Samuel Williams', 'https://clevelandart.org/art/1965.474'])
A('CMA136680', 'Saint Jerome', 'An old hermit with a white beard holds a cross and a skull.\nJusepe de Ribera, a Spanish painter who worked in Naples, was famous for his unflinching treatment of age. Strong light picks out the wrinkled skin, thin arms and red cloak of the scholar saint, while books and a quill recall his translation of the Bible.', [
    sp(0.523, 0.219, 0.07, 'Lined face', 'Deep furrows and a long beard are painted with rugged and lively strokes.'),
    sp(0.296, 0.526, 0.05, 'Cross', 'He grips a small dark crucifix and bends his head in meditation.'),
    sp(0.925, 0.814, 0.07, 'Books', 'Worn volumes, an inkwell and a quill lie on the rocky table.'),
], ['Cleveland Museum of Art: Saint Jerome', 'https://clevelandart.org/art/1961.219'])
A('CMA148301', 'The Birth and Naming of John the Baptist', 'A newborn child is shown to his father while the mother rests behind.\nJuan de Flandes came from the Netherlands to work for Queen Isabella of Spain. In this panel, painted in the late 1490s, Zacharias writes the name John because he has lost his speech. Green bed curtains, tiled floor and a round mirror create a precise domestic world.', [
    sp(0.114, 0.783, 0.07, 'Zacharias', 'The old man in red writes on a sheet resting on his knee.'),
    sp(0.381, 0.292, 0.05, 'Round mirror', 'A small convex glass hangs against the green curtains of the bed.'),
    sp(0.876, 0.595, 0.06, 'Maidservant', 'A young woman in pink carries a dish through the open doorway.'),
], ['Cleveland Museum of Art: The Birth and Naming of John the Baptist', 'https://clevelandart.org/art/1975.3'])
A('CMA124679', 'The Rathskeller', 'A woman in a tall black hat sits alone among the tables of a restaurant.\nJohn Sloan worked as a newspaper illustrator in Philadelphia before moving to New York. Painted in 1901, this dim interior shows the sort of everyday city life that he and his friends made their subject. Dark silhouettes and pale cloths give the room a quiet tension.', [
    sp(0.662, 0.334, 0.09, 'Tall hat', 'Her large plumed hat makes a bold shape against the pale wall.'),
    sp(0.245, 0.438, 0.07, 'Man with moustache', 'He sits with folded hands and looks out from the neighbouring table.'),
    sp(0.845, 0.563, 0.07, 'White cloth', 'The pale tablecloth brightens the shadowy corner at the right.'),
], ['Cleveland Museum of Art: The Rathskeller', 'https://clevelandart.org/art/1946.164'])
A('CMA113164', 'A Bridal Couple', 'An elegant young pair stands before a thicket of dark leaves and flowers.\nAn unknown painter in southern Germany made this panel about 1470. The woman lifts her long red skirt while her companion holds her close, and their fingers meet over a small token. Their fashionable clothes and slender shapes celebrate love and betrothal.', [
    sp(0.372, 0.177, 0.06, 'Bride', 'Long loose hair and a jewelled circlet frame her pale face.'),
    sp(0.407, 0.365, 0.05, 'Joined hands', 'Their fingers meet around a small ornament, a gesture of pledged affection.'),
    sp(0.637, 0.835, 0.06, 'Pointed shoes', 'His long white hose end in very pointed toes, then the height of fashion.'),
], ['Cleveland Museum of Art: A Bridal Couple', 'https://clevelandart.org/art/1932.179'])
A('CMA156813', "On Bos'n's Hill", 'A woman in white with a parasol walks along a sunny wooded slope.\nEdmund Tarbell was a leading figure among the Boston painters who adopted the bright colour of Impressionism. Made in 1901, this picture sets the pale dress against blue sky and green pines, while a dog pauses nearby. Broken strokes make the summer light seem to move.', [
    sp(0.607, 0.157, 0.08, 'Parasol', 'The white sunshade casts soft coloured shadows over her face and shoulders.'),
    sp(0.442, 0.560, 0.07, 'Dog', 'A tawny dog stands on the hillside and watches from among the trees.'),
    sp(0.565, 0.877, 0.1, 'Flowered ground', 'Quick dabs of pink, violet and orange cover the slope.'),
], ["Cleveland Museum of Art: On Bos'n's Hill", 'https://clevelandart.org/art/1992.398'])
A('CMA148963', 'Madeleine Lerolle and Her Daughter Yvonne', "A mother in black sits beside an easel with her small daughter in white.\nAlbert Besnard painted them about 1880 in a studio setting. The Lerolle family were friends to many artists and musicians. The sharp contrast of black and white, the large portfolios and the child's wide eyes make the double portrait lively and informal.", [
    sp(0.488, 0.230, 0.07, 'Mother', 'Under a flowered black hat she gazes steadily out of the picture.'),
    sp(0.419, 0.419, 0.06, 'Daughter', 'The little girl in a frilled white dress leans against her mother.'),
    sp(0.868, 0.772, 0.08, 'Portfolios', 'Large folders of drawings are propped up in the lower corner.'),
], ['Cleveland Museum of Art: Madeleine Lerolle and Her Daughter Yvonne', 'https://clevelandart.org/art/1977.120'])
A('CMA122347', 'Portrait of a Woman as Diana', 'A young woman holds a bow and wears a leopard skin over silk.\nJean-Marc Nattier made a speciality of portraying fashionable French women as goddesses. Painted in 1752, this sitter appears as Diana, the huntress. The disguise is gentle and flattering, with flowers in her powdered hair and a blue drape that flows about her shoulders.', [
    sp(0.467, 0.282, 0.06, 'Face', "A serene expression and rosy cheeks suit the artist's graceful manner."),
    sp(0.363, 0.689, 0.05, 'Bow', 'She holds the weapon of the huntress lightly between her fingers.'),
    sp(0.233, 0.835, 0.08, 'Leopard skin', 'The spotted fur adds a playful note of wildness to her dress.'),
], ['Cleveland Museum of Art: Portrait of a Woman as Diana', 'https://clevelandart.org/art/1942.643'])
A('CMA140148', 'The Archangel Michael and Saint Anthony Abbot', 'Two arched panels show an old hermit and a young warrior angel kneeling.\nFra Filippo Lippi was a friar and one of the most admired painters of Florence. These wings of a triptych date from 1458. Michael holds a sword and shield while Anthony leans on his staff, and both turn toward the lost central image.', [
    sp(0.267, 0.282, 0.06, 'Saint Anthony', 'A grey beard and lilac mantle mark the aged father of monks.'),
    sp(0.79, 0.543, 0.07, 'Shield', 'The white shield carries a red cross and catches the light.'),
    sp(0.624, 0.264, 0.05, 'Sword', 'The archangel raises a long blade that rises beside his halo.'),
], ['Cleveland Museum of Art: The Archangel Michael and Saint Anthony Abbot', 'https://clevelandart.org/art/1964.150'])
A('CMA152006', 'Rocky, Wooded Landscape with a Dell and Weir', 'A winding valley of rocks and trees opens toward pale blue mountains.\nThomas Gainsborough earned his living by portraits but loved landscape best. Painted in the early 1780s, this view was probably composed in the studio. Sheep rest by the path and a little water tumbles over a weir, all brushed with light and easy strokes.', [
    sp(0.366, 0.688, 0.06, 'Sheep', 'Small pale shapes rest beside the track in the middle of the dell.'),
    sp(0.925, 0.916, 0.05, 'Weir', 'A short fall of white water spills at the lower right.'),
    sp(0.773, 0.292, 0.09, 'Far mountains', 'Soft blue summits fade into the hazy sky beyond the trees.'),
], ['Cleveland Museum of Art: Rocky, Wooded Landscape with a Dell and Weir', 'https://clevelandart.org/art/1984.59'])
A('CMA154244', 'Countess Széchenyi', 'A smiling woman in white sits before mountains with a green parrot beside her.\nFerdinand Georg Waldmüller was a leading painter in Vienna, admired for his clear light and exact detail. Made in 1828, the portrait lingers on the full sleeves, gold bracelet and patterned shawl. A pink camellia and the bright bird add lively touches of colour.', [
    sp(0.837, 0.449, 0.07, 'Parrot', 'The green bird perches on a branch and seems to watch the sitter.'),
    sp(0.797, 0.24, 0.05, 'Pink flower', 'A single bloom stands out vividly against the hazy blue mountains.'),
    sp(0.523, 0.72, 0.05, 'Bracelet', 'A broad gold band circles her wrist above fingers adorned with rings.'),
], ['Cleveland Museum of Art: Countess Széchenyi', 'https://clevelandart.org/art/1988.57'])
A('CMA124080', 'Portrait of Mary Wise', 'A woman rests her cheek on one finger and looks out thoughtfully.\nThomas Gainsborough painted this oval portrait about 1774, shortly after settling in London. Her tall powdered hairstyle was then the height of fashion. Thin, fluid strokes suggest the gauzy veil, gold trimmings and pearls without spelling out every thread.', [
    sp(0.391, 0.334, 0.07, 'Thoughtful face', 'A slight smile and dark eyes give her a reflective air.'),
    sp(0.29, 0.553, 0.05, 'Gold bracelet', 'A broad band of gold gleams at the wrist of the raised arm.'),
    sp(0.403, 0.083, 0.08, 'High hair', 'Her piled and powdered hair is decorated with touches of gold.'),
], ['Cleveland Museum of Art: Portrait of Mary Wise', 'https://clevelandart.org/art/1944.82'])
A('CMA142559', 'Saint Catherine of Siena and the Beggar', 'A saint gives her cloak to a ragged beggar beneath a row of arches.\nGiovanni di Paolo painted small lively scenes like this in Siena in the 1460s. The story appears twice within one setting: at the right Catherine hands over the garment, and at the left she kneels as Christ shows it to her in a vision.', [
    sp(0.89, 0.417, 0.07, 'Beggar', 'The thin man in rags holds out his hand to receive the gift.'),
    sp(0.207, 0.417, 0.07, 'Vision', 'Christ appears among golden rays and holds up the dark cloak.'),
    sp(0.683, 0.334, 0.06, 'Saint Catherine', 'Her golden halo and white habit stand out against the grey stone.'),
], ['Cleveland Museum of Art: Saint Catherine of Siena and the Beggar', 'https://clevelandart.org/art/1966.3'])
A('CMA142384', 'Saint Catherine Invested with the Dominican Habit', 'A kneeling girl in white reaches up to receive her habit from heaven.\nGiovanni di Paolo painted this small predella panel in Siena during the 1460s. Saint Dominic leans from a golden burst with other holy founders, holding out the black and white clothing. The plain room and tiled floor make the vision seem close and real.', [
    sp(0.278, 0.188, 0.07, 'Saint Dominic', 'He bends down from the golden cloud to offer the garments.'),
    sp(0.621, 0.464, 0.07, 'Catherine', 'She kneels on the tiles with her hands raised in eager acceptance.'),
    sp(0.185, 0.71, 0.08, 'Altar', 'A table draped in white and patterned red stands at the left.'),
], ['Cleveland Museum of Art: Saint Catherine Invested with the Dominican Habit', 'https://clevelandart.org/art/1966.2'])
A('CMA122341', 'Portrait of the Marquise d’Aguirandes', "A woman in a flowered silk gown holds a fan and an open book.\nFrançois-Hubert Drouais was a favourite portraitist of French court society. Painted in 1759, this picture delights in textures: lace ruffles, ribbons, a plump rose cushion and a gilded chair. The sitter's powdered hair and flowers complete an image of refined leisure.", [
    sp(0.452, 0.292, 0.06, 'Face', 'Pale skin and rouged cheeks follow the taste of the period.'),
    sp(0.787, 0.522, 0.07, 'Open book', 'She keeps a place in the volume resting on a soft cushion.'),
    sp(0.297, 0.814, 0.06, 'Folded fan', 'Her hand lowers a delicate fan against the rich fabric.'),
], ['Cleveland Museum of Art: Portrait of the Marquise d’Aguirandes', 'https://clevelandart.org/art/1942.638'])
A('CMA138369', 'Mademoiselle Alexandrine-Julie de la Boutraye', 'A young woman in a white dress turns her eyes aside within an oval.\nEugène Delacroix is best known for vast and stormy scenes, yet he also painted intimate portraits. Made in the early 1830s, this one is quiet and direct. Glossy dark curls, a long chain and a soft brown background frame her reflective face.', [
    sp(0.446, 0.386, 0.07, 'Averted eyes', 'Her sidelong glance gives the portrait a dreamy and private mood.'),
    sp(0.46, 0.23, 0.06, 'Hair knot', 'The high twisted coil was a fashionable style of the time.'),
    sp(0.407, 0.835, 0.06, 'Long chain', 'A dark beaded chain hangs down over the white bodice.'),
], ['Cleveland Museum of Art: Mademoiselle Alexandrine-Julie de la Boutraye', 'https://clevelandart.org/art/1962.3'])
A('CMA139730', 'Portrait of a Man', 'A young nobleman in black looks past us with his hands quietly crossed.\nThe unknown painter worked in northeastern France or the Burgundian lands in the late fifteenth century. A long dark hood, gold chains and a sword with a round pommel indicate high rank. The deep green ground makes the pale face and hands stand out.', [
    sp(0.515, 0.188, 0.07, 'Face', 'Sharp features and a distant look give him a reserved dignity.'),
    sp(0.692, 0.553, 0.04, 'Sword pommel', 'The round gilded knob marks the weapon carried at his side.'),
    sp(0.724, 0.95, 0.06, 'Hands', 'His folded hands emerge from bright red cuffs at the bottom.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1963.503'])
A('CMA105224', 'The Ghost Story', 'A circle of Dutch women and a child listen closely beside their spinning wheels.\nWalter MacEwen was an American painter who spent much of his career in Europe and often worked in the Netherlands. Painted in 1887, the scene shows work pausing while one woman tells a tale. White caps, red dresses and bright windows fill the room.', [
    sp(0.356, 0.432, 0.08, 'Storyteller', 'A woman in red leans forward and gestures as she speaks.'),
    sp(0.529, 0.544, 0.05, 'Child', 'A little girl stands among them, held still by the tale.'),
    sp(0.264, 0.736, 0.07, 'Spinning wheel', 'The idle wooden wheel stands on the floor before the group.'),
], ['Cleveland Museum of Art: The Ghost Story', 'https://clevelandart.org/art/1923.416'])
A('CMA159501', 'Landscape with Peasants Dancing', 'Villagers dance and drink outside an inn beneath a wide cloudy sky.\nDavid Teniers the Younger was celebrated in Flanders for cheerful scenes of country life. In this panel of the later 1640s the merrymakers fill only a small corner, leaving room for a stream, clumps of trees and a turreted house on the hill.', [
    sp(0.163, 0.876, 0.07, 'Dancers', 'A small knot of villagers skips and watches beside the inn.'),
    sp(0.671, 0.535, 0.05, 'Turreted house', 'A country mansion with a little tower rises above the trees.'),
    sp(0.773, 0.195, 0.1, 'Rolling weather', 'Great billowing clouds are brushed freely across the open sky.'),
], ['Cleveland Museum of Art: Landscape with Peasants Dancing', 'https://clevelandart.org/art/1996.271'])
A('CMA119701', 'Portrait of a Man', 'A young man in a black cap turns his head against a brilliant blue ground.\nBartolomeo Veneto worked in the courts and cities of northern Italy in the early sixteenth century. His portraits are crisp and elegant. Long straight hair, a pink garment with fine stitching and a cool sidelong stare make this sitter seem poised and watchful.', [
    sp(0.396, 0.295, 0.07, 'Sidelong stare', 'His narrowed eyes meet the viewer with a cool and guarded look.'),
    sp(0.5, 0.136, 0.08, 'Black cap', 'A round badge decorates the soft velvet hat. It tilts jauntily.'),
    sp(0.5, 0.741, 0.07, 'Pink garment', 'A pale band and ties brighten the front of his costume.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1940.539'])
A('CMA141328', 'Count Jean-Antoine Chaptal', 'A statesman in dark robes pauses over his papers with a quill in hand.\nAntoine-Jean Gros, a pupil of David, painted this portrait in 1824. Chaptal was a chemist who became a minister and helped to reorganise French industry and learning. Fur, medals and embroidery record his honours, while the steady face suggests an active mind.', [
    sp(0.538, 0.209, 0.07, 'Face', 'Grey hair and alert eyes convey long experience in public life.'),
    sp(0.229, 0.553, 0.05, 'Quill', 'He holds a pen above the page as if interrupted at work.'),
    sp(0.767, 0.689, 0.06, 'Resting hand', 'His other hand settles on the arm of the gilded chair.'),
], ['Cleveland Museum of Art: Count Jean-Antoine Chaptal', 'https://clevelandart.org/art/1964.54'])
A('CMA122158', 'Portrait of a Woman', 'A young woman in black and gold stands out against a vivid blue background.\nCorneille de Lyon, born in the Netherlands, made small portraits for the French court and the merchants of Lyon. Painted about 1540, this one shows his delicate touch: smooth skin, a jewelled headdress and strings of pearls are all finely observed.', [
    sp(0.429, 0.292, 0.07, 'Face', 'Her pale features are modelled with very gentle shading. It is serene.'),
    sp(0.441, 0.104, 0.06, 'Headdress', 'A band of pearls and jewels holds back her auburn hair.'),
    sp(0.453, 0.814, 0.06, 'Pearls', 'A long looped strand crosses the dark velvet of her bodice.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1942.48'])
A('CMA163040', 'Polyhymnia, Muse of Eloquence', 'A woman in golden drapery stretches out both arms as if addressing a crowd.\nCharles Meynier painted this muse of speech in 1800 as part of a set devoted to the arts. Behind her stands a bust of the Greek orator Demosthenes. The clear outlines and antique furnishings show the severe classical taste of the period.', [
    sp(0.433, 0.244, 0.06, 'Face', 'She gazes out with the fixed intensity of a public speaker.'),
    sp(0.729, 0.334, 0.08, 'Outstretched arms', 'Both arms extend in a grand gesture borrowed from ancient oratory.'),
    sp(0.334, 0.094, 0.05, 'Bust of Demosthenes', 'The carved head on its pillar recalls a famous speaker of Athens.'),
], ['Cleveland Museum of Art: Polyhymnia, Muse of Eloquence', 'https://clevelandart.org/art/2003.6.1'])
A('CMA97176', 'Portrait of a Man', 'An older man in a red hood sits quietly before a green cloth.\nThis portrait was painted in Provence about 1450 by an artist whose name is unknown. The lined face is described with unusual honesty, and the boxes and jar on the shelves behind suggest a study or workshop belonging to a man of substance.', [
    sp(0.426, 0.397, 0.07, 'Weathered face', 'Wrinkles, heavy lids and a firm mouth are closely observed.'),
    sp(0.247, 0.626, 0.08, 'Red hood', 'The long scarlet cloth falls in broad folds around his shoulders.'),
    sp(0.934, 0.188, 0.05, 'Jar', 'A small vessel stands on the ledge in the upper corner.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1916.811'])
A('CMA129219', 'Saint Nicholas of Bari', 'A bishop in a splendid cope stands on a narrow gilded panel.\nCarlo Crivelli, a Venetian who worked in the Marches, loved ornament and crisp line. Painted in 1472 for an altarpiece, Saint Nicholas carries three golden balls on a book, recalling the dowries he secretly gave to three poor sisters.', [
    sp(0.5, 0.094, 0.06, 'Stern face', 'The saint turns in profile with a furrowed and searching look.'),
    sp(0.656, 0.344, 0.04, 'Golden balls', 'Three round shapes on the book are the emblem of his charity.'),
    sp(0.344, 0.584, 0.07, 'Embroidered cope', 'His heavy cloak is patterned with gold thread and jewel-like borders.'),
], ['Cleveland Museum of Art: Saint Nicholas of Bari', 'https://clevelandart.org/art/1952.111'])
A('CMA146446', 'Portrait of a Woman', 'A woman in black and rose sits sideways in a wicker chair.\nEdmond Aman-Jean was a friend of Seurat who became known for dreamy images of women. In this work of about 1891 the muted grey wall, a small picture pinned at the left and a few stems of foliage create a hushed, decorative harmony.', [
    sp(0.631, 0.237, 0.07, 'Profile', 'She looks away with a faint smile and seems absorbed in thought.'),
    sp(0.071, 0.431, 0.05, 'Small picture', "A little print hangs on the wall above the painter's signature."),
    sp(0.814, 0.668, 0.08, 'Wicker chair', 'Curving strands of cane are sketched around her dark sleeve.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1972.120'])
A('CMA125236', 'View of Lake Pepin, Minnesota', 'A broad lake lies between low bluffs under a sky of soft clouds.\nRobert S. Duncanson was an African American landscape painter based in Cincinnati who won praise at home and abroad. Painted in 1862 after a journey north, this view of a widening on the Mississippi offers a calm vision of open country.', [
    sp(0.305, 0.502, 0.06, 'Lake', 'The pale water stretches away into the hazy distance. Nothing disturbs it.'),
    sp(0.834, 0.557, 0.07, 'Bluffs', 'Long rounded cliffs line the far side of the valley.'),
    sp(0.244, 0.817, 0.06, 'Dark trees', 'A clump of foliage anchors the foreground at the lower left.'),
], ['Cleveland Museum of Art: View of Lake Pepin, Minnesota', 'https://clevelandart.org/art/1947.198'])
A('CMA122166', 'A Boy in a Red-Lined Cloak', 'A boy with tousled hair turns to look over his shoulder.\nJean-Honoré Fragonard was famous for the speed and freshness of his brush. In this small panel of the 1780s, a few warm strokes shape the rosy cheeks, while the white collar and red lining of the cloak are dashed in with great freedom.', [
    sp(0.502, 0.344, 0.08, 'Fresh face', 'Bright eyes and pink cheeks give the child a lively presence.'),
    sp(0.407, 0.595, 0.07, 'White collar', 'Thick loose strokes of paint describe the turned linen. It catches light.'),
    sp(0.244, 0.73, 0.07, 'Red lining', 'A flash of warm colour shows inside the heavy cloak.'),
], ['Cleveland Museum of Art: A Boy in a Red-Lined Cloak', 'https://clevelandart.org/art/1942.49'])
A('CMA135518', 'At the Café', 'Figures sit in a crowded café that glows with red and gold patterns.\nÉdouard Vuillard belonged to the Nabis, young painters who treated the picture as a flat decorative surface. Here, in the late 1890s, customers, mirrors and patterned walls merge into one another, so that the scene reveals itself only gradually.', [
    sp(0.289, 0.658, 0.07, 'Seated figure', 'A dark shape bends over the table among the glasses.'),
    sp(0.614, 0.249, 0.08, 'Mirror', 'The tall glass reflects further people and hanging lights. They blur softly.'),
    sp(0.723, 0.835, 0.06, 'Red dishes', 'Small bright touches along the table catch the eye in the gloom.'),
], ['Cleveland Museum of Art: At the Café', 'https://clevelandart.org/art/1958.57'])
A('CMA101461', 'Portrait of My Daughter Alice', 'A little girl in a long pale dress and bonnet stands beside a piano.\nWilliam Merritt Chase often painted his children in the rich surroundings of his home. This work of about 1895 dresses his eldest daughter in old-fashioned costume. Red drapery, candlesticks and a framed picture set off the delicate whites.', [
    sp(0.583, 0.282, 0.05, 'Bonnet', "A pink cap frames the child's face as she turns away."),
    sp(0.709, 0.626, 0.09, 'Long dress', 'Fluid strokes of cream and pink describe the shimmering fabric.'),
    sp(0.425, 0.115, 0.07, 'Framed picture', 'A small portrait in a gold frame hangs on the wall.'),
], ['Cleveland Museum of Art: Portrait of My Daughter Alice', 'https://clevelandart.org/art/1920.254'])
A('CMA95288', 'The Blessed Mother', 'A young mother with a halo sits holding her baby in a blossoming orchard.\nGeorge Hitchcock was an American painter who settled in the Netherlands and was praised for his light-filled fields. In 1892 he placed the Virgin in a Dutch spring, with a windmill beyond, a goat at a trough and a single red tulip.', [
    sp(0.462, 0.334, 0.06, 'Halo', 'A faint ring around her white veil quietly marks her as holy.'),
    sp(0.804, 0.459, 0.06, 'White goat', 'The animal lowers its head to feed beside the bench.'),
    sp(0.476, 0.866, 0.04, 'Red tulip', 'One bright flower stands out among the grass and daisies.'),
], ['Cleveland Museum of Art: The Blessed Mother', 'https://clevelandart.org/art/1916.1057'])
A('CMA137335', 'Portrait of a Woman', 'A woman in a white headdress holds a string of red prayer beads.\nThe artist known as the Master of the Holy Kinship worked in Cologne around the end of the fifteenth century. A diamond-patterned cloth behind her, the transparent veil and the coral beads are rendered with care and speak of both devotion and prosperity.', [
    sp(0.464, 0.344, 0.07, 'Serious face', 'Her steady eyes and closed lips convey quiet piety. She seems composed.'),
    sp(0.359, 0.835, 0.07, 'Prayer beads', 'Red beads and medals pass between her fingers. She counts her prayers.'),
    sp(0.673, 0.146, 0.07, 'Sheer veil', 'The fine linen lets the patterned background show through. It is finely painted.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1962.259'])
A('CMA95183', 'Capri Lace Maker', 'A young woman sits sideways on a chair, intent on her needlework.\nGeorge Butler was an American painter who lived for many years in Italy. This picture of 1884 shows a woman of the island of Capri making lace. Her white sleeves and blue skirt glow against the brown wall, and a green jug stands below.', [
    sp(0.411, 0.167, 0.06, 'Bent head', 'She lowers her eyes and concentrates on the delicate thread.'),
    sp(0.514, 0.344, 0.05, 'Working hands', 'The lace grows between her fingers and trails into her lap.'),
    sp(0.452, 0.783, 0.07, 'Green jug', 'A glazed pottery vessel rests on the floor beside the chair.'),
], ['Cleveland Museum of Art: Capri Lace Maker', 'https://clevelandart.org/art/1915.76'])
A('CMA150079', 'Still Life with Asparagus', 'Bundles of white asparagus lie on an earthenware dish beside a green jug.\nPhilippe Rousseau was a French painter admired for still lifes and animals. In this canvas of about 1880 the pale stalks gleam against a dark ground. The simple kitchen objects are painted with a quiet seriousness that recalls earlier masters such as Chardin.', [
    sp(0.702, 0.407, 0.09, 'Tied bundle', 'The upright spears are bound together with a thin brown tie.'),
    sp(0.447, 0.63, 0.07, 'Loose stalks', 'Several stems spill across the rim of the broad dish.'),
    sp(0.488, 0.278, 0.07, 'Green jug', 'Highlights on the dark glass show its rounded shape and handle.'),
], ['Cleveland Museum of Art: Still Life with Asparagus', 'https://clevelandart.org/art/1980.284'])
A('CMA122334', 'Portrait of a Monk', 'A tonsured monk in a black habit prays with his palms pressed together.\nThis panel of the early sixteenth century comes from the circle of Gerard David, the leading painter of Bruges. Stone columns frame a view of towers and trees, and an open book lies before him. It was probably one wing of a devotional pair.', [
    sp(0.441, 0.271, 0.08, 'Face', "The monk's calm eyes and shaven crown are carefully observed."),
    sp(0.343, 0.689, 0.06, 'Praying hands', 'His slender hands meet in a gesture of steady devotion.'),
    sp(0.333, 0.151, 0.07, 'Church spire', 'A tall pointed building rises in the landscape behind him.'),
], ['Cleveland Museum of Art: Portrait of a Monk', 'https://clevelandart.org/art/1942.632'])
A('CMA173240', 'Portrait of a Woman', 'A woman in deep green satin looks out from a painted oval.\nJohn Smibert, born in Scotland, settled in Boston and became the most accomplished portrait painter in the colonies of his day. This work of about 1734, perhaps showing Judith Colman Bulfinch, gives its sitter a solid presence and a glossy gown.', [
    sp(0.483, 0.24, 0.07, 'Direct look', 'Her level gaze and firm mouth suggest a composed character.'),
    sp(0.331, 0.438, 0.05, 'Long curl', 'A lock of brown hair falls over one shoulder. It curls softly.'),
    sp(0.254, 0.689, 0.08, 'Green satin', 'Broad highlights show the sheen of the gathered sleeve. The cloth shines.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1920.3919'])
A('CMA150038', 'Châteauvieux-sur-Suran', 'A ruined stronghold crowns a wooded hill above a quiet river.\nAntoine-Claude Ponthus-Cinier was a landscape painter from Lyon who studied in Italy. Painted in 1848, this view of a village in eastern France is bathed in clear evening light. A tiny figure by the water gives scale to the rocks and trees.', [
    sp(0.407, 0.313, 0.07, 'Ruins', 'Broken walls and a tower stand out against the pale sky.'),
    sp(0.346, 0.81, 0.04, 'Small figure', "A person in a light shirt stands at the water's edge."),
    sp(0.773, 0.853, 0.07, 'River', 'Still patches of water catch the light among the dark banks.'),
], ['Cleveland Museum of Art: Châteauvieux-sur-Suran', 'https://clevelandart.org/art/1980.251'])
A('CMA121261', 'The Violin Player', 'A young woman in a pale pink dress holds a violin across her lap.\nJames McNeill Whistler, an American working in London and Paris, liked to compare painting with music. In this work of the early 1890s thin veils of paint let the figure emerge softly from shadow, as if heard rather than described.', [
    sp(0.474, 0.25, 0.06, 'Face', 'Her features appear gently out of the surrounding dark tones.'),
    sp(0.474, 0.814, 0.07, 'Violin', 'The warm red-brown instrument rests sideways across her knees. It lies silent.'),
    sp(0.3, 0.543, 0.06, 'Pink dress', 'Loose washes of rose and grey suggest the light fabric.'),
], ['Cleveland Museum of Art: The Violin Player', 'https://clevelandart.org/art/1942.1133'])
A('CMA97152', 'Procession of the Magi', 'Riders in turbans and armour wind past a walled city on their way.\nThis panel is attributed to Bernardo Parentino, a painter active in northern Italy in the late fifteenth century. It shows the wise men travelling with their train. Prancing horses, rich costumes and pale towers under a dark sky make the journey a courtly pageant.', [
    sp(0.410, 0.685, 0.07, 'White horse', 'A rider in a blue cloak sits astride a pale stepping mount.'),
    sp(0.671, 0.152, 0.08, 'City walls', 'Round towers and battlements rise at the upper right. They look formidable.'),
    sp(0.264, 0.515, 0.07, 'Armoured knight', 'A figure in shining plate rides among the leading group.'),
], ['Cleveland Museum of Art: Procession of the Magi', 'https://clevelandart.org/art/1916.790'])
A('CMA144976', 'Self-Portrait', 'A bald man with a moustache looks straight out from loosely brushed shadows.\nAbbott Thayer painted this likeness of himself in 1920, near the end of his life. Known for idealised figures and for studies of animal camouflage, he here leaves the lower edges rough, concentrating all his effort on the searching face.', [
    sp(0.494, 0.25, 0.07, 'Intense eyes', 'He studies himself with an unsparing and troubled gaze. He seems weary.'),
    sp(0.494, 0.48, 0.04, 'Knotted tie', 'A dark tie with a small ornament closes the white collar.'),
    sp(0.39, 0.835, 0.08, 'Unfinished edge', 'Bare sweeps of paint dissolve the lower part of the coat.'),
], ['Cleveland Museum of Art: Self-Portrait', 'https://clevelandart.org/art/1970.17'])
A('CMA130162', 'Portrait of a Woman', 'A young woman in an orange hood and blue cloak lifts her chin.\nGiovanni Domenico Tiepolo, son of the great Giambattista, painted this head in the 1760s, around the years the family worked in Spain. Creamy strokes capture the brocade bodice and the flower in her hair with a light and confident touch.', [
    sp(0.45, 0.282, 0.07, 'Face', 'Large eyes and small red lips give her a doll-like charm.'),
    sp(0.681, 0.292, 0.06, 'Orange hood', 'The bright lining glows as it frames her head and neck.'),
    sp(0.463, 0.897, 0.06, 'Brocade bodice', 'Thick dabs of paint suggest embroidery in silver and gold.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1952.541'])
A('CMA135323', 'White Mare', 'A white horse stands in profile against a patch of grey on red.\nWinslow Homer made this small oil study about 1868, soon after his time recording the American Civil War. The background is left only partly covered, so the dark reddish ground frames the animal and shows how the artist built up his paint.', [
    sp(0.834, 0.453, 0.06, 'Head', 'The mare lowers her nose and seems to be dozing.'),
    sp(0.214, 0.637, 0.07, 'Tail', 'Long pale strands hang down toward the ground behind her.'),
    sp(0.905, 0.804, 0.07, 'Bare ground', 'The deep red underlayer remains visible around the sketch. It warms the scene.'),
], ['Cleveland Museum of Art: White Mare', 'https://clevelandart.org/art/1958.33'])
A('CMA115050', 'Storm Clouds', 'A sandy shore curves toward a far point beneath heavy grey clouds.\nJohn Henry Twachtman was one of the most original American landscape painters. In this early work of 1880 he used broad, loaded strokes learned in Munich and Venice. The dark green water and pale beach capture the hush before rough weather.', [
    sp(0.595, 0.351, 0.04, 'Sailing boat', 'A tiny white sail stands out against the darkening water.'),
    sp(0.468, 0.64, 0.08, 'Beach', 'Sweeping strokes of cream and grey form the curving sand.'),
    sp(0.773, 0.135, 0.09, 'Banked grey', 'Thick banks of grey roll across the upper part of the sky.'),
], ['Cleveland Museum of Art: Storm Clouds', 'https://clevelandart.org/art/1935.217'])
A('CMA128371', 'The Pond at the Entrance of the Woods', 'Evening light glows through a gap between dark masses of trees.\nCamille Corot painted woodland ponds many times in his later years, working from memory as much as from nature. Feathery leaves, soft edges and muted greens and golds create a mood of reverie in which a small animal waits by the water.', [
    sp(0.551, 0.601, 0.08, 'Glowing gap', 'Warm yellow sky shows through the opening beyond the pond.'),
    sp(0.186, 0.755, 0.05, 'Pale animal', 'A small white creature stands quietly in the grass. It seems alert.'),
    sp(0.051, 0.945, 0.05, "Painter's name", "The painter's name is written in capitals near the lower corner."),
], ['Cleveland Museum of Art: The Pond at the Entrance of the Woods', 'https://clevelandart.org/art/1951.330'])
A('CMA152265', 'Construction Site in Amsterdam', 'Labourers push barrows in single file across a snowy building site.\nGeorge Hendrik Breitner was the great painter of everyday Amsterdam around 1900 and often worked from his own photographs. Here the dark figures, muddy trenches and gabled houses under snow show a city being rebuilt, handled with vigorous, sober brushwork.', [
    sp(0.529, 0.641, 0.08, 'Workers', 'A line of men wheels loads along planks through the snow.'),
    sp(0.244, 0.191, 0.08, 'Old houses', 'Steep snowy roofs and tall chimneys rise behind the site.'),
    sp(0.305, 0.914, 0.08, 'Excavation', 'Dark trenches and timbers cut across the white foreground. Work goes on.'),
], ['Cleveland Museum of Art: Construction Site in Amsterdam', 'https://clevelandart.org/art/1985.145'])
A('CMA124091', 'Portrait of a Woman', 'A young woman in black with full white sleeves sits with clasped hands.\nThis portrait of about 1518 comes from the circle of Andrea del Sarto, the leading painter in Florence after Raphael left the city. Soft shading models her face, while the crisp folds of linen and red cuffs give the composition weight and colour.', [
    sp(0.487, 0.219, 0.07, 'Face', 'A faint smile and sidelong glance give her quiet charm.'),
    sp(0.278, 0.772, 0.09, 'White sleeve', 'Large angular folds of linen catch the strongest light. It billows.'),
    sp(0.794, 0.845, 0.05, 'Hands', 'Her fingers meet at the waist, with a small ring visible.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1944.92'])

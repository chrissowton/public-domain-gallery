# Batch 163: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA150016', 'Portrait of Jean Léglise', "A stout man with a sweeping moustache stands against a warm brown ground, one hand in his pocket and the other on his coat.\nJean Léglise was mayor of a small town near Bayonne and a timber merchant who grew rich when the railway was built. Léon Bonnat, who also painted the sitter's wife, gives him a frank and solid presence.", [
    sp(0.513, 0.271, 0.09, 'Frank gaze', 'Dark eyes under heavy brows meet the viewer with calm self-confidence.'),
    sp(0.689, 0.647, 0.07, 'Hand on coat', 'Strong light falls on the thick fingers resting against his dark jacket.'),
    sp(0.461, 0.699, 0.08, 'Watch chain', 'A looped gold chain glints across the waistcoat and signals comfortable prosperity.'),
], ['Cleveland Museum of Art: Portrait of Jean Léglise', 'https://clevelandart.org/art/1980.232'])
A('CMA74228', 'Fishmarket at Dieppe', 'Crowds swarm around the fish market on the quay at Dieppe while ships and smoke fill the harbour behind.\nCamille Pissarro painted a series of views of this port in the summer of 1902. Looking down from a high window, a method the Impressionists used for modern towns, he builds the bustle from small bright touches.', [
    sp(0.468, 0.812, 0.12, 'The crowd', 'Hundreds of tiny dabs make a moving mass of buyers and sellers.'),
    sp(0.183, 0.66, 0.11, 'Market hall', 'A small building with a wide arched doorway anchors the left side.'),
    sp(0.895, 0.634, 0.09, 'Ships', 'Dark masts and hulls crowd the edge of the harbour at the right.'),
], ['Cleveland Museum of Art: Fishmarket at Dieppe', 'https://clevelandart.org/art/2020.113'])
A('CMA130132', 'Christ with Joseph of Arimathea', 'Joseph of Arimathea holds up the lifeless body of Christ against a sky heaped with clouds.\nAfter the Crucifixion, Joseph asked to bury Jesus in his own tomb. Giovanni Girolamo Savoldo strips away the setting and brings just two large figures to the front, so that the moment of mourning feels close and still.', [
    sp(0.193, 0.132, 0.08, 'Christ’s face', "His head tips back with closed eyes, resting against his mourner's shoulder."),
    sp(0.325, 0.132, 0.07, 'Joseph', 'The bearded man looks out gravely as he supports the heavy body.'),
    sp(0.468, 0.621, 0.12, 'White cloth', 'A broad sheet with sharp folds drapes over the stone ledge.'),
], ['Cleveland Museum of Art: Christ with Joseph of Arimathea', 'https://clevelandart.org/art/1952.512'])
A('CMA151969', 'Mary Walker Waugh', "An elderly woman in black lace sits upright in a red armchair and looks steadily out.\nShe was the mother-in-law of William Holman Hunt, painted shortly after the death of her daughter, the artist's wife, following childbirth. The dark dress and serious face carry the weight of that loss with minute, unsparing detail.", [
    sp(0.43, 0.282, 0.09, 'Grave face', "Every line of the sitter's features is recorded with close, patient attention."),
    sp(0.47, 0.543, 0.11, 'Lace', 'Intricate black and white openwork is painted thread by thread.'),
    sp(0.658, 0.897, 0.09, 'Resting hands', 'Her hands lie quietly together at the bottom of the picture.'),
], ['Cleveland Museum of Art: Mary Walker Waugh', 'https://clevelandart.org/art/1984.41'])
A('CMA150054', 'Landscape at Saint-André, near Marseilles', 'A pale track winds between rocky cliffs and sparse trees towards a distant strip of sea.\nPaul Guigou aimed to record the Mediterranean south exactly as he saw it. The clear, hard sunlight floods the stone and dry greenery, and a small figure on the path gives the valley its scale.', [
    sp(0.132, 0.465, 0.12, 'Limestone cliffs', 'Pale rock faces rise at the left, sharply lit by the sun.'),
    sp(0.539, 0.744, 0.06, 'Walker', 'A tiny figure in red stands out on the dusty path.'),
    sp(0.895, 0.496, 0.11, 'Framing trunks', 'Tall slender trunks and leafy boughs frame the right side of the open valley.'),
], ['Cleveland Museum of Art: Landscape at Saint-André, near Marseilles', 'https://clevelandart.org/art/1980.265'])
A('CMA135173', 'The Brook', 'Trees arch over a quiet stream in a dense weave of green, blue and ochre patches.\nPaul Cézanne showed with the Impressionists but did not share their wish to catch passing effects of light. In this view of the Arc valley he builds lasting balance out of blocks of colour and leaning trunks.', [
    sp(0.122, 0.422, 0.1, 'Leaning trunk', 'A strong diagonal tree cuts in from the left and steadies the design.'),
    sp(0.447, 0.674, 0.13, 'Blocks of colour', 'Flat strokes of blue and cream lie across the surface of the brook.'),
    sp(0.488, 0.169, 0.13, 'Foliage', 'Slanting patches of green merge the leaves into one patterned screen.'),
], ['Cleveland Museum of Art: The Brook', 'https://clevelandart.org/art/1958.20'])
A('CMA173167', 'Winding Yarn (Interior of a Nantucket Kitchen)', 'By a great brick fireplace, a young man holds a skein while a woman across the room winds it into a ball.\nEastman Johnson painted this kitchen on Nantucket Island. Winding yarn was then a familiar, slightly comic sign of courtship, and the polite distance between the pair adds to the gentle humour.', [
    sp(0.783, 0.584, 0.09, 'Young man', 'Seated with legs stretched out, he holds the loop of yarn taut.'),
    sp(0.183, 0.673, 0.09, 'Winder', 'The woman in a white apron draws the thread into her hands.'),
    sp(0.569, 0.509, 0.12, 'Fireplace', 'Jars and vessels line the mantel above the deep opening of the brick hearth.'),
], ['Cleveland Museum of Art: Winding Yarn (Interior of a Nantucket Kitchen)', 'https://clevelandart.org/art/1915.682'])
A('CMA135214', 'The Troubadour', 'A poet in tights and a loose tunic throws back their head and sings to a stringed instrument.\nThe wandering medieval entertainer was a favourite subject in nineteenth-century France, linked with chivalry and courtly love. Honoré Daumier sketches the figure in nearly grey tones with vigorous, open brushwork. Loose strokes suggest a performance in full flow.', [
    sp(0.439, 0.157, 0.08, 'Raised head', 'Chin lifted and mouth open, the singer pours out a song.'),
    sp(0.611, 0.355, 0.09, 'Instrument', "The curved lute is held high across the performer's chest."),
    sp(0.376, 0.71, 0.1, 'Long legs', 'A few dark outlines shape the elegant, swaying stance of the slender legs.'),
], ['Cleveland Museum of Art: The Troubadour', 'https://clevelandart.org/art/1958.23'])
A('CMA84745', 'Bridge at Poissy', 'A fashionably dressed pair share a boat on the Seine beneath leaning trees and a stone bridge.\nErnest Meissonier was famous for small historical scenes, so this fresh view of modern leisure is a surprise. Poissy lies north-west of Paris, within easy reach of city dwellers looking for a day by the water.', [
    sp(0.420, 0.606, 0.07, 'The boating party', 'A man in a white shirt and a woman in pale dress share the boat.'),
    sp(0.785, 0.337, 0.07, 'Stone arch', 'The old bridge spans the river and glows in the light.'),
    sp(0.225, 0.166, 0.09, 'Overhanging trees', 'Dark leaves arch over the water and shade the near bank.'),
], ['Cleveland Museum of Art: Bridge at Poissy', 'https://clevelandart.org/art/2022.432'])
A('CMA149029', 'Self-Portrait in Rome', 'The painter turns to glance over his shoulder before a dark curtain, with a Roman villa beyond.\nHorace Vernet stands by the Villa Medici, home of the French Academy, which he directed from 1829 to 1835. Palette, brushes and resting stick on the stepladder hint at his work on very large canvases.', [
    sp(0.461, 0.261, 0.08, 'Sideways glance', 'Tousled hair and a lit cigarette give the artist a romantic air.'),
    sp(0.174, 0.783, 0.09, 'Palette and brushes', 'His working tools lie ready on the wooden steps in the foreground.'),
    sp(0.822, 0.386, 0.11, 'Villa Medici', 'Pale towers of the villa rise in the sunlight beyond the stone parapet.'),
], ['Cleveland Museum of Art: Self-Portrait in Rome', 'https://clevelandart.org/art/1977.171'])
A('CMA145473', 'The Kiss of Peace and Justice', 'Two women embrace beside an antique urn in a calm landscape with grazing sheep.\nPeace sets fire to the weapons of war while Justice holds her sword and scales. Laurent de La Hyre illustrates the psalm that says Justice and Peace kissed, a theme that may have carried a political message.', [
    sp(0.193, 0.603, 0.09, 'The embrace', 'Their faces meet tenderly at the centre of the quiet scene.'),
    sp(0.376, 0.316, 0.09, 'Stone urn', 'A carved vase stands on a pedestal that bears a Latin inscription.'),
    sp(0.203, 0.89, 0.08, 'Discarded arms', 'Armour and weapons lie heaped at their feet, no longer needed.'),
], ['Cleveland Museum of Art: The Kiss of Peace and Justice', 'https://clevelandart.org/art/1971.102'])
A('CMA135483', 'Ruins in a Rocky Landscape', 'A tall cliff and the columns of a ruined temple stand above water where herdsmen rest with their cattle.\nSalvator Rosa left Naples for Rome in 1635, where landscape painting was being renewed through light and atmosphere. He soon won fame for views that conjure a rugged yet fertile Italy.', [
    sp(0.244, 0.299, 0.13, 'Rock mass', 'A dark, overhanging cliff of bare rock fills the left side of the view.'),
    sp(0.539, 0.599, 0.09, 'Temple ruin', 'Slender ancient columns still stand and catch the warm light of evening.'),
    sp(0.895, 0.886, 0.07, 'Herdsmen', 'Small figures sit and stand on the rocks beside the stream.'),
], ['Cleveland Museum of Art: Ruins in a Rocky Landscape', 'https://clevelandart.org/art/1958.472'])
A('CMA157158', 'The Healing of Tobit', 'A young man anoints the eyes of his blind father while his mother and an angel look on.\nTobias has returned from a long journey guided by the angel Raphael, bringing a remedy from a great fish. Bernardo Strozzi packs the moving end of the story close to the front, in rich reds and greens.', [
    sp(0.386, 0.425, 0.09, 'Tobit', 'The old man tilts back his head to receive the healing touch.'),
    sp(0.651, 0.268, 0.08, 'Tobias', 'His son reaches out with great care to treat the blind eyes.'),
    sp(0.854, 0.772, 0.09, 'The fish', 'The catch that supplied the cure lies at the lower right.'),
], ['Cleveland Museum of Art: The Healing of Tobit', 'https://clevelandart.org/art/1993.5'])
A('CMA154645', 'Mercury and Argus in a Landscape', 'Two men sit and stand among rocks beside a white cow, high above a wide blue valley.\nJuno had set the many-eyed Argus to guard Io, whom Jupiter loved and who had been turned into a cow. Mercury arrives to lull the watchman, in a scene that Dirck van der Lisse treats mainly as a landscape.', [
    sp(0.671, 0.572, 0.08, 'Mercury and Argus', 'The messenger and the watchman are small figures in the great view.'),
    sp(0.854, 0.545, 0.07, 'Io', 'The white cow stands patiently beside the pair who decide her fate.'),
    sp(0.153, 0.359, 0.08, 'Ruins', 'Crumbling ancient walls crown the top of the steep hill at the left.'),
], ['Cleveland Museum of Art: Mercury and Argus in a Landscape', 'https://clevelandart.org/art/1989.248'])
A('CMA162623', 'Portrait of King Louis XIII of France', 'A boy king stands in pink silk with one hand on his hip before a green curtain.\nLouis XIII was ten years old when Frans Pourbus painted him in 1611, and his mother, Marie de’ Medici, still governed for him. The crowned initials, sash and feathered hat proclaim his rank.', [
    sp(0.493, 0.25, 0.08, 'Young face', 'Above a broad white ruff, the child gazes out with practised dignity.'),
    sp(0.158, 0.442, 0.07, 'Plumed hat', 'His hat rests on a table covered in cloth with crowned letters.'),
    sp(0.422, 0.73, 0.09, 'Pink stockings', 'His slender legs are set apart in a formal court stance.'),
], ['Cleveland Museum of Art: Portrait of King Louis XIII of France', 'https://clevelandart.org/art/2003.225'])
A('CMA142311', 'Portrait of Infante Don Luis de Borbón', 'A nobleman in a silver coat crusted with gold embroidery stands beside a gilded table.\nDon Luis, a younger son of Philip V of Spain, held great church offices before losing them through his love affairs. Banished from court, he became an adventurous patron, especially of Goya. Anton Raphael Mengs records every thread.', [
    sp(0.579, 0.282, 0.08, 'Composed face', 'Under a powdered wig he looks out with mild, attentive eyes.'),
    sp(0.547, 0.501, 0.09, 'Blue sash', 'A broad band of watered silk crosses the glittering coat.'),
    sp(0.193, 0.73, 0.11, 'Gilded table', 'Carved golden scrolls frame the hand that rests on the top.'),
], ['Cleveland Museum of Art: Portrait of Infante Don Luis de Borbón', 'https://clevelandart.org/art/1966.14'])
A('CMA118042', 'The Dock of Deauville', 'Tall masted ships lie along a quiet dock under a sky of broken cloud.\nEugène Boudin returned to harbour scenes throughout his mature years. He was less interested in the work of the port than in a mood of calm, harmony and light, sketched with quick touches and reflected in the still water.', [
    sp(0.8, 0.543, 0.12, 'Tall ship', 'Its web of masts and furled sails rises high against the clouds.'),
    sp(0.335, 0.762, 0.08, 'Moored boats', 'Smaller vessels line the far quay in touches of red and black.'),
    sp(0.49, 0.906, 0.11, 'Reflections', 'Broken strokes carry the sky and hulls down into the water.'),
], ['Cleveland Museum of Art: The Dock of Deauville', 'https://clevelandart.org/art/1939.165'])
A('CMA162295', 'Oedipus at Colonus', 'The blind old king beats his breast while his daughter Antigone sleeps across his knees.\nOedipus had unknowingly killed his father and married his mother, then blinded himself and gone into exile. Fulchran Jean Harriet painted the story, popular in France after the Revolution, with sculptural clarity and dramatic light.', [
    sp(0.438, 0.323, 0.08, 'Oedipus', 'His deeply lined face and clutching hand express bitter and lasting self-reproach.'),
    sp(0.316, 0.595, 0.09, 'Antigone', 'Worn out, the loyal daughter rests her head on her arm.'),
    sp(0.243, 0.15, 0.08, 'Dark bird', 'A black bird flies across the troubled sky like an omen.'),
], ['Cleveland Museum of Art: Oedipus at Colonus', 'https://clevelandart.org/art/2002.3'])
A('CMA148850', 'Portrait of a Woman, Possibly a Novice', 'A young woman in a white veil and finely pleated gown is turned against a black ground.\nThe sitter has long been described as a novice of a Venetian convent, though some scholars now think she was not a nun at all. Jacometto Veneziano models the face and cloth with exquisite precision.', [
    sp(0.37, 0.438, 0.11, 'Wide eyes', 'Pale eyes look sideways from a smooth and softly rounded face.'),
    sp(0.489, 0.188, 0.1, 'White veil', 'The close cap catches a strong light and frames her head.'),
    sp(0.504, 0.835, 0.12, 'Pleated gown', 'Rows of narrow folds in the thin cloth are drawn with remarkable care.'),
], ['Cleveland Museum of Art: Portrait of a Woman, Possibly a Novice', 'https://clevelandart.org/art/1976.9'])
A('CMA128363', 'Villerville Seen from Le Ratier', 'A low, dark shore stretches towards a village on the Normandy coast beneath a huge clouded sky.\nCharles-François Daubigny was a pioneer of painting outdoors and a strong influence on Monet and the Impressionists. This broad, plain view rests on close study of light over land and sea. Sky and tide set the mood.', [
    sp(0.712, 0.624, 0.07, 'Villerville', 'The little town shows as pale specks on the distant headland.'),
    sp(0.58, 0.153, 0.11, 'Storm cloud', 'A heavy grey mass gathers above the middle of the scene.'),
    sp(0.264, 0.829, 0.12, 'Rocky shore', 'Dark weed-covered rocks and pools fill the whole foreground at low tide.'),
], ['Cleveland Museum of Art: Villerville Seen from Le Ratier', 'https://clevelandart.org/art/1951.323'])
A('CMA138430', 'Goat-Girl Sitting beside a Stream in a Forest', 'A young herder rests against a twisting trunk while a goat climbs among the rocks above the water.\nCamille Corot painted this during a summer visit to Lormes in Burgundy, a village known for thick woods and waterfalls. The girl is almost lost in the deep green shade that is the real subject.', [
    sp(0.336, 0.736, 0.07, 'Goat-girl', 'A red cap and pale apron pick her out from the gloom.'),
    sp(0.895, 0.431, 0.07, 'Goat', 'The pale animal stands on the bank at the upper right.'),
    sp(0.142, 0.333, 0.12, 'Trunks', 'Slender and crooked stems weave a screen across the left side.'),
], ['Cleveland Museum of Art: Goat-Girl Sitting beside a Stream in a Forest', 'https://clevelandart.org/art/1962.35'])
A('CMA109507', 'Portrait of Agostino Barbarigo', 'A bearded commander in gleaming armour holds an arrow before a red curtain.\nBarbarigo was second in command of the Venetian fleet at Lepanto in 1571, where he was killed by an arrow in battle against the Ottoman Empire. Paolo Veronese painted him afterwards, holding the emblem of his death.', [
    sp(0.409, 0.313, 0.1, 'Commander’s face', 'A long grey beard and steady eyes give him a grave authority.'),
    sp(0.899, 0.751, 0.07, 'Arrow', 'The slender shaft in his hand recalls how he met his end.'),
    sp(0.378, 0.689, 0.11, 'Armour', 'Polished steel plates reflect the light in broad, liquid strokes of white paint.'),
], ['Cleveland Museum of Art: Portrait of Agostino Barbarigo', 'https://clevelandart.org/art/1928.16'])
A('CMA315934', 'Still Life with Meat, Fish, Vegetables and Fruit', 'Meat, herring, cheese-pale butter, fruit and vegetables are set out on a white cloth with fine dishes.\nJacob van Hulsdonck paints a dream of plenty, from a humble earthenware trencher to costly Chinese porcelain brought by world trade. Each item is given the same crisp, even attention. The dark background makes the colours ring out.', [
    sp(0.234, 0.295, 0.11, 'Basket', 'Artichokes and plums spill from a wicker basket at the back.'),
    sp(0.447, 0.634, 0.1, 'Ham', 'A cut joint shows its pink heart on a large dark dish.'),
    sp(0.681, 0.855, 0.07, 'Porcelain cup', 'A blue and white vessel holds a heap of small red berries.'),
], ['Cleveland Museum of Art: Still Life with Meat, Fish, Vegetables and Fruit', 'https://clevelandart.org/art/2018.258'])
A('CMA145298', 'Winged Fortune', 'A winged figure in flowing rose drapery sweeps forward with one arm raised above her head.\nWilliam Morris Hunt made this study for his mural of Columbus in the State Capitol at Albany. There Fortune stands behind the explorer, guiding the boat, so the figure combines movement with purpose. Loose strokes keep it lively and fresh.', [
    sp(0.702, 0.216, 0.08, 'Calm face', 'Her head tilts down with a steady and thoughtful expression.'),
    sp(0.460, 0.084, 0.09, 'Raised arm', 'Her hand lifts high, catching the billowing fabric and feathers.'),
    sp(0.408, 0.698, 0.12, 'Rose drapery', 'Broad, sketchy strokes of pink suggest thin cloth streaming out in the wind.'),
], ['Cleveland Museum of Art: Winged Fortune', 'https://clevelandart.org/art/1970.54'])
A('CMA124078', 'Pond at Ville-d’Avray', 'Soft trees crowd beside a silvery pond where cattle stand in the shallows.\nCamille Corot painted this view near his family home just west of Paris. In the hazy late manner for which he became loved, study from nature mingles with memory, and the whole scene seems wrapped in quiet grey light.', [
    sp(0.254, 0.276, 0.11, 'Feathery trees', 'Dense, blurred foliage rises in a dark mass at the left.'),
    sp(0.315, 0.828, 0.07, 'Cattle', 'A cow lowers its head to drink from the still water.'),
    sp(0.732, 0.810, 0.07, 'Wading figure', 'A small figure stoops in the shallows and barely disturbs the quiet water.'),
], ['Cleveland Museum of Art: Pond at Ville-d’Avray', 'https://clevelandart.org/art/1944.80'])
A('CMA157334', 'A View of Naples through a Window', "Through a tall open door with gauzy curtains, a balcony looks across Naples to Mount Vesuvius.\nFranz Ludwig Catel, a German working in Rome, travelled south and set the city's most famous sight within a quiet hotel room. The calm interior makes the smoking volcano seem all the more remarkable.", [
    sp(0.455, 0.540, 0.06, 'Vesuvius', 'The volcano sends a thin plume into the otherwise clear sky.'),
    sp(0.412, 0.772, 0.06, 'Dog', 'A dog stands on the balcony, watching the life below.'),
    sp(0.529, 0.209, 0.11, 'Curtains', 'Sheer fabric is looped back and lets the light pour through.'),
], ['Cleveland Museum of Art: A View of Naples through a Window', 'https://clevelandart.org/art/1994.198'])
A('CMA95265', 'Tannhäuser', "Pale nymphs dance and recline around a shadowed man beneath soft trees.\nHenri Fantin-Latour took his subject from Wagner's opera about a knight torn between earthly and sacred love. Tannhäuser sits apart in the gloom, not wholly joining the revel, and so embodies the struggle. Soft, hazy colour gives the scene the air of a dream or a memory.", [
    sp(0.200, 0.500, 0.09, 'Tannhäuser', 'The dark, brooding knight watches from the left with little joy.'),
    sp(0.692, 0.344, 0.09, 'Dancer', 'A luminous figure lifts her veil at the centre of the revel.'),
    sp(0.895, 0.196, 0.06, 'Tambourine', 'A companion holds the drum aloft to keep the dance going.'),
], ['Cleveland Museum of Art: Tannhäuser', 'https://clevelandart.org/art/1916.1038'])
A('CMA302194', 'Portrait of a Man Holding a Watch', 'A curly-haired man in a wine-coloured gown holds up a small watch beside a stone column.\nThis tiny oval was meant to be held or viewed at close range. The watch often stood for passing time and mortality. Pieter van Slingelandt belonged to the Leiden painters admired for very fine, smooth finish.', [
    sp(0.502, 0.271, 0.08, 'Fresh face', 'Clear eyes and pink cheeks are modelled with minute brushwork.'),
    sp(0.773, 0.755, 0.06, 'Watch', 'He presents the open timepiece between his thumb and fingers.'),
    sp(0.387, 0.624, 0.11, 'Velvet gown', 'Soft, heavy folds gleam in the rich reddish-purple cloth of his gown.'),
], ['Cleveland Museum of Art: Portrait of a Man Holding a Watch', 'https://clevelandart.org/art/2017.105'])
A('CMA294155', 'St. Matthew', 'An angel shows an open scroll to the evangelist, who clasps his hands in awe.\nWilliam Blake experienced visions from childhood, and his feeling for divine inspiration shapes this picture. The two figures press close together inside a glowing arch, as though the words were passing directly between them. Warm colour binds them together.', [
    sp(0.528, 0.146, 0.08, 'Angel', 'Great pale wings rise around the calm face of the heavenly messenger above.'),
    sp(0.181, 0.47, 0.09, 'Scroll', 'The unrolled text is held out for the writer to receive.'),
    sp(0.470, 0.300, 0.09, 'Saint Matthew', 'His bearded head bows and his hands meet in wonder.'),
], ['Cleveland Museum of Art: St. Matthew', 'https://clevelandart.org/art/2017.4'])
A('CMA149665', 'Ruin by the Sea', 'A broken villa and wind-tossed cypresses stand above a dark sea under a stormy sky.\nArnold Böcklin, influenced by the German Romantics, was drawn to dreamlike images that suggest death. A nervous, greenish light flickers across the scene, and a flock of black birds wheels above the walls. The sea lies flat and dark below.', [
    sp(0.555, 0.282, 0.12, 'Broken wall', 'A jagged shell of masonry rises with empty window openings.'),
    sp(0.867, 0.23, 0.1, 'Cypresses', 'Tall dark trees bend in the wind beside the ruin.'),
    sp(0.569, 0.125, 0.08, 'Birds', 'Black wings scatter along the top of the crumbling gable.'),
], ['Cleveland Museum of Art: Ruin by the Sea', 'https://clevelandart.org/art/1979.57'])
A('CMA146724', 'The Denial of Peter', "Soldiers and servants crowd round a fire while an old man throws up his hands in protest.\nAfter the Last Supper, Peter denied knowing Jesus in order to save himself. Peter Wtewael, by whom few works are known, stages the moment with strong firelight, sharp gestures and a soldier's dark back.", [
    sp(0.214, 0.247, 0.08, 'Peter', 'The white-bearded apostle protests that he does not know the man.'),
    sp(0.59, 0.56, 0.11, 'Soldier', 'Seen from behind, a tall figure stands boldly against the blaze.'),
    sp(0.112, 0.297, 0.07, 'Servant girl', 'A young woman leans in and points out the stranger.'),
], ['Cleveland Museum of Art: The Denial of Peter', 'https://clevelandart.org/art/1972.169'])
A('CMA140078', 'La Cervara, the Roman Campagna', 'White cliffs, bare trees and a winding track lead across the countryside near Rome to distant hills.\nCamille Corot lived in Italy from 1825 to 1828 and sketched often around the city. He built this large picture from those outdoor studies, arranging the forms in clear layers that recede into space.', [
    sp(0.244, 0.539, 0.11, 'Cliffs', 'Pale quarried rock catches the sun on the left side.'),
    sp(0.742, 0.794, 0.07, 'Travellers', 'A rider and walkers give a sense of scale to the empty land.'),
    sp(0.895, 0.312, 0.11, 'Tall tree', 'A broad leafy crown rises high against the bright blue sky at the right.'),
], ['Cleveland Museum of Art: La Cervara, the Roman Campagna', 'https://clevelandart.org/art/1963.91'])
A('CMA155941', 'A Musical Company', 'Elegant people gather by a tall window as a woman in red satin sits to make music.\nIn spite of the calm manners, the row of portraits of women on the wall suggests that Jacob Ochtervelt shows a house of ill repute, and music was a familiar hint of romance in Dutch pictures.', [
    sp(0.639, 0.511, 0.07, 'Woman in red', 'Her bowed head and gleaming skirt make her the centre of attention.'),
    sp(0.163, 0.626, 0.1, 'Visitor', 'A man with an embroidered sash leans in from the left.'),
    sp(0.576, 0.23, 0.11, 'Portraits', 'Several framed likenesses of women hang in shadow along the high back wall.'),
], ['Cleveland Museum of Art: A Musical Company', 'https://clevelandart.org/art/1991.23'])
A('CMA84370', 'The Bistro', 'Men in dark coats press around a counter while waiters stretch to serve them.\nFélix Vallotton fills the small picture with rosy faces, raised glasses and flat, sharply outlined shapes, so that one can almost hear the din. The customers seem to have come in from the cold. It is a lively slice of city life.', [
    sp(0.376, 0.537, 0.09, 'Drinker', 'A white-haired man tips back his glass in the very middle.'),
    sp(0.447, 0.125, 0.09, 'Waiter', 'Waiters in black jackets and white shirts bustle about behind the long counter.'),
    sp(0.787, 0.290, 0.09, 'Moustached man', 'A broad grin and black moustache stand out in the crowd.'),
], ['Cleveland Museum of Art: The Bistro', 'https://clevelandart.org/art/2020.114'])
A('CMA171153', 'The Furnace', 'A huge blast furnace towers over snowy rooftops, a bridge and a black river.\nCarl Gaertner, a widely shown Cleveland painter, specialised in the city and its surroundings. Here the industry of its great manufacturing years dominates the town, its red smoke vivid against the winter cold. The houses look tiny beneath it.', [
    sp(0.356, 0.262, 0.11, 'Furnace', 'The dark steel giant rises far above the little houses.'),
    sp(0.712, 0.143, 0.09, 'Red smoke', 'A thick rust-coloured plume streams away across the deep blue winter sky.'),
    sp(0.193, 0.798, 0.07, 'Walkers on the bridge', 'Small dark figures trudge over the snowy bridge on their way towards work.'),
], ['Cleveland Museum of Art: The Furnace', 'https://clevelandart.org/art/2013.66'])
A('CMA83373', 'Woman Ironing', 'A woman in a dark top bends over her ironing in a room built from flat, muted shapes.\nÉdouard Vuillard often watched his mother and sister at work and made a series of such scenes. A thin edge of light touches one side of the face, and the whole design is spare and hushed.', [
    sp(0.270, 0.220, 0.09, 'Lowered head', 'Her eyes are fixed on the task, lost in concentration.'),
    sp(0.407, 0.807, 0.1, 'Ironing table', 'Her hand travels across the pale cloth spread before her.'),
    sp(0.763, 0.672, 0.11, 'Dark square', 'A block of deep colour balances the figure on the right.'),
], ['Cleveland Museum of Art: Woman Ironing', 'https://clevelandart.org/art/2020.119'])
A('CMA163456', 'Harbor of Boston, with the City in the Distance', 'Sailing ships rest on glassy water under a rosy evening sky, with Boston faint on the horizon.\nFitz Henry Lane, the son of a sailmaking and shipbuilding town, rendered hulls and rigging with painstaking accuracy. His great gift was the soft, spreading light that he lets glow across the harbour.', [
    sp(0.753, 0.577, 0.11, 'Square-rigger', 'Every mast, yard and rope of the large vessel is precisely drawn.'),
    sp(0.153, 0.791, 0.08, 'Small boat', 'A low craft with a flag sits close at the left.'),
    sp(0.468, 0.297, 0.13, 'Evening sky', 'Peach and blue merge gently above the hazy distant city.'),
], ['Cleveland Museum of Art: Harbor of Boston, with the City in the Distance', 'https://clevelandart.org/art/2004.35'])
A('CMA134072', 'Sunny Autumn Day', 'Russet and golden trees rise from a shadowed meadow beneath a bright, cloud-filled sky.\nGeorge Inness painted this two years before his death, after a long and prolific career. In his late manner the forms blur and the air seems to glow, turning an ordinary field into something close to a vision.', [
    sp(0.234, 0.201, 0.11, 'Golden crowns', 'Soft rounded masses of autumn leaves glow warmly at the left of the meadow.'),
    sp(0.783, 0.121, 0.09, 'Red foliage', 'A burst of crimson leaves enlivens the upper right corner of the picture.'),
    sp(0.61, 0.805, 0.1, 'Dim meadow', 'Deep greens spread across the foreground, dotted with small flowers.'),
], ['Cleveland Museum of Art: Sunny Autumn Day', 'https://clevelandart.org/art/1956.578'])
A('CMA128394', 'Portrait of a Woman', 'A woman with auburn hair, long neck and black dress looks out with pale, quiet eyes.\nAmedeo Modigliani, born in Livorno, moved to Paris in 1906 and became a key figure of the avant-garde. His portraits, with their subtle colour and graceful elongation, record the women around him. The plain background keeps all attention on her.', [
    sp(0.422, 0.313, 0.09, 'Oval face', 'Simple curving lines draw the nose, lips and almond eyes.'),
    sp(0.407, 0.563, 0.07, 'Long neck', 'The stretched column of the throat is typical of the artist.'),
    sp(0.407, 0.918, 0.07, 'Pendant', 'A small yellow ornament stands out against the dark dress.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1951.358'])
A('CMA142792', 'Wrestlers in a Circus', 'Two heavily built wrestlers lock together on a gaudy mat while dark-coated onlookers crouch behind.\nErnst Ludwig Kirchner was famous for scenes of city life. Loose, rushing strokes and clashing pink, blue and yellow capture the blur of straining bodies and the noise of the show. The crowded view puts us very close to the ring.', [
    sp(0.498, 0.716, 0.14, 'Grappling bodies', 'Pink and blue limbs and torsos twist together into one rounded, struggling mass.'),
    sp(0.651, 0.191, 0.09, 'Spectators', 'Dark figures lean forward to follow every move of the bout.'),
    sp(0.122, 0.549, 0.1, 'Patterned mat', 'Jagged patches of red, green and yellow cover the ring.'),
], ['Cleveland Museum of Art: Wrestlers in a Circus', 'https://clevelandart.org/art/1966.49'])
A('CMA124086', 'Portrait of Maria Kitscher, Frau von Freyberg', "A young woman in black with a white cap, heavy chains and rings holds a folded paper and gloves.\nShe belonged to the court of the Duke of Bavaria, where her Lutheran family later fell from favour. Hans Mielich, who also illustrated the duchess's jewels, paints every ornament precisely. Her dark dress sets off the gold.", [
    sp(0.451, 0.303, 0.09, 'Young face', 'Pink cheeks and a level gaze show a composed young noblewoman.'),
    sp(0.394, 0.553, 0.09, 'Gold chains', "Heavy links and a jewelled collar display her family's standing."),
    sp(0.268, 0.887, 0.09, 'Ringed hands', 'Several rings shine on the fingers that hold her belongings.'),
], ['Cleveland Museum of Art: Portrait of Maria Kitscher, Frau von Freyberg', 'https://clevelandart.org/art/1944.88'])
A('CMA173631', 'Fort George Island, Florida', 'Palms crown a sandy bluff above a beach where small figures walk near a stranded ship.\nThomas Moran visited north-east Florida in 1877, as it was becoming popular with tourists, and sketched widely. Back in his studio in New Jersey he worked those studies into luminous scenes like this. The broad sky fills much of the view.', [
    sp(0.827, 0.334, 0.1, 'Palm trees', 'Tall trunks and spiky crowns rise against the cloudy sky.'),
    sp(0.18, 0.616, 0.07, 'Wrecked ship', 'A dark hull leans on the shore in the middle distance.'),
    sp(0.235, 0.675, 0.06, 'Strollers', 'Tiny figures make their way slowly along the pale sand of the beach.'),
], ['Cleveland Museum of Art: Fort George Island, Florida', 'https://clevelandart.org/art/1915.689'])
A('CMA539189', 'A Scientist Seated at a Desk by Candlelight', 'A man in a loose cap rests his head on his hand beside a candle and scientific instruments.\nAnna Dorothea Therbusch offered a candlelit picture like this to the French Academy and was refused, on the grounds that no woman could have painted so accomplished a work. The warm glow is masterly.', [
    sp(0.477, 0.282, 0.09, 'Thoughtful smile', 'His eyes turn from his work to meet the viewer.'),
    sp(0.8, 0.49, 0.07, 'Candle', 'The single flame lights the whole scene in red and gold.'),
    sp(0.885, 0.689, 0.11, 'Instruments', 'Brass tools for study crowd the right side of the desk.'),
], ['Cleveland Museum of Art: A Scientist Seated at a Desk by Candlelight', 'https://clevelandart.org/art/2023.1'])
A('CMA149565', 'Self-Portrait with Hat and Coat', 'The painter faces the viewer in a brimmed hat and heavy coat, brushed in slashing strokes of grey.\nAfter a near-fatal stroke in 1911, Lovis Corinth often painted himself to probe his own feelings. This candid and forceful likeness is among the finest of his last decade, and his freedom influenced later art.', [
    sp(0.579, 0.25, 0.09, 'Searching eyes', 'Under the shadow of the hat he stares hard at himself.'),
    sp(0.526, 0.157, 0.1, 'Brimmed hat', 'The dark felt shape is set down in a few bold sweeps.'),
    sp(0.395, 0.689, 0.14, 'Heavy coat', 'Thick streaks of grey and black make the cloth feel restless.'),
], ['Cleveland Museum of Art: Self-Portrait with Hat and Coat', 'https://clevelandart.org/art/1979.14'])
A('CMA162195', 'Aurora and Cephalus', 'The goddess of dawn carries a sleeping shepherd up into a glowing sky, with little cupids beside them.\nAurora fell in love with Cephalus and seized him at daybreak. Anne-Louis Girodet wraps the pair in a transparent veil and bathes them in a pearly light from the morning star. Soft clouds carry them upwards.', [
    sp(0.630, 0.260, 0.08, 'Aurora', 'The goddess bends tenderly over the young man she has taken.'),
    sp(0.645, 0.157, 0.07, 'Morning star', 'A bright point of light shines above the rising couple.'),
    sp(0.250, 0.480, 0.08, 'Cupid', 'A small winged child presses close and helps to bear the couple upward.'),
], ['Cleveland Museum of Art: Aurora and Cephalus', 'https://clevelandart.org/art/2002.101'])
A('CMA149978', 'Anna Dummer Powell', 'A small elderly woman in black, with a white hood and shawl, sits in a great red armchair holding a book.\nHer son commissioned the portrait less than two months before she died at eighty, to be kept by later generations. John Singleton Copley records a face of firm religious conviction.', [
    sp(0.497, 0.282, 0.08, 'Keen face', 'Bright eyes and a slight smile remain lively in old age.'),
    sp(0.68, 0.657, 0.07, 'Small book', 'She keeps a volume on her lap, probably for devotion.'),
    sp(0.157, 0.23, 0.11, 'Wing chair', 'She keeps a small volume on her lap, probably a book of devotion.'),
], ['Cleveland Museum of Art: Anna Dummer Powell', 'https://clevelandart.org/art/1980.202'])
A('CMA160938', 'View of Niagara Falls', 'The falls appear as a pale wall of spray far off, beyond rapids and tumbled rocks.\nJohn Frederick Kensett preferred tranquil scenes, so Niagara was an unusual choice. Unlike painters who stressed its thunder, he stands well back and gives as much care to the near stones and calm golden sky.', [
    sp(0.153, 0.481, 0.09, 'The falls', 'White water drops in the distance, softened by drifting mist.'),
    sp(0.264, 0.874, 0.11, 'Boulders', 'Sharply painted rocks fill the foreground beside the rushing stream.'),
    sp(0.814, 0.408, 0.12, 'Wooded bank', 'Autumn trees in gold and green line the far side of the rocky gorge.'),
], ['Cleveland Museum of Art: View of Niagara Falls', 'https://clevelandart.org/art/1999.210'])
A('CMA144967', 'Point Judith, Rhode Island', 'Moonlight breaks through dark clouds and lays a silver path on a still sea.\nThis is one of only a few night scenes by Martin Johnson Heade. Although it records a particular place, darkness hides most of its features, so that mood matters far more than topography. The effect is hushed and lonely.', [
    sp(0.576, 0.165, 0.08, 'Moon', 'A pale glow behind the clouds is the only source of light.'),
    sp(0.59, 0.53, 0.08, 'Silver water', 'The reflection gleams in a narrow band across the bay.'),
    sp(0.183, 0.787, 0.09, 'Shore rocks', "Dark boulders sit at the water's edge in deep shadow."),
], ['Cleveland Museum of Art: Point Judith, Rhode Island', 'https://clevelandart.org/art/1970.161'])
A('CMA169662', 'Portrait of a Woman with a Dog', 'A woman in black with a starched white ruff sits beside a table, a little dog at her feet.\nThe sitter is unknown, but her fur-trimmed dress, fine lace and jewelled ring speak of wealth. Hendrik Pot places her to one side of a bare, tall room, which makes her seem all the more dignified.', [
    sp(0.763, 0.450, 0.08, 'White ruff', 'The broad pleated collar frames a calm and steady face.'),
    sp(0.472, 0.917, 0.06, 'Little dog', 'A small spaniel lies quietly at the hem of the tablecloth.'),
    sp(0.542, 0.559, 0.05, 'Book', 'A closed volume rests on the red cloth beside her.'),
], ['Cleveland Museum of Art: Portrait of a Woman with a Dog', 'https://clevelandart.org/art/2011.47'])
A('CMA129300', 'George III', 'The king stands in dark armour with an ermine-lined robe and blue sash, warships beyond.\nGeorge III commissioned more than eighty paintings from Benjamin West. This one presents him as a military leader, probably to restore a reputation damaged the year before by losses in the American war. The pose is stately and formal.', [
    sp(0.509, 0.209, 0.08, 'Royal profile', 'The king looks aside with an air of firm command.'),
    sp(0.339, 0.48, 0.11, 'Ermine robe', 'Soft white fur spotted with black marks proclaims his royal rank and office.'),
    sp(0.887, 0.856, 0.08, 'Fleet', 'Warships with tall masts in the distance recall British power at sea.'),
], ['Cleveland Museum of Art: George III', 'https://clevelandart.org/art/1952.17'])
A('CMA147464', 'Castle on a River', 'A brick castle stands on the bank of a wide river where small boats drift under towering clouds.\nSalomon van Ruysdael, uncle of Jacob van Ruisdael, freely adapts Loevestein Castle, a state prison and an important fort. The calm water and low horizon are typical of Dutch river views. The broad sky fills most of the panel.', [
    sp(0.706, 0.656, 0.08, 'Castle', 'Steep roofs, towers and turrets glow warmly among the trees on the bank.'),
    sp(0.203, 0.703, 0.08, 'Sailing boat', 'A tall sail breaks the level line of the river.'),
    sp(0.362, 0.905, 0.09, 'Ferry', 'A rowing boat full of people crosses the still water.'),
], ['Cleveland Museum of Art: Castle on a River', 'https://clevelandart.org/art/1973.2'])
A('CMA143221', 'The Devil and Tom Walker', "In a tangled swamp, a man with a stick starts back as a dark woodsman watches from a tree stump.\nWashington Irving's tale of 1824 tells of a miser who makes a bargain with the devil and grows rich. John Quidor, on the edge of fantasy, gives the forest a murky, uncanny glow.", [
    sp(0.275, 0.412, 0.09, 'Tom Walker', 'The miser leans on his stick, caught between fear and greed.'),
    sp(0.783, 0.373, 0.08, 'The devil', 'A shadowy figure with an axe sits at the right.'),
    sp(0.508, 0.559, 0.11, 'Dead branches', 'Twisted limbs and hanging moss close in around the pair.'),
], ['Cleveland Museum of Art: The Devil and Tom Walker', 'https://clevelandart.org/art/1967.18'])
A('CMA124256', 'Lion on the Watch', 'A lion crouches on a sunlit crag and gazes out over a vast pale plain.\nJean-Léon Gérôme travelled often in Turkey, Egypt and Asia from 1855 and became a leading painter of eastern subjects. The crisp light and careful anatomy make the imagined encounter seem closely observed. Its stillness suggests patient hunting.', [
    sp(0.519, 0.383, 0.09, 'Lion’s head', 'Its thick mane and intent stare are turned towards the distance.'),
    sp(0.61, 0.766, 0.12, 'Rock', 'The bleached boulders are painted with sharp light and shade.'),
    sp(0.142, 0.539, 0.11, 'Far plain', 'Hazy desert stretches far away to a line of low blue hills beyond.'),
], ['Cleveland Museum of Art: Lion on the Watch', 'https://clevelandart.org/art/1945.25'])
A('CMA127224', 'Mount Vesuvius at Midnight', 'A column of fire bursts from the volcano and turns the clouds and snowy slopes red.\nAlbert Bierstadt was living in London in 1868 when he heard that Vesuvius was active again and hurried to Italy. He may not have seen such an eruption himself, but the result is pure spectacle.', [
    sp(0.315, 0.289, 0.09, 'Fountain of fire', 'Glowing lava shoots high above the crater into the night.'),
    sp(0.838, 0.116, 0.06, 'Moon', 'A cold white disc peers through the smoke at the right.'),
    sp(0.468, 0.824, 0.12, 'Snowy ridges', 'Jagged snowy slopes in the foreground reflect both red fire and cold blue light.'),
], ['Cleveland Museum of Art: Mount Vesuvius at Midnight', 'https://clevelandart.org/art/1949.541'])
A('CMA144732', 'Storm in the Mountains', 'A tree split by lightning stands on a rocky ledge while mist boils up from the valley.\nThe blasted trunk was a favourite motif for American landscape painters, standing for the power of nature and the cycle of life and death. Frederic Edwin Church was about twenty-one when he painted this.', [
    sp(0.238, 0.501, 0.12, 'Shattered trunk', 'Pale splinters of torn wood flare against the dark sky.'),
    sp(0.678, 0.689, 0.11, 'Rising mist', 'White vapour wells up between the slopes behind the ledge.'),
    sp(0.891, 0.282, 0.1, 'Dark peak', 'A dark wooded summit looms up through the heavy, rolling banks of cloud.'),
], ['Cleveland Museum of Art: Storm in the Mountains', 'https://clevelandart.org/art/1969.52'])
A('CMA153750', 'Dr. Johann Henning Kjetil Hjardemaal', 'A young man in a black coat sits by a table with a long pipe and an open book.\nHjardemaal was born on Saint Thomas, then a Danish colony, studied medicine in Copenhagen and later practised in Schleswig. Christen Købke records him with the clarity typical of the Danish Golden Age.', [
    sp(0.569, 0.303, 0.08, 'Attentive face', 'Rosy cheeks and a sideways look give him an alert air.'),
    sp(0.777, 0.726, 0.08, 'Open book', 'His fingers rest on the pages as though marking a passage.'),
    sp(0.264, 0.803, 0.09, 'Pipe', 'A long stem and its cord hang from his other hand.'),
], ['Cleveland Museum of Art: Dr. Johann Henning Kjetil Hjardemaal', 'https://clevelandart.org/art/1987.51'])
A('CMA95253', 'Hampstead Heath, Looking Toward Harrow', 'A wide green valley stretches to a blue ridge under a heavy sky split by shafts of light.\nJohn Constable was fascinated by the changing weather and often made rapid oil sketches outdoors. He painted his native England, which he never left, with an eye for every passing effect. Cattle and people are tiny in the open land.', [
    sp(0.436, 0.254, 0.13, 'Shafts of light', 'Slanting streaks show rain and sun falling from the clouds.'),
    sp(0.674, 0.923, 0.06, 'Figure in red', 'A small touch of colour marks someone on the path.'),
    sp(0.912, 0.568, 0.1, 'Bare tree', 'A dark, twisted trunk frames the view on the right.'),
], ['Cleveland Museum of Art: Hampstead Heath, Looking Toward Harrow', 'https://clevelandart.org/art/1916.1027'])
A('CMA149648', 'Sophie Guillemette, Grand Duchess of Baden', 'A young woman in a white gown and golden shawl leans on a mossy bank, her hat on the ground.\nSophie, born a Swedish princess, married Grand Duke Leopold of Baden. Franz Xaver Winterhalter was her drawing teacher before he became the most celebrated court portraitist in Europe. A distant view opens beside her.', [
    sp(0.441, 0.282, 0.07, 'Graceful face', 'Ringlets and braids are piled high above her calm and direct gaze.'),
    sp(0.476, 0.511, 0.09, 'Golden shawl', 'A rich fringed wrap of gold spills across the front of her white dress.'),
    sp(0.375, 0.877, 0.1, 'Hat and flowers', 'Her discarded bonnet and a posy lie by the path.'),
], ['Cleveland Museum of Art: Sophie Guillemette, Grand Duchess of Baden', 'https://clevelandart.org/art/1979.43'])

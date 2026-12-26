# Batch 196: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET439337', 'Portrait of a "Mamelouk"', "A man with a great white turban and green sash looks out, one hand on a richly mounted weapon.\nHorace Vernet painted this in 1810, when soldiers from Egypt served in Napoleon's army and fascinated Paris. The bright red waistcoat, striped cloth and steady dark eyes make a vivid study of costume and character, set sharply against a plain dark ground.", [
    sp(0.489, 0.161, 0.08, 'Turban', 'Layers of pale striped cloth are wound high around the head.'),
    sp(0.489, 0.347, 0.07, 'Direct gaze', 'Dark eyes and a curling moustache give a proud, alert expression.'),
    sp(0.821, 0.763, 0.07, 'Hilt', 'His fingers rest on the decorated handle tucked into his belt.'),
], ['Metropolitan Museum of Art: Portrait of a "Mamelouk"', 'https://www.metmuseum.org/art/collection/search/439337'])
A('MET441379', 'The North Cape by Moonlight', 'Moonlight breaks through clouds over a dark sea and the great cliff of the North Cape.\nPeder Balke sailed to northern Norway as a young man and returned to its scenery for the rest of his life. A small boat on the shining water gives a sense of scale to the lonely, silent grandeur of the far north.', [
    sp(0.447, 0.127, 0.06, 'Moon', 'The bright disc glows behind broken clouds high above the sea.'),
    sp(0.539, 0.549, 0.09, 'The cliff', "A flat dark headland rises abruptly from the water's edge."),
    sp(0.447, 0.746, 0.05, 'Boat', 'Tiny figures sit in a small craft on the moonlit swell.'),
], ['Metropolitan Museum of Art: The North Cape by Moonlight', 'https://www.metmuseum.org/art/collection/search/441379'])
A('MET441755', 'Landscape Study with Clouds', 'Soft grey clouds move over pale blue hills in this quick oil study.\nÉmile Loubon of Aix-en-Provence later led the art school at Marseilles and encouraged painting from nature. Parts of the lower canvas are left bare, showing how the artist began with sky and distance before finishing the foreground.', [
    sp(0.467, 0.238, 0.12, 'Moving clouds', 'Loose grey and white strokes describe a changing, windy sky.'),
    sp(0.532, 0.595, 0.09, 'Blue hills', 'Cool washes mark the ridges fading into the far distance.'),
    sp(0.402, 0.918, 0.07, 'Bare canvas', 'The unpainted ground shows where the study was left unfinished.'),
], ['Metropolitan Museum of Art: Landscape Study with Clouds', 'https://www.metmuseum.org/art/collection/search/441755'])
A('MET726543', 'Monsignor Giuseppe Spina (1756–1828)', 'A churchman in violet silk holds a letter and turns toward the viewer.\nAngelica Kauffmann, born in Switzerland, ran one of the most admired studios in Rome. She painted Spina in 1798, the year he accompanied the exiled Pope Pius VI. The gentle face and fine lace suggest both learning and courtesy.', [
    sp(0.414, 0.208, 0.07, 'Face', 'A mild, intelligent expression is framed by powdered hair. He looks mild.'),
    sp(0.595, 0.566, 0.07, 'Letter', 'He holds the folded sheet as if just interrupted while reading.'),
    sp(0.530, 0.740, 0.08, 'Lace surplice', 'Delicate white lace stands out against the violet silk robe.'),
], ['Metropolitan Museum of Art: Monsignor Giuseppe Spina (1756–1828)', 'https://www.metmuseum.org/art/collection/search/726543'])
A('MET748947', 'Ellen Maurice (1578–1626)', 'A young woman in a white embroidered gown and a great lace ruff stands against darkness.\nMarcus Gheeraerts the Younger, born in Bruges, became the most fashionable portraitist of late Elizabethan England. Painted in 1597, the picture records pearls, gems and needlework with patient care, a display of family wealth.', [
    sp(0.473, 0.200, 0.05, 'Face', 'A pale oval face and calm eyes follow the courtly ideal.'),
    sp(0.473, 0.329, 0.09, 'Ruff', 'A wide lace collar rises behind her head like a halo.'),
    sp(0.420, 0.566, 0.08, 'Pearls', 'Long ropes of pearls fall across the bodice to her hands.'),
], ['Metropolitan Museum of Art: Ellen Maurice (1578–1626)', 'https://www.metmuseum.org/art/collection/search/748947'])
A('MET679686', 'Hortensia', 'A pot of white hydrangea dominates a table, while a woman reads quietly behind it.\nFernand Khnopff, a leading Belgian Symbolist, painted this early work in 1884. The close-up flowers and the small, remote figure create a strange stillness, as though the reader belonged to another, more distant world. The colours are soft and very still.', [
    sp(0.417, 0.152, 0.1, 'Hydrangea', 'Heavy white blooms and broad leaves fill the upper middle.'),
    sp(0.122, 0.354, 0.06, 'Reader', 'A woman in a pale hat bends over her book far behind.'),
    sp(0.244, 0.606, 0.04, 'Red petal', 'A single small touch of red lies on the white cloth.'),
], ['Metropolitan Museum of Art: Hortensia', 'https://www.metmuseum.org/art/collection/search/679686'])
A('MET712539', 'Saint Philip Neri (1515–1595)', 'An elderly priest with a white beard and black cap looks out from deep shadow.\nCarlo Dolci of Florence was admired for his smooth, devout paintings. Saint Philip Neri, known for his cheerful charity and the founding of the Oratorians in Rome, appears here with gentle, penetrating eyes and a simple white collar.', [
    sp(0.473, 0.436, 0.07, 'Kindly eyes', 'Deep-set eyes and lined skin convey warmth and long experience.'),
    sp(0.473, 0.244, 0.09, 'Black cap', 'The square clerical cap stands out against the dark ground.'),
    sp(0.409, 0.736, 0.08, 'White collar', 'The broad linen edge lights the lower half of the picture.'),
], ['Metropolitan Museum of Art: Saint Philip Neri (1515–1595)', 'https://www.metmuseum.org/art/collection/search/712539'])
A('MET761570', 'Carlo Rimbotti (1518–1591)', 'A young man with a long auburn beard holds a small red book.\nFrancesco Salviati, a friend of Giorgio Vasari, was a leading Mannerist painter in Florence and Rome. He portrays the Florentine sitter with a pale face, large eyes and elegant hand, so that the book becomes a sign of culture.', [
    sp(0.466, 0.218, 0.07, 'Face', 'Wide pale eyes meet the viewer with a reserved, searching look.'),
    sp(0.480, 0.459, 0.08, 'Beard', 'The long reddish beard is painted in fine separate strands.'),
    sp(0.382, 0.877, 0.06, 'Book', 'Slender fingers hold a volume bound in red against the dark coat.'),
], ['Metropolitan Museum of Art: Carlo Rimbotti (1518–1591)', 'https://www.metmuseum.org/art/collection/search/761570'])
A('MET816520', 'Still Life of Fruit and Nuts', 'Grapes, apples, walnuts and pine cones heap a stone ledge against a dark wall.\nGiuseppe Ruoppolo was a leading still-life painter in Naples during the later seventeenth century. The strong light picks out the bloom on each grape and the rough husk of nuts, celebrating the abundance of autumn. A snail and leaves add small surprises.', [
    sp(0.698, 0.432, 0.08, 'Grapes', 'Clusters of pale and purple fruit hang down over the basket.'),
    sp(0.152, 0.609, 0.08, 'Pine cones', 'Their scaly shapes add texture at the left of the ledge.'),
    sp(0.508, 0.679, 0.05, 'Apples', 'Red and yellow skins catch the light near the centre.'),
], ['Metropolitan Museum of Art: Still Life of Fruit and Nuts', 'https://www.metmuseum.org/art/collection/search/816520'])
A('MET816522', 'Flowers in a Grotesque Vase', 'Lilies, irises and tulips rise from a silver-grey vase shaped with a curious mask.\nOrsola Maddalena Caccia was a nun and painter who ran a studio in her convent at Moncalvo in Piedmont. Each flower is set out clearly against a warm brown ground, perhaps with devotional meanings for its first viewers.', [
    sp(0.742, 0.283, 0.09, 'White lilies', 'The pure white blooms are traditional emblems of the Virgin Mary.'),
    sp(0.511, 0.788, 0.09, 'Grotesque vase', 'A fanciful creature curls around the body of the metal jug.'),
    sp(0.223, 0.920, 0.04, 'Peach', 'A single ripe fruit rests on the table at the left.'),
], ['Metropolitan Museum of Art: Flowers in a Grotesque Vase', 'https://www.metmuseum.org/art/collection/search/816522'])
A('MET816523', 'Fruit and Flowers', 'Apples, pears and small fruit are piled on a ledge beneath a row of bright tulips.\nOrsola Maddalena Caccia learned to paint from her father and continued his work within her convent. The orderly arrangement and crisp colour give humble produce a calm, almost ceremonial presence. Every skin and leaf is drawn with care.', [
    sp(0.403, 0.508, 0.09, 'Fruit heap', 'Rosy apples and yellow quinces crowd the middle of the ledge.'),
    sp(0.267, 0.112, 0.07, 'Tulips', 'Slim stems lift striped and white blooms against the dark wall.'),
    sp(0.917, 0.244, 0.06, 'Hollyhocks', 'Tall red flower spikes frame the composition at the sides.'),
], ['Metropolitan Museum of Art: Fruit and Flowers', 'https://www.metmuseum.org/art/collection/search/816523'])
A('MET816621', 'Roman Landscape with a Shepherd and Sheep', 'A shepherd drives his flock along a dusty road below a golden tree.\nGiovanni Benedetto Castiglione of Genoa loved painting animals and the countryside around Rome. Painted in the late 1640s, the scene combines busy sheep in the foreground with distant buildings under a bright, clouded sky. Dust rises around the hurrying animals.', [
    sp(0.597, 0.716, 0.1, 'Flock', 'A crowd of woolly sheep presses forward toward the viewer.'),
    sp(0.872, 0.509, 0.05, 'Shepherd', 'A young man in a red cap watches from behind the animals.'),
    sp(0.180, 0.391, 0.06, 'Distant buildings', 'Classical structures stand on the far hill above the road.'),
], ['Metropolitan Museum of Art: Roman Landscape with a Shepherd and Sheep', 'https://www.metmuseum.org/art/collection/search/816621'])
A('MET817504', 'Portrait of a Boy', "A small child in a white turban kneels on the floor with a ball and toys.\nLouis Léopold Boilly, a lively observer of Parisian life, painted this around 1805. The deep violet curtain and low stool frame the child's round face, while the scattered playthings capture the delight of early childhood.", [
    sp(0.485, 0.416, 0.07, 'Round face', 'Large dark eyes look out with solemn childlike curiosity. His cheeks glow.'),
    sp(0.263, 0.564, 0.05, 'Ball', 'The child holds up a small ball in one plump hand.'),
    sp(0.354, 0.734, 0.07, 'Doll', 'A jointed toy figure leans against the kneeling child. It wears a bright costume.'),
], ['Metropolitan Museum of Art: Portrait of a Boy', 'https://www.metmuseum.org/art/collection/search/817504'])
A('MET440725', 'The Two Central Figures in "Derby Day"', 'A fashionable couple stroll through a wooded glade, the woman holding a small book.\nWilliam Powell Frith became famous for crowded scenes of modern British life such as Derby Day. Here he studies a well-dressed pair, their pale frock and top hat set against green foliage and soft distant sky.', [
    sp(0.467, 0.261, 0.05, 'Gentleman', 'He wears a tall black hat and leans close to his companion.'),
    sp(0.603, 0.417, 0.07, 'Small book', 'The woman studies an open booklet held in her gloved hands.'),
    sp(0.633, 0.626, 0.1, 'Flounced dress', 'Tiers of pale fabric with pink ribbon spread to the grass.'),
], ['Metropolitan Museum of Art: The Two Central Figures in "Derby Day"', 'https://www.metmuseum.org/art/collection/search/440725'])
A('MET441024', 'Head of an Old Woman', 'An old woman in a white cloth looks down, her face strongly lit.\nOrazio Borgianni, a Roman painter influenced by Caravaggio, studied age with unflinching attention. Deep wrinkles, sunken eyes and loose white linen stand out from a dark ground, turning a humble model into an image of dignity. The brushwork is bold and free.', [
    sp(0.462, 0.386, 0.09, 'Lined face', 'Every fold of skin is modelled with warm, direct brushwork.'),
    sp(0.42, 0.167, 0.08, 'Headcloth', 'A rough white cloth is wrapped loosely over her hair.'),
    sp(0.559, 0.73, 0.07, 'Open neckline', 'A plain dark garment and linen edge complete the study.'),
], ['Metropolitan Museum of Art: Head of an Old Woman', 'https://www.metmuseum.org/art/collection/search/441024'])
A('MET441356', 'A Cairo Bazaar', 'Twin minarets and a domed building tower above a busy market street.\nAdrien Dauzats travelled in Egypt and became a leading painter of the architecture of the Near East. The bright clouds and sunlit stone contrast with the shaded awnings, where crowds of small figures trade and talk. A red flag flutters beside the old stone walls.', [
    sp(0.542, 0.213, 0.07, 'Minarets', 'Two slender carved towers rise into the cloudy sky. Balconies ring them.'),
    sp(0.248, 0.500, 0.08, 'Dome', 'A ribbed dome sits above the old walls to the left.'),
    sp(0.412, 0.809, 0.08, 'Market stalls', 'Awnings and traders crowd the shaded street below. Goods are spread out.'),
], ['Metropolitan Museum of Art: A Cairo Bazaar', 'https://www.metmuseum.org/art/collection/search/441356'])
A('MET441357', 'The Great Pyramid, Giza', 'The huge stone courses of the Great Pyramid climb against a deep blue sky.\nAdrien Dauzats visited Egypt in 1830 and recorded its monuments. A few tiny figures clambering on the blocks show the colossal scale of the ancient tomb, while birds wheel overhead in the clear air. The slope fills nearly the whole canvas.', [
    sp(0.365, 0.334, 0.1, 'Stone courses', 'Row upon row of weathered blocks rise toward the summit.'),
    sp(0.324, 0.783, 0.05, 'Climber', 'A figure in white scrambles up the lower blocks. He looks very small.'),
    sp(0.716, 0.188, 0.05, 'Birds', 'A few dark shapes circle high in the blue. They add movement.'),
], ['Metropolitan Museum of Art: The Great Pyramid, Giza', 'https://www.metmuseum.org/art/collection/search/441357'])
A('MET441360', 'Wedding Procession', 'A noisy crowd celebrates in a square below flat-roofed buildings and a tall tower.\nVictor Eeckhout, a Belgian painter who died in Tangier, painted the life of North Africa. Smoke, raised arms and a covered litter fill the street, while spectators watch from the rooftops. The scene is loud, crowded and full of movement.', [
    sp(0.603, 0.619, 0.07, 'Celebrants', 'Men wave and dance in a cloud of smoke and dust.'),
    sp(0.592, 0.197, 0.06, 'Tower', 'A tall square minaret rises above the other buildings. It stands very straight.'),
    sp(0.254, 0.294, 0.06, 'Rooftop watchers', 'People lean from the walls to see the procession pass.'),
], ['Metropolitan Museum of Art: Wedding Procession', 'https://www.metmuseum.org/art/collection/search/441360'])
A('MET925165', 'The Fête Galante', 'Elegant companions in silk gather in a garden beneath a sculpted monument.\nLuis Paret y Alcázar was one of the most graceful painters in Spain during the reign of Charles III. Glittering fabrics, music and flowers recall the French taste for courtly entertainment out of doors. A dog and baskets rest nearby on the ground.', [
    sp(0.381, 0.594, 0.08, 'Seated ladies', 'Their wide skirts of blue and grey shimmer in the light.'),
    sp(0.559, 0.374, 0.07, 'Guitar player', 'A man in a plumed hat strums for the company.'),
    sp(0.172, 0.276, 0.08, 'Stone monument', 'Carved ornament rises among the trees behind the group. Moss softens its edges.'),
], ['Metropolitan Museum of Art: The Fête Galante', 'https://www.metmuseum.org/art/collection/search/925165'])
A('MET906341', 'Portrait of a Man with a Hebrew Tablet', "A bearded man in black points to a stone tablet carved with Hebrew letters.\nAntonio Campi belonged to a family of painters in Cremona. The inscription refers to the truth of the law of Moses, and the sitter's direct gaze and careful gesture present him as a scholar who stands by it.", [
    sp(0.482, 0.260, 0.07, 'Face', 'Steady eyes and a trimmed beard give him a serious air.'),
    sp(0.482, 0.851, 0.1, 'Inscribed tablet', 'Hebrew letters are cut into the pale carved stone. The edges are scrolled.'),
    sp(0.362, 0.698, 0.05, 'Pointing hand', 'One finger rests upon the words he wishes us to read.'),
], ['Metropolitan Museum of Art: Portrait of a Man with a Hebrew Tablet', 'https://www.metmuseum.org/art/collection/search/906341'])
A('MET643540', 'Portrait of a Woman', "A woman with dark curls and a velvet gown turns her shoulder and looks out.\nGiovanni Battista Gaulli, called Baciccio, was Rome's leading painter of ceilings and a fine portraitist. Pearls, lace and a lifted hand give this portrait of the 1670s a lively, momentary grace. Her hair is dressed high in tight curls.", [
    sp(0.477, 0.313, 0.06, 'Face', 'A slight smile and clear eyes meet the viewer directly.'),
    sp(0.284, 0.73, 0.07, 'Raised hand', 'Her fingers gesture lightly near the neckline of the dress.'),
    sp(0.503, 0.918, 0.09, 'Velvet sleeve', 'Deep plum velvet and white lace are richly painted. It gleams softly.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/643540'])
A('MET769297', 'Pope Clement X (1590–1676)', 'An elderly pope in a red velvet cap and cape looks straight ahead.\nGiovanni Battista Gaulli painted Clement X around the time of his election in 1670, when the pope was about eighty. The white beard, lined brow and glowing velvet combine dignity with a frank record of age. He sits against a plain dark olive ground.', [
    sp(0.518, 0.319, 0.07, 'Aged face', 'Sharp eyes and a white moustache give a lively likeness.'),
    sp(0.466, 0.204, 0.07, 'Papal cap', 'The close red cap trimmed with fur signals his office.'),
    sp(0.545, 0.776, 0.1, 'Velvet cape', 'Broad folds of crimson catch the light. A white edge runs down.'),
], ['Metropolitan Museum of Art: Pope Clement X (1590–1676)', 'https://www.metmuseum.org/art/collection/search/769297'])
A('MET438629', 'First Steps', 'A toddler takes a few steps between adults beneath a shady arch overlooking the hills.\nFranz Ludwig Catel, born in Berlin, settled in Rome and painted its people and views. The warm evening sky beyond the dark vault frames a tender family moment on an Italian terrace. Simple food and a pot wait nearby.', [
    sp(0.503, 0.783, 0.06, 'The child', 'The little one walks with arms held out toward a waiting adult.'),
    sp(0.503, 0.501, 0.09, 'Arched view', 'The curved opening frames the blue mountains and warm sky.'),
    sp(0.344, 0.918, 0.07, 'Vegetables', 'Greens and a pot lie in the foreground on the floor.'),
], ['Metropolitan Museum of Art: First Steps', 'https://www.metmuseum.org/art/collection/search/438629'])
A('MET438636', 'Cow in a Barn', 'A black cow stands in profile on straw against a rough brick wall.\nCamille Corot, best known for his soft landscapes, made many direct studies from life early in his career. The simple composition and broad brushwork give the animal a solid, patient presence. Bricks and plaster are painted with similar care.', [
    sp(0.448, 0.316, 0.1, 'Cow', 'The dark body fills the middle of the canvas. Its back is level.'),
    sp(0.204, 0.314, 0.05, 'Head', 'She lowers her head toward the wall at the left.'),
    sp(0.283, 0.895, 0.1, 'Straw floor', 'Loose strokes suggest the dry bedding underfoot. Dry stalks are everywhere.'),
], ['Metropolitan Museum of Art: Cow in a Barn', 'https://www.metmuseum.org/art/collection/search/438636'])
A('MET438662', "An Ottoman Man in the Artist's Studio", 'A bearded man in a white turban and rose robe rests his head on his hand.\nAuguste-Xavier Leprince, a gifted young Parisian who died at twenty-seven, placed his sitter among studio furniture, books and a plaster bust. The quiet pose and soft light make a thoughtful, modern portrait. Closed books and papers lie close at hand.', [
    sp(0.592, 0.307, 0.06, 'Thoughtful face', 'His eyes drift as if lost in reflection. He seems weary.'),
    sp(0.187, 0.285, 0.06, 'Plaster bust', 'A classical head on the table marks the room as a studio.'),
    sp(0.436, 0.542, 0.08, 'Rose robe', 'The long pink garment stands out against the olive walls.'),
], ["Metropolitan Museum of Art: An Ottoman Man in the Artist's Studio", 'https://www.metmuseum.org/art/collection/search/438662'])
A('MET438665', 'Pope Gregory XVI Visiting the Church of San Benedetto at Subiaco', 'A pope in white stands among clergy and pilgrims in a painted underground church.\nJean-François Montessuy of Lyons spent years in Italy. The frescoed vaults of the monastery of Saint Benedict surround the visit, while Swiss guards, monks and kneeling women in regional costume gather. Flowers have been scattered across the tiled floor.', [
    sp(0.315, 0.665, 0.05, 'The pope', 'Gregory XVI stands in white at the centre of the group.'),
    sp(0.067, 0.682, 0.06, 'Swiss guard', 'A soldier in striped uniform holds a halberd at the left.'),
    sp(0.736, 0.844, 0.08, 'Pilgrims', 'Women in country dress kneel by the steps. Some wear white veils.'),
], ['Metropolitan Museum of Art: Pope Gregory XVI Visiting the Church of San Benedetto at Subiaco', 'https://www.metmuseum.org/art/collection/search/438665'])
A('MET438779', 'A Peasant Family', 'A man plays a pipe by the hearth while children stand and listen.\nAntoine Le Nain and his brothers painted French country people with unusual seriousness and dignity. The plain clothes, earthenware jugs and quiet faces make an ordinary moment feel solemn and tender. A fire burns quietly in the wide stone hearth.', [
    sp(0.647, 0.412, 0.06, 'Piper', 'A boy raises a small pipe to his mouth and plays.'),
    sp(0.748, 0.434, 0.08, 'Seated man', 'He holds a wicker-covered flask and looks outward. He sits firmly.'),
    sp(0.399, 0.831, 0.05, 'Resting pet', 'A white and black animal curls up on the floor. It looks alert.'),
], ['Metropolitan Museum of Art: A Peasant Family', 'https://www.metmuseum.org/art/collection/search/438779'])
A('MET438510', 'The Outskirts of a Village', 'Bands of green and gold fields lead to a village with a church spire.\nEdmond-François Aman-Jean later became known for dreamy portraits, but this early study shows a sharp eye for simple shapes. Thin trees and flat colour give the quiet view a fresh, modern design. The pale sky occupies only a narrow strip above.', [
    sp(0.142, 0.161, 0.05, 'Church spire', 'A slender point rises above the rooftops at the left.'),
    sp(0.783, 0.394, 0.08, 'Slim trees', 'Young trunks with tufted crowns mark the right side. They cast little shade.'),
    sp(0.488, 0.86, 0.1, 'Fields', 'Flat strips of colour stretch across the foreground. They recede into distance.'),
], ['Metropolitan Museum of Art: The Outskirts of a Village', 'https://www.metmuseum.org/art/collection/search/438510'])
A('MET438545', 'Léon Pallière (1787–1820) in His Room at the Villa Medici, Rome', 'A young painter plays a guitar by an open window in his plain room.\nJean Alaux portrayed his friend and fellow prize-winner in 1817 at the French Academy in Rome. Pictures, books and a chair surround him, while light and a view of the countryside pour through the window. The room is a refuge for music and work.', [
    sp(0.583, 0.630, 0.05, 'Guitar', 'He props his foot on a chair and strums the instrument.'),
    sp(0.476, 0.588, 0.08, 'Open window', 'Beyond the shutters lies a sunlit Roman landscape. Warm air drifts in.'),
    sp(0.135, 0.813, 0.08, 'Armchair', 'A patterned chair stands beside the writing desk. It is richly upholstered.'),
], ['Metropolitan Museum of Art: Léon Pallière (1787–1820) in His Room at the Villa Medici, Rome', 'https://www.metmuseum.org/art/collection/search/438545'])
A('MET437991', 'The Curious Little Girl', 'A girl in a dark dress looks back over her shoulder as she peers over a wall.\nCamille Corot painted figures privately in his later years, often with the same gentle harmony as his landscapes. The sober costume against warm fields gives her glance a quiet, spontaneous charm. She seems to have just noticed someone watching her.', [
    sp(0.532, 0.287, 0.05, 'Face', 'She turns her head as if caught in the middle of looking.'),
    sp(0.689, 0.319, 0.07, 'Reaching hands', 'Her fingers grip the top of the high bank. She pauses there.'),
    sp(0.829, 0.918, 0.05, 'Stone ledge', 'A block in the foreground anchors her light footing. It sits by her shoe.'),
], ['Metropolitan Museum of Art: The Curious Little Girl', 'https://www.metmuseum.org/art/collection/search/437991'])
A('MET438113', 'Horsewoman', 'A woman in a dark riding habit sits side-saddle on a spirited piebald horse.\nThéodore Géricault was passionate about horses and painted them with rare energy. The lifted hoof, green ribbon and dramatic sky give this society rider a brisk, Romantic air. The distant blue landscape stretches low behind horse and rider.', [
    sp(0.448, 0.251, 0.05, 'Rider', 'She sits upright under a tall hat with a green ribbon.'),
    sp(0.858, 0.438, 0.07, "Horse's head", 'The arched neck and bridle show the animal under control.'),
    sp(0.366, 0.833, 0.08, 'Legs', 'The raised hoof gives the pose a sense of motion.'),
], ['Metropolitan Museum of Art: Horsewoman', 'https://www.metmuseum.org/art/collection/search/438113'])
A('MET438127', 'The Declaration of Love', 'A gentleman leans toward a lady seated in a wide silk gown.\nJean-François de Troy pioneered small scenes of elegant courtship in Paris. Gilded furniture, a painting overhead and a little dog surround the couple, whose clasped hands suggest that the plea may be welcome. The warm reds and pale blues set off the pair.', [
    sp(0.460, 0.412, 0.06, 'Suitor', 'He leans close to speak, holding her hand in his.'),
    sp(0.727, 0.434, 0.05, 'Lady', 'She tilts her head and listens with a small smile.'),
    sp(0.380, 0.788, 0.05, 'Little dog', 'A spaniel stands up eagerly beside the pair. Its ears are dark.'),
], ['Metropolitan Museum of Art: The Declaration of Love', 'https://www.metmuseum.org/art/collection/search/438127'])
A('MET438130', 'The Departure of the Gondola', "Masked Venetians step from a landing stage into a black gondola.\nGiovanni Domenico Tiepolo, son of the great decorator, observed carnival life with wit. Striped mooring poles, tricorn hats and white arches set off the crowd at the water's edge in bright, clear colour. Onlookers wait patiently along the wooden rail above.", [
    sp(0.569, 0.568, 0.07, 'Masked passengers', 'Figures in cloaks and masks prepare to board. Some wear black hats.'),
    sp(0.285, 0.912, 0.08, 'Gondola', 'The long black boat waits with its dark cabin. A rower stands ready.'),
    sp(0.569, 0.284, 0.07, 'Gateway', 'A white classical arch frames the sky behind. A tall pine shows.'),
], ['Metropolitan Museum of Art: The Departure of the Gondola', 'https://www.metmuseum.org/art/collection/search/438130'])
A('MET782303', 'Imaginary View with a Tomb by the Lagoon', 'A ruined tomb with columns stands beside a lagoon under a rosy evening sky.\nCanaletto, famous for exact views of Venice, also invented scenes of ruins and water. Small boats and figures move among broken stones, giving the fantasy a sense of everyday life. The dark foreground sets off the glowing sky beyond.', [
    sp(0.576, 0.459, 0.08, 'Ruined tomb', 'Columns support a carved canopy above the sarcophagus. Plants grow from it.'),
    sp(0.295, 0.741, 0.08, 'Boat and bridge', 'A wooden footbridge and craft cross the dark water. Figures gather nearby.'),
    sp(0.825, 0.207, 0.07, 'Church spires', 'Slender towers rise behind the wall at the right. They rise into pink cloud.'),
], ['Metropolitan Museum of Art: Imaginary View with a Tomb by the Lagoon', 'https://www.metmuseum.org/art/collection/search/782303'])
A('MET437832', 'Portrait of a Man', 'A man in a broad black hat turns in his chair and points to one side.\nTommaso di Stefano Lunetti, called Fiorentino, was a Florentine painter and architect. Painted in 1521, the precise forms, dark costume and column give the sitter a calm, sculpted presence. A wooden chair back runs across the lower edge.', [
    sp(0.514, 0.263, 0.06, 'Watchful face', 'His sidelong look engages the viewer with quiet confidence. His hat is wide.'),
    sp(0.860, 0.652, 0.06, 'Pointing hand', 'The extended finger draws the eye beyond the frame. A ring adorns it.'),
    sp(0.080, 0.382, 0.05, 'Paper label', 'A small note pinned to the wall bears writing. It is folded at one end.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437832'])
A('MET437851', 'Portrait of a Young Man', 'A young man with golden hair and a red cap is shown in strict profile.\nCosmè Tura was the leading painter at the court of Ferrara. The crisp contour, deep blue ground and fine detail recall medals and coins, a favourite way of recording likeness in Renaissance Italy. The pale frame around the panel is part of the object.', [
    sp(0.433, 0.48, 0.08, 'Profile', 'A clear outline defines the nose, lips and chin. The gaze is fixed.'),
    sp(0.552, 0.198, 0.09, 'Red cap', 'The tall soft cap sits above waves of fair hair.'),
    sp(0.478, 0.835, 0.08, 'Green tunic', 'Laces hang from the dark green garment. They end in metal tips.'),
], ['Metropolitan Museum of Art: Portrait of a Young Man', 'https://www.metmuseum.org/art/collection/search/437851'])
A('MET437917', 'Portrait of a Woman', "A woman in a black gown and huge lace ruff stands by a red chair.\nCornelis de Vos was the leading portraitist of Antwerp after Van Dyck left for abroad. A curtain, column and rich jewels lend dignity, while the sitter's friendly expression keeps her approachable. The open sky behind her adds air and height.", [
    sp(0.488, 0.188, 0.06, 'Face', 'A warm, slight smile softens the formal full-length pose. Her hair is pinned.'),
    sp(0.488, 0.355, 0.09, 'Ruff', 'The vast white collar is pleated into precise folds. It frames her chin.'),
    sp(0.483, 0.545, 0.07, 'Pearls', 'Long chains of pearls cross the dark bodice. They fall in loops.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437917'])
A('MET437918', 'Portrait of a Young Woman', 'A young woman in a brown gown with lace collar sits holding a feather fan.\nCornelis de Vos painted the prosperous families of Antwerp with patient care. The soft fur-like plume, ribbons and pale face stand out quietly against a plain olive wall. Her chair is upholstered in a deep red.', [
    sp(0.553, 0.282, 0.06, 'Face', 'Her calm eyes meet the viewer with modest reserve. Her hair is curled.'),
    sp(0.183, 0.547, 0.06, 'Feather fan', 'The airy plume spreads from her hand onto her lap.'),
    sp(0.513, 0.414, 0.08, 'Lace collar', 'Scalloped white lace spreads across the shoulders. Ribbons hang beneath it.'),
], ['Metropolitan Museum of Art: Portrait of a Young Woman', 'https://www.metmuseum.org/art/collection/search/437918'])
A('MET437921', 'Portrait of a Man', 'A man with long hair, a moustache and a white collar turns toward us.\nAbraham de Vries, a Dutch portraitist, worked in several cities, including The Hague, Paris and Antwerp. Painted in 1643, the warm lit face and simple dark coat show a skill for direct and lively likeness. The dark background sets off the head very clearly.', [
    sp(0.459, 0.270, 0.07, 'Face', 'Sharp eyes and a neat moustache give a thoughtful air.'),
    sp(0.471, 0.585, 0.08, 'White collar', 'The flat linen collar catches the strongest light. It hides the neck.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/437921'])
A('MET437937', 'Gamepiece with a Dead Heron', 'A dead heron and other game lie below a carved stone urn in a park.\nJan Weenix was renowned for splendid hunting still lifes that decorated wealthy houses. Glossy feathers, bright poppies and a distant garden show his mastery of texture and light. Small birds and hunting gear lie around it.', [
    sp(0.653, 0.794, 0.08, 'Heron', 'The great grey bird stretches across the ground with its long beak.'),
    sp(0.615, 0.182, 0.08, 'Stone urn', 'Carved figures decorate the pale vessel above the game. It has a flared rim.'),
    sp(0.893, 0.583, 0.06, 'Poppies', 'Red blooms burst out among the dark leaves. Their petals are ragged.'),
], ['Metropolitan Museum of Art: Gamepiece with a Dead Heron', 'https://www.metmuseum.org/art/collection/search/437937'])

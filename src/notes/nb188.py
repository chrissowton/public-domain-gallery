# Batch 188: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET437682', 'View of Marly-le-Roi from Coeur-Volant', 'A tall gabled house with a balcony stands beside a gravel drive, with a village spreading across the valley beyond.\nSisley lived at Marly in the 1870s and painted it often. Small bright touches of blue and gold capture the clear air of an autumn day, and a tiny figure gives scale to the open forecourt.', [
    sp(0.153, 0.487, 0.09, 'Gabled house', 'Its steep roof and carved balcony rise sharply against the blue sky.'),
    sp(0.336, 0.802, 0.05, 'Small figure', 'Someone in pale clothes crosses the drive beside a little dark shape.'),
], ['Metropolitan Museum of Art: View of Marly-le-Roi from Coeur-Volant', 'https://www.metmuseum.org/art/collection/search/437682'])
A('MET437684', 'The Road from Moret to Saint-Mammès', 'Slender poplars form a screen in front of a road, a white house with a red roof and a few passers-by.\nSisley spent his later years near Moret, south of Paris. Quick, separate strokes make the leaves and grass quiver, so that the whole view seems stirred by a fresh breeze.', [
    sp(0.212, 0.660, 0.09, 'Red-roofed house', 'The warm roof is the strongest note of colour among the greens.'),
    sp(0.436, 0.734, 0.05, 'Walkers', 'Small figures make their way along the sunlit road past the trees.'),
], ['Metropolitan Museum of Art: The Road from Moret to Saint-Mammès', 'https://www.metmuseum.org/art/collection/search/437684'])
A('MET437685', 'The Road from Versailles to Louveciennes', 'A broad tree leans over a country road where people walk beneath a heavy, restless sky.\nSisley was the most devoted landscape painter among the Impressionists. Cool blues and greys, set against the green verge and pinkish fields, suggest a changeable day with rain perhaps not far off. The mood is quiet.', [
    sp(0.154, 0.223, 0.11, 'Spreading tree', 'Dark twisting branches fill the upper left with a mass of leaves.'),
    sp(0.573, 0.790, 0.06, 'Figures on the road', 'A few small people walk and push a barrow along the track.'),
], ['Metropolitan Museum of Art: The Road from Versailles to Louveciennes', 'https://www.metmuseum.org/art/collection/search/437685'])
A('MET437686', 'Rue Eugène Moussoir at Moret: Winter', 'A snowy street leads past house fronts and a long wall under a leaden sky.\nSisley returned to snow scenes throughout his career. Violet, blue and cream strokes show how many colours white can hold, and the few dark figures and bare trees make the cold and stillness easy to feel.', [
    sp(0.381, 0.713, 0.07, 'Villagers', 'Small muffled figures pick their way along the side of the street.'),
    sp(0.921, 0.452, 0.08, 'Bare tree', 'Stark branches stand above the wall against the dull winter sky.'),
], ['Metropolitan Museum of Art: Rue Eugène Moussoir at Moret: Winter', 'https://www.metmuseum.org/art/collection/search/437686'])
A('MET437780', 'Shepherds and Sheep', 'Two herdsmen rest and work among their sheep while dark clouds gather over a rolling valley.\nTeniers, best known for lively peasant scenes in Antwerp, also painted tranquil country subjects. The red jacket and pale fleeces stand out warmly against the brown and olive shadows of the landscape. The mood is calm.', [
    sp(0.163, 0.652, 0.08, 'Resting shepherd', 'He sits with his head propped on his hand, apparently lost in thought.'),
    sp(0.681, 0.652, 0.07, 'Red jacket', 'The second herdsman bends among the flock in a bright coat.'),
], ['Metropolitan Museum of Art: Shepherds and Sheep', 'https://www.metmuseum.org/art/collection/search/437780'])
A('MET437846', 'Going to Market', 'A woman riding a donkey drives a flock of sheep down a misty lane toward the viewer, with a dog at their side.\nTroyon was admired for his paintings of farm animals. Low sunlight glows through the haze, casting long shadows that lead the eye into the morning scene. The air feels cool.', [
    sp(0.543, 0.546, 0.09, 'Rider', 'She sits sideways among the panniers, her face pale in the mist.'),
    sp(0.778, 0.856, 0.07, 'Dog', 'The little animal bounds along the edge of the path.'),
], ['Metropolitan Museum of Art: Going to Market', 'https://www.metmuseum.org/art/collection/search/437846'])
A('MET437939', 'The Highland Family', "In a smoky cottage a man in Highland dress sits with a baby held up to him, while a child and dog stand near.\nWilkie toured Scotland's traditions with a storyteller's eye. Warm light picks out the family from deep shadow, honouring domestic affection in a humble home. The room glows.", [
    sp(0.710, 0.484, 0.09, 'Father and infant', 'The seated man reaches toward the baby in its white clothes.'),
    sp(0.458, 0.746, 0.07, 'Dog', 'A black and white dog waits patiently beside the hearth.'),
], ['Metropolitan Museum of Art: The Highland Family', 'https://www.metmuseum.org/art/collection/search/437939'])
A('MET437987', 'On the Beach, Dieppe', 'Fashionably dressed holidaymakers gather on the sand below a great cloudy sky, with a jetty and sail beyond.\nBoudin made beach scenes of the Normandy coast his speciality. Deft touches of white, blue and red describe wind-blown clothes, and the young Monet learned much from this way of painting outdoors.', [
    sp(0.25, 0.668, 0.1, 'Promenaders', 'Wide skirts and dark coats cluster together against the sea breeze.'),
    sp(0.861, 0.793, 0.05, 'Little dog', 'A small black and white dog stands alone on the sand.'),
], ['Metropolitan Museum of Art: On the Beach, Dieppe', 'https://www.metmuseum.org/art/collection/search/437987'])
A('MET437996', 'Roses and Lilies', 'White lilies rise from a tall glass beside a bowl heaped with pale and pink roses.\nFantin-Latour painted flowers with patient observation, and they found eager buyers in Britain. The plain brown background lets each petal stand out, and the water and stems show through the clear glass. The effect is calm.', [
    sp(0.512, 0.261, 0.11, 'Lilies', 'The open white trumpets fan out across the top of the picture.'),
    sp(0.431, 0.803, 0.1, 'Roses', 'Blooms of cream and pink crowd together in a shallow glass bowl.'),
], ['Metropolitan Museum of Art: Roses and Lilies', 'https://www.metmuseum.org/art/collection/search/437996'])
A('MET437997', 'Asters and Fruit on a Table', 'A dark vase of purple and white asters stands among grapes, pears and apples on a wooden table.\nFantin-Latour arranged his still lifes with quiet care. Against a plain grey wall, the textures of petals, fruit skin and porcelain are each rendered with a distinct and sensitive touch. The mood is still.', [
    sp(0.499, 0.334, 0.11, 'Asters', 'Dense round heads in violet, crimson and white fill the vase.'),
    sp(0.749, 0.803, 0.1, 'Fruit', 'Golden pears and bright apples gather at the right of the table.'),
], ['Metropolitan Museum of Art: Asters and Fruit on a Table', 'https://www.metmuseum.org/art/collection/search/437997'])
A('MET438010', 'Nini in the Garden (Nini Lopez)', 'A young woman in a dark hat sits reading or sewing among sunlit leaves, with a house glimpsed behind.\nRenoir often used Nini as a model in the 1870s. Dabs of blue, yellow and pink dissolve the path and foliage into flickering light, so that figure and garden merge. The mood is warm.', [
    sp(0.324, 0.340, 0.07, 'Face', 'Her face is lightly shaded beneath the brim of the dark hat.'),
    sp(0.455, 0.886, 0.11, 'Dappled path', 'Violet and pink patches show sunlight falling across the ground.'),
], ['Metropolitan Museum of Art: Nini in the Garden (Nini Lopez)', 'https://www.metmuseum.org/art/collection/search/438010'])
A('MET438012', 'Bouquet of Chrysanthemums', 'A lavish bunch of red, yellow and white chrysanthemums bursts from a small dark vase.\nRenoir said he found flower painting a relaxing way to experiment with colour. Loose, rich strokes give the blooms their shaggy texture, while the brown wall and pale table keep attention on the bouquet. The effect is joyful.', [
    sp(0.493, 0.335, 0.14, 'Blooms', 'Shaggy heads of many colours overlap in a generous rounded mass.'),
    sp(0.505, 0.816, 0.07, 'Dark vase', 'The glossy vessel is almost hidden beneath the weight of flowers.'),
], ['Metropolitan Museum of Art: Bouquet of Chrysanthemums', 'https://www.metmuseum.org/art/collection/search/438012'])
A('MET438015', 'Gray Weather, Grande Jatte', 'Boats lie on the Seine, framed by slender tree trunks, with the village of the far bank under a pale sky.\nSeurat built the picture from small dots of separate colour, and added a painted border. The muted light and careful order give the riverside a hushed, lasting calm. Nothing moves.', [
    sp(0.559, 0.659, 0.07, 'Moored boat', 'A sturdy craft with a short mast rests near the grassy bank.'),
    sp(0.116, 0.295, 0.08, 'Tree trunks', 'Slim leaning stems frame the view of the water on the left.'),
], ['Metropolitan Museum of Art: Gray Weather, Grande Jatte', 'https://www.metmuseum.org/art/collection/search/438015'])
A('MET438101', 'Campo Santa Maria Zobenigo, Venice', 'The richly carved front of a church and its tall bell tower overlook a sunny Venetian square.\nCanaletto painted such views for visitors, many of them British. Crisp drawing records every window and statue, while small figures strolling and talking bring the open space to life. The light is clear.', [
    sp(0.763, 0.421, 0.12, 'Church front', 'Columns, statues and reliefs crowd the grand white facade. They gleam.'),
    sp(0.631, 0.371, 0.06, 'Bell tower', 'A brick campanile with a pointed spire rises beside the church.'),
], ['Metropolitan Museum of Art: Campo Santa Maria Zobenigo, Venice', 'https://www.metmuseum.org/art/collection/search/438101'])
A('MET438102', 'The Grand Canal, Venice, Looking Southeast', "Gondolas cross the broad green water of the Grand Canal between rows of palaces.\nCanaletto was the great painter of his native city's views. A clear blue sky and sharp sunlight define each facade, and a tall bell tower at the right anchors the long perspective. Boats animate the water.", [
    sp(0.846, 0.365, 0.06, 'Bell tower', 'The slender red campanile with its spire stands above the roofs.'),
    sp(0.470, 0.895, 0.09, 'Gondolas', 'Black boats with their standing rowers glide across the foreground.'),
], ['Metropolitan Museum of Art: The Grand Canal, Venice, Looking Southeast', 'https://www.metmuseum.org/art/collection/search/438102'])
A('MET438103', "Campo Sant'Angelo, Venice", 'Long evening shadows fall across a paved square with a leaning bell tower, wellheads and many small figures.\nCanaletto records the daily life of the city away from the Grand Canal. Strong contrasts of light and shade organise the buildings and give the space great depth. The mood is calm.', [
    sp(0.419, 0.449, 0.08, 'Bell tower', 'The tall brick tower with its pointed top dominates the square.'),
    sp(0.320, 0.813, 0.05, 'Wellhead', 'A stone well served the neighbourhood with rainwater collected below ground.'),
], ["Metropolitan Museum of Art: Campo Sant'Angelo, Venice", 'https://www.metmuseum.org/art/collection/search/438103'])
A('MET438106', 'Warwick Castle', 'The long walls and towers of an English castle stretch above a green meadow where people stroll.\nCanaletto worked in England for some years, adapting his Venetian clarity to country seats. A wide, luminous sky and finely drawn masonry make the medieval fortress look calm and orderly. The mood is serene.', [
    sp(0.523, 0.651, 0.11, 'Castle', 'Pale stone ranges and towers are described window by window.'),
    sp(0.283, 0.890, 0.06, 'Figures on the lawn', 'Small groups sit and walk on the grass in the foreground.'),
], ['Metropolitan Museum of Art: Warwick Castle', 'https://www.metmuseum.org/art/collection/search/438106'])
A('MET438116', 'The Villa Loredan, Paese', 'A white country villa and its outbuildings sit beyond a wide lawn dotted with tiny figures.\nGuardi was a Venetian painter with a light, nervous touch. Here he turns inland, setting quick flecks of colour for elegant visitors against broad greens and a soft, hazy sky. The scene feels airy.', [
    sp(0.512, 0.583, 0.07, 'Villa', 'The pale house with its tall windows is the focus of the view.'),
    sp(0.161, 0.843, 0.08, 'Visitors', 'A few people in coats, one in bright red, gather at the left.'),
], ['Metropolitan Museum of Art: The Villa Loredan, Paese', 'https://www.metmuseum.org/art/collection/search/438116'])
A('MET438117', 'The Island of San Michele, Venice', "Boats and gondolas dot the shimmering lagoon before an island with a domed chapel and bell tower.\nGuardi's views are looser and more atmospheric than those of Canaletto. Flickering strokes suggest ripples, rigging and figures, and pale blue water melts into the sky. The effect is light and airy, full of movement.", [
    sp(0.357, 0.562, 0.08, 'Church and tower', 'A white dome and tall campanile mark the island. Both catch light.'),
    sp(0.501, 0.871, 0.07, 'Gondola', 'A dark boat with a cabin is rowed slowly across the foreground.'),
], ['Metropolitan Museum of Art: The Island of San Michele, Venice', 'https://www.metmuseum.org/art/collection/search/438117'])
A('MET438380', 'Fishing Boats on a River', 'Brown-sailed fishing boats rest on glassy water beneath towering clouds.\nSalomon van Ruysdael painted this late in his career. The low horizon leaves most of the panel to the sky, and the soft reflections and distant sails convey the hush of a still evening on a Dutch waterway. Nothing stirs.', [
    sp(0.288, 0.573, 0.1, 'Brown sails', 'The tallest boat spreads its dark canvas against the pale sky.'),
    sp(0.919, 0.825, 0.06, 'Rowing boat', 'Men crowd a small craft at the right of the picture.'),
], ['Metropolitan Museum of Art: Fishing Boats on a River', 'https://www.metmuseum.org/art/collection/search/438380'])
A('MET438381', "View from the Quai d'Orsay", "A great crane stands on a sunlit quay beside the Seine, with barges, horses and workers, and Paris beyond.\nJongkind, a Dutch painter working in France, observed the city's working life. His fresh, broken handling of sky and light was much admired by the young Impressionists. The city glows.", [
    sp(0.61, 0.513, 0.09, 'Crane', 'The dark timber frame rises sharply against the cloudy sky.'),
    sp(0.834, 0.684, 0.06, 'Horses', 'A team waits on the quay near the foot of the crane.'),
], ["Metropolitan Museum of Art: View from the Quai d'Orsay", 'https://www.metmuseum.org/art/collection/search/438381'])
A('MET438738', 'Haystacks, Morning, Éragny', 'Rounded haystacks sit in an orchard below a tall line of poplars, while a lone worker crosses the grass.\nPissarro lived at Éragny for many years and painted its fields in every season. Small, dense strokes of green and gold give the morning a warm, gentle shimmer. The air feels still.', [
    sp(0.270, 0.745, 0.09, 'Haystack', 'A domed heap of hay glows in the low morning sunlight.'),
    sp(0.744, 0.771, 0.05, 'Worker', 'A single figure stands among the young fruit trees. Work goes on.'),
], ['Metropolitan Museum of Art: Haystacks, Morning, Éragny', 'https://www.metmuseum.org/art/collection/search/438738'])
A('MET441104', 'Still Life with Flowers and Prickly Pears', 'A white jug brimming with flowers stands on a cloth scattered with plump prickly pears.\nRenoir painted this in the mid 1880s, when his drawing had become firmer. The patterned hanging behind, the soft petals and the solid fruit set different textures side by side. The colours are warm and rich.', [
    sp(0.538, 0.23, 0.11, 'Flowers', 'Clusters of rust, pink and white blooms spill over the jug.'),
    sp(0.513, 0.73, 0.11, 'Prickly pears', 'Orange and green fruit lie along the folds of the white cloth.'),
], ['Metropolitan Museum of Art: Still Life with Flowers and Prickly Pears', 'https://www.metmuseum.org/art/collection/search/441104'])

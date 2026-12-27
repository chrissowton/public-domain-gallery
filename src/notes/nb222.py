# Batch 222: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA150032', 'Industrial Plant', 'A long white wall, a plain house and one tall brick chimney stand in flat open country under a clear sky.\nAntoine Chintreuil painted this wide, narrow view around the later 1860s. It quietly records industry arriving in the French countryside, treating the factory with the same calm attention as the poplars around it.', [
    sp(0.742, 0.35, 0.1, 'Chimney', 'The slender brick stack rises far above everything else on the horizon.'),
    sp(0.549, 0.67, 0.09, 'White wall', 'A bright enclosure runs across the middle and catches the evening light.'),
    sp(0.122, 0.786, 0.09, 'Track', 'A pale path leads in from the left across the green fields.'),
], ['Cleveland Museum of Art: Industrial Plant', 'https://clevelandart.org/art/1980.246'])
A('CMA140428', 'Gray and Silver: A Nocturne', "Bands of muted olive and grey suggest a river at night, with a dim far bank and faint gleams on the water.\nWalter Greaves, a Chelsea boatman's son who learned from Whistler, painted this between about 1880 and 1900. Almost nothing is described, so the hush of the river becomes the subject.", [
    sp(0.183, 0.209, 0.09, 'Far bank', 'A low dark shape marks the opposite shore against the night sky.'),
    sp(0.305, 0.785, 0.09, 'Reflections', 'A few pale strokes catch what little light lies on the water.'),
    sp(0.61, 0.417, 0.12, 'Haze', 'Thin layers of paint let sky and river melt into one tone.'),
], ['Cleveland Museum of Art: Gray and Silver: A Nocturne', 'https://clevelandart.org/art/1964.361'])
A('CMA170737', 'On the River', 'Passengers sit close together on a river boat as evening light glows behind trees and buildings on the bank.\nThe picture is attributed to Henri-Edmond Cross and dates from about 1900. The cropped view and the large hat in the foreground give the feeling of a glimpse from the next seat.', [
    sp(0.373, 0.386, 0.09, 'White hat', "A broad feathery hat dominates the centre and hides its wearer's face."),
    sp(0.197, 0.449, 0.08, 'Bearded man', 'A man in a dark bowler leans in as if in close talk.'),
    sp(0.757, 0.73, 0.09, 'Child', 'A young passenger in pale clothes sits turned toward the water.'),
], ['Cleveland Museum of Art: On the River', 'https://clevelandart.org/art/2013.258'])
A('CMA146872', 'Indian Camp', 'Dark masses of trees stand against a churning silver sky, with a shadowed clearing below.\nRalph Blakelock painted this around 1890. Travels in the American West in his youth left him with a subject he returned to often, the camp half hidden at dusk, built up in thick, worked paint.', [
    sp(0.753, 0.569, 0.1, 'Tree silhouettes', 'The tallest clump rises black and lacy against the light.'),
    sp(0.447, 0.246, 0.12, 'Sky', 'Scraped and layered greys and whites give the clouds a restless texture.'),
    sp(0.305, 0.769, 0.09, 'Camp ground', 'Flecks of pale paint glimmer in the deep shade near the ground.'),
], ['Cleveland Museum of Art: Indian Camp', 'https://clevelandart.org/art/1972.280'])
A('CMA102067', 'Crémieu, Seen from Chaillonnette', 'Glowing reds and greens describe cliffs, a slope and a ragged tree under a flickering evening sky.\nFrançois-Auguste Ravier, who worked in the country around Lyon, painted it about 1867 to 1872. The paint is laid on thickly, turning the view near the old town of Crémieu into a blaze of colour.', [
    sp(0.651, 0.291, 0.09, 'Ragged tree', 'A tall tree streaked with red stands dark against the sky.'),
    sp(0.437, 0.793, 0.1, 'Bright slope', 'A wedge of vivid green catches the very last light.'),
    sp(0.122, 0.449, 0.09, 'Cliffs', 'Warm rocky walls rise at the left and close the valley.'),
], ['Cleveland Museum of Art: Crémieu, Seen from Chaillonnette', 'https://clevelandart.org/art/1920.724'])
A('CMA170742', 'Study for "Come Rest in this Bosom my own Stricken Deer"', 'In a dim cell a woman kneels and clings to a man, her face lifted toward the light from a barred window.\nAugustus Egg, a British painter of dramatic narrative scenes, made this small oil study. The title quotes a song by Thomas Moore about love that stays faithful through disgrace.', [
    sp(0.563, 0.198, 0.08, 'Her face', 'The pale upturned face is the clearest point in the gloom.'),
    sp(0.905, 0.177, 0.09, 'Barred window', 'Heavy bars over the opening show that this is a prison.'),
    sp(0.302, 0.814, 0.09, 'Patch of light', "Light falls on the floor and the man's legs below the embrace."),
], ['Cleveland Museum of Art: Study for "Come Rest in this Bosom my own Stricken Deer"', 'https://clevelandart.org/art/2013.262'])
A('CMA151519', 'Leaving the Forest, Fontainebleau: Setting Sun', 'A dense screen of autumn oaks fills the canvas, with a small opening where the evening sky glows through.\nThéodore Rousseau, a leader of the Barbizon painters, dated this work 1851. He knew the Forest of Fontainebleau intimately and lingered over tangled branches, rocks and damp ground.', [
    sp(0.498, 0.572, 0.07, 'Opening', 'A warm gap between the trunks draws the eye deep into the wood.'),
    sp(0.488, 0.144, 0.1, 'Bare branches', 'Twisting dead limbs stand out above the russet crowns of the oaks.'),
    sp(0.278, 0.809, 0.09, 'Rocks', 'Pale stones and undergrowth are picked out in the shaded foreground.'),
], ['Cleveland Museum of Art: Leaving the Forest, Fontainebleau: Setting Sun', 'https://clevelandart.org/art/1983.70'])
A('CMA142661', 'Landscape with a Peasant and His Flock', 'A herdsman drives cattle, sheep and goats along a track beneath great oaks, with blue hills in the distance.\nAlexander Joseph Daiwaille painted this Dutch landscape in the 1850s. Smooth detail and a bright, orderly sky give the rustic scene a polished calm.', [
    sp(0.58, 0.82, 0.09, 'Flock', 'Cattle and sheep crowd the path where it comes out of the trees.'),
    sp(0.793, 0.293, 0.11, 'Old oak', 'A leaning trunk and broad canopy frame the right side.'),
    sp(0.132, 0.629, 0.09, 'Distant hills', 'Soft blue slopes open a long view beyond the valley.'),
], ['Cleveland Museum of Art: Landscape with a Peasant and His Flock', 'https://clevelandart.org/art/1966.384'])
A('CMA143272', 'Seascape', 'A wide pale sky hangs over a flat green grey sea, with smoke from small steamers near the horizon.\nHenry Ward Ranger painted it in 1892. Best known later for his woodland scenes, he here keeps the horizon low and lets the light and cloud do most of the work.', [
    sp(0.082, 0.753, 0.07, 'Steamer', 'A dark vessel trails smoke at the left edge of the water.'),
    sp(0.248, 0.739, 0.06, 'Sail', 'A small sail stands up against the bright, hazy distance.'),
    sp(0.530, 0.230, 0.12, 'Clouded sky', 'Creamy strokes of paint build up a soft, luminous overcast.'),
], ['Cleveland Museum of Art: Seascape', 'https://clevelandart.org/art/1967.21'])
A('CMA108978', 'John Childe', 'A man with side whiskers sits at ease, one arm over the chair back and his long hands crossed before him.\nChester Harding, a largely self taught American portrait painter, made this around 1835. The red drape, black cravat and checked waistcoat add colour to a confident, relaxed pose.', [
    sp(0.626, 0.355, 0.08, 'Face', 'A direct, faintly amused look meets the viewer from the chair.'),
    sp(0.263, 0.897, 0.09, 'Hands', 'The loosely crossed hands are a striking part of the composition.'),
    sp(0.802, 0.146, 0.09, 'Red drape', 'A deep red panel behind the head warms the picture.'),
], ['Cleveland Museum of Art: John Childe', 'https://clevelandart.org/art/1927.144'])
A('CMA144462', 'Graves of Travellers, Fort Kearny, Nebraska', 'An immense flat prairie stretches under a heavy sky, broken only by low mounds and a single marker.\nWorthington Whittredge painted this long, narrow study in 1866 while crossing the Plains. The title turns the empty grassland into a memorial to people who died on the way west.', [
    sp(0.702, 0.779, 0.06, 'Grave marker', 'A lone upright post stands small against the open land.'),
    sp(0.407, 0.255, 0.09, 'Sky', 'Layered grey clouds take up much of the narrow canvas.'),
    sp(0.203, 0.766, 0.08, 'Prairie', 'Grass and flowers run unbroken to the distant line of hills.'),
], ['Cleveland Museum of Art: Graves of Travellers, Fort Kearny, Nebraska', 'https://clevelandart.org/art/1969.19'])
A('CMA109628', 'Fruits and Flowers', 'A jug of bright zinnias, a white lidded jar and a bowl of fruit sit on a table draped with striped cloth.\nHenry Lee McFee painted this still life in 1927. Solid, rounded forms and folding drapery show his debt to Cézanne and the lessons of modern French painting.', [
    sp(0.702, 0.292, 0.1, 'Bouquet', 'Red, orange and violet blooms make the liveliest passage of colour.'),
    sp(0.417, 0.506, 0.08, 'Lidded jar', 'The pale jar gives a still centre among the fruit.'),
    sp(0.234, 0.414, 0.09, 'Fruit bowl', 'Apples and pears are piled on a raised glass dish.'),
], ['Cleveland Museum of Art: Fruits and Flowers', 'https://clevelandart.org/art/1928.258'])
A('CMA157243', 'John Scoville', 'A man in a dark coat and frilled white shirt looks out from within a softly painted oval.\nEzra Ames, the leading portrait painter of Albany, New York, made it around 1810. The clear light on the face and crisp linen stand out strongly against the plain ground.', [
    sp(0.477, 0.344, 0.08, 'Face', 'Bright light models the brow, nose and steady grey eyes.'),
    sp(0.384, 0.605, 0.08, 'Frilled shirt', 'A ruffle of white linen runs down below the tall collar.'),
    sp(0.623, 0.814, 0.09, 'Dark coat', 'The broad black coat forms a simple, weighty base for the head.'),
], ['Cleveland Museum of Art: John Scoville', 'https://clevelandart.org/art/1994.118'])
A('CMA117783', 'In the Woods', 'A girl in a straw hat sits sorting flowers on the grass, dwarfed by the deep green forest around her.\nGeorge Inness painted this in 1866. The small bright figure gives a focus to the cool shade and shows how enveloping he could make a woodland interior.', [
    sp(0.626, 0.824, 0.07, 'Girl with flowers', 'Her blue jacket and pale skirt shine out in the dim glade.'),
    sp(0.418, 0.376, 0.09, 'Old trunk', 'A dark leaning trunk rises high above the small seated figure.'),
    sp(0.794, 0.125, 0.1, 'Canopy', 'Dense leaves close overhead and almost shut out the sky.'),
], ['Cleveland Museum of Art: In the Woods', 'https://clevelandart.org/art/1938.40'])
A('CMA102101', 'Japanese Boy Building a Man-of-War', 'A boy with a baby tied on his back crouches in the sand to finish a toy warship decked with flags.\nThe American painter J. C. Arter dated this scene 1895, during a time spent working in Japan. The rising sun flags reflect the national mood of the years around the war with China.', [
    sp(0.529, 0.389, 0.08, 'Young builder', 'He bends intently over his model with a flag in hand.'),
    sp(0.712, 0.303, 0.07, 'Baby', "The sleeping infant rides bundled in pink on the boy's back."),
    sp(0.264, 0.62, 0.1, 'Toy ship', 'Bamboo, matting and small flags make up the homemade vessel.'),
], ['Cleveland Museum of Art: Japanese Boy Building a Man-of-War', 'https://clevelandart.org/art/1920.752'])
A('CMA146873', 'Figures on a Terrace', 'Richly dressed figures gather on a shadowy terrace beneath golden foliage.\nThe work is attributed to Adolphe Monticelli, who loved festive park scenes recalling the age of Watteau. Thick, jewel-like touches of paint make dresses, leaves and stone shimmer together in the half light.', [
    sp(0.153, 0.675, 0.09, 'Left group', 'Costumed figures cluster together, their robes flecked with red and gold.'),
    sp(0.508, 0.276, 0.11, 'Golden leaves', 'A heavy crown of foliage glows above the middle of the scene.'),
    sp(0.763, 0.675, 0.09, 'Right group', 'Darker figures in green and black gather across the open paving.'),
], ['Cleveland Museum of Art: Figures on a Terrace', 'https://clevelandart.org/art/1972.281'])

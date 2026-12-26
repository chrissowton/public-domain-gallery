# Batch 185: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435715', 'Portrait of a Seated Man', 'A man with long hair and a plain white collar sits sideways in a chair, one hand resting on his knee.\nTer Borch made quiet, restrained portraits of prosperous Dutch citizens. The black clothes almost merge with the grey wall, so that the face, collar and hands stand out, while a tall hat waits on the table beside him.', [
    sp(0.412, 0.282, 0.08, 'Face', 'A ruddy complexion and steady gaze give the sitter a direct and thoughtful presence.'),
    sp(0.85, 0.574, 0.08, 'Tall hat', 'The high-crowned hat rests on a red table covering at his side, a sign of rank.'),
], ['Metropolitan Museum of Art: Portrait of a Seated Man', 'https://www.metmuseum.org/art/collection/search/435715'])
A('MET435716', 'The Van Moerkerken Family', 'A husband and wife pose with their small child against a dark wall hung with their coats of arms.\nTer Borch turns a formal family portrait into a tender moment. The father dangles a pocket watch before the child, a gesture that may suggest the passing of time and the hopes of parents for a long and well ordered life.', [
    sp(0.353, 0.543, 0.07, 'Pocket watch', 'The father holds up a watch, drawing the eyes of the family to it.'),
    sp(0.117, 0.146, 0.08, 'Coats of arms', 'The painted shields record the two family lines joined by the marriage.'),
], ['Metropolitan Museum of Art: The Van Moerkerken Family', 'https://www.metmuseum.org/art/collection/search/435716'])
A('MET435749', 'On the Beach at Trouville', 'Fashionable holidaymakers gather on the sand under a broad pale sky, beside a wheeled bathing hut drawn by a horse.\nBoudin painted the Normandy resorts many times, catching the new habit of seaside holidays. Small quick touches of colour suggest the crinolines, parasols and dogs, while the sky and sea fill most of the little panel.', [
    sp(0.356, 0.734, 0.08, 'Holidaymakers', 'Ladies in wide skirts and gentlemen in dark coats stand facing the water.'),
    sp(0.661, 0.661, 0.08, 'Bathing hut', 'A covered cart pulled by a horse carried bathers into the sea in privacy.'),
], ['Metropolitan Museum of Art: On the Beach at Trouville', 'https://www.metmuseum.org/art/collection/search/435749'])
A('MET435761', 'Portrait of a Man', 'A man in a tall red cap raises his joined hands in prayer against a dark blue background.\nBouts was a leading painter in Louvain. The sharp light on the lined face and the precise painting of skin and cloth make the sitter intensely real, and the praying hands suggest the panel once faced a devotional image.', [
    sp(0.496, 0.448, 0.09, 'Face', 'Every crease and the faint stubble are described with patient care.'),
    sp(0.705, 0.924, 0.07, 'Joined hands', 'His fingers meet in prayer at the lower edge of the picture.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/435761'])
A('MET435866', 'Apples', 'Two clusters of red and yellow apples lie on a bare surface of soft blue and ochre.\nCézanne used simple fruit to study how colour can build solid form. Each apple is shaped by patches of warm and cool paint and ringed by strong contours, and parts of the canvas are left thinly covered and open.', [
    sp(0.212, 0.182, 0.09, 'Upper group', 'A few apples sit apart near the top, each turned at a slightly different angle.'),
    sp(0.498, 0.742, 0.1, 'Lower cluster', 'The crowded fruit presses together, casting small blue shadows on the surface.'),
], ['Metropolitan Museum of Art: Apples', 'https://www.metmuseum.org/art/collection/search/435866'])
A('MET435874', 'The House with the Cracked Walls', 'A tall deserted house split by a jagged crack rises from rocks and scrubby trees under a deep blue sky.\nCézanne painted this abandoned building near his home in Provence. The crack gives the scene an unusual drama, while patches of ochre, green and violet knit rocks, walls and foliage into one firm design.', [
    sp(0.570, 0.301, 0.08, 'The crack', 'A dark fissure runs down the front of the house from roof to base.'),
    sp(0.839, 0.734, 0.1, 'Pale rocks', 'Large boulders tumble across the foreground in blocks of white and grey.'),
], ['Metropolitan Museum of Art: The House with the Cracked Walls', 'https://www.metmuseum.org/art/collection/search/435874'])
A('MET435875', 'Madame Cézanne (Hortense Fiquet, 1850–1922) in the Conservatory', "The painter's wife sits in a dark dress among plants and a flowering tree, hands folded in her lap.\nCézanne painted Hortense Fiquet many times. Her oval face is calm and almost mask-like, and large areas are left freely brushed, so that the warm wall, foliage and figure seem to share the same space and light.", [
    sp(0.459, 0.24, 0.08, 'Face', 'Smoothly modelled and very still, it shows little outward feeling.'),
    sp(0.686, 0.845, 0.07, 'Folded hands', 'Her hands rest together, painted more sketchily than the face.'),
], ['Metropolitan Museum of Art: Madame Cézanne (Hortense Fiquet, 1850–1922) in the Conservatory', 'https://www.metmuseum.org/art/collection/search/435875'])
A('MET435878', 'Mont Sainte-Victoire', 'The great limestone mountain near Aix rises above a patchwork of fields, houses and trees.\nThis view was one of the subjects Cézanne returned to again and again in his last years. Small square strokes of green, ochre and blue build the land and sky alike, pointing the way toward later abstract painting.', [
    sp(0.386, 0.274, 0.09, 'Mountain', 'Its sharp peak and long ridge are outlined in shades of blue and violet.'),
    sp(0.214, 0.617, 0.07, 'Farm buildings', 'A pale house with a warm roof sits among the blocks of foliage.'),
], ['Metropolitan Museum of Art: Mont Sainte-Victoire', 'https://www.metmuseum.org/art/collection/search/435878'])
A('MET435883', 'Still Life with Apples and Pears', 'Apples and pears rest on a plate and a wooden table that tilts gently toward the viewer.\nCézanne deliberately bends the rules of perspective, showing the tabletop, plates and wall from slightly different viewpoints. The warm fruit glows against cool blues and greys, and the whole arrangement feels firmly balanced.', [
    sp(0.574, 0.359, 0.09, 'Red apple', 'A large red and yellow fruit anchors the group on the right side.'),
    sp(0.477, 0.871, 0.1, 'Table edge', 'The wooden boards and their uneven lines lead the eye across the picture.'),
], ['Metropolitan Museum of Art: Still Life with Apples and Pears', 'https://www.metmuseum.org/art/collection/search/435883'])
A('MET435964', 'Landscape with Figures (Les Bohémiens)', 'A spreading tree fills the left side while a small group of travellers stands against the evening sky.\nCorot painted this late in life, when his soft silvery landscapes were widely admired. The figures give scale and a touch of story, but the real subject is the gentle glow of dusk seen through the branches.', [
    sp(0.275, 0.336, 0.12, 'Great tree', 'Its dense crown and twisting limbs dominate the left half of the view.'),
    sp(0.721, 0.766, 0.06, 'Travellers', 'A few figures pause together, one stretching out an arm toward the distance.'),
], ['Metropolitan Museum of Art: Landscape with Figures (Les Bohémiens)', 'https://www.metmuseum.org/art/collection/search/435964'])
A('MET435966', 'Boatman among the Reeds', "Slender trees lean over a still lake as a man poles a boat through the reeds under a cloudy sky.\nThis is typical of the lyrical landscapes of Corot's maturity. Feathery strokes of grey and green dissolve the foliage into the air, creating a mood of memory and quiet rather than a precise record of a place.", [
    sp(0.814, 0.802, 0.05, 'Boatman', 'A small figure in a white shirt works his boat among the tall reeds.'),
    sp(0.58, 0.456, 0.1, 'Slender tree', 'Its thin branches spread like a veil against the pale clouds.'),
], ['Metropolitan Museum of Art: Boatman among the Reeds', 'https://www.metmuseum.org/art/collection/search/435966'])
A('MET435976', 'The Letter', 'A young woman sits in an armchair with a letter open in her lap, her head bowed in thought.\nCorot is best known for landscapes, but he also painted women in quiet interiors. The pose recalls Dutch paintings of letter readers, and the warm browns and creamy dress give the moment a gentle stillness.', [
    sp(0.466, 0.282, 0.08, 'Bowed head', 'Her lowered eyes and red ribbon draw attention to her absorbed expression.'),
    sp(0.782, 0.72, 0.06, 'Letter', 'The white paper in her fingers is the centre of the story.'),
], ['Metropolitan Museum of Art: The Letter', 'https://www.metmuseum.org/art/collection/search/435976'])
A('MET435987', 'A Village Street: Dardagny', 'A sunny lane runs between old village houses, one with a wooden stair and balcony, under a bright sky.\nCorot visited Dardagny, near Geneva, several times. Clear light and crisp shadows give the humble buildings real weight, and a woman by the steps and a small cat bring quiet life to the street.', [
    sp(0.808, 0.703, 0.06, 'Woman by the stair', 'She stands at the foot of the steps in a pale apron, busy with her work.'),
    sp(0.329, 0.777, 0.04, 'Cat', 'A small dark cat crosses the sunlit ground in the middle of the lane.'),
], ['Metropolitan Museum of Art: A Village Street: Dardagny', 'https://www.metmuseum.org/art/collection/search/435987'])
A('MET436000', 'Madame Frederic Breyer (Fanny Hélène Van Bruyssel, 1830–1894)', "A young woman in a dark dress with a red brooch sits with clasped hands before a shadowy wooded ground.\nCourbet painted this during a stay in Brussels. The strong light on the face and hands against deep darkness shows his admiration for the old masters, while the sitter's direct gaze feels modern and candid.", [
    sp(0.444, 0.270, 0.08, 'Face', 'Her pale features and level gaze emerge clearly from the dark setting.'),
    sp(0.300, 0.901, 0.08, 'Clasped hands', 'Interlaced fingers are painted with close attention at the bottom of the canvas.'),
], ['Metropolitan Museum of Art: Madame Frederic Breyer (Fanny Hélène Van Bruyssel, 1830–1894)', 'https://www.metmuseum.org/art/collection/search/436000'])
A('MET436010', 'A Brook in the Forest', 'A shallow stream slips over stones through a dense green wood where little sky can be seen.\nCourbet often painted the forest brooks of his native region in eastern France. Thick paint, dragged and scraped, gives rocks and water a physical presence, and the enclosed space invites a sense of cool seclusion.', [
    sp(0.478, 0.779, 0.08, 'Boulder', 'A large rock sits in the stream, catching light among the darker greens.'),
    sp(0.342, 0.657, 0.08, 'Still water', 'The dark pool reflects the overhanging branches of the surrounding trees.'),
], ['Metropolitan Museum of Art: A Brook in the Forest', 'https://www.metmuseum.org/art/collection/search/436010'])
A('MET436062', 'Piping Shepherds', 'A boy plays a pipe while an older shepherd holds bagpipes, with sheep, cattle and a dog around them.\nCuyp bathes the scene in soft golden light, a quality for which he became famous. The wide river landscape and resting companion turn a simple moment of country leisure into an image of harmony and ease.', [
    sp(0.367, 0.496, 0.07, 'Piper', 'The standing boy in a broad hat plays for his companions.'),
    sp(0.37, 0.901, 0.05, 'Dog', 'A small spotted dog stoops in the foreground, sniffing the sandy ground.'),
], ['Metropolitan Museum of Art: Piping Shepherds', 'https://www.metmuseum.org/art/collection/search/436062'])
A('MET436080', 'The Banks of the Oise', 'A broad calm river mirrors a line of autumn trees and distant houses under a clear evening sky.\nDaubigny often painted from a small boat fitted out as a studio, which let him study water from the middle of the stream. His fresh, open approach was an important example for the Impressionists.', [
    sp(0.236, 0.312, 0.08, 'Tall trees', 'Golden and green crowns rise along the left bank above the water.'),
    sp(0.595, 0.852, 0.09, 'Reflections', 'The smooth surface repeats the colours of the sky and shore.'),
], ['Metropolitan Museum of Art: The Banks of the Oise', 'https://www.metmuseum.org/art/collection/search/436080'])
A('MET436088', 'Portejoie on the Seine', 'Dark clouds gather over a riverside hamlet whose white houses and poplar are reflected in the water.\nDaubigny travelled the rivers of northern France looking for such quiet places. The heavy sky and broad brushwork capture changeable weather, while a few small figures and a boat hint at daily life along the bank.', [
    sp(0.155, 0.521, 0.08, 'Houses', 'Pale cottage walls catch the last light beneath their dark roofs.'),
    sp(0.364, 0.484, 0.07, 'Poplar', 'A single tall tree stands upright against the heavy clouds.'),
], ['Metropolitan Museum of Art: Portejoie on the Seine', 'https://www.metmuseum.org/art/collection/search/436088'])
A('MET436145', 'Joseph-Henri Altès (1826–1895)', 'A bearded man is shown in strict profile against a warm brown ground.\nAltès was a flautist at the Paris Opéra and a member of the musical circle that Degas knew well. The clean profile recalls Renaissance portraits and medals, while the close study of hair, skin and collar gives it a quiet intensity.', [
    sp(0.297, 0.391, 0.08, 'Profile', 'The sharp outline of nose, brow and beard stands clear against the background.'),
    sp(0.133, 0.074, 0.05, 'Painted name', "The painter's name is written boldly in the upper left corner."),
], ['Metropolitan Museum of Art: Joseph-Henri Altès (1826–1895)', 'https://www.metmuseum.org/art/collection/search/436145'])
A('MET436150', 'Marie Dihau (1843–1935)', 'A woman in a black hat sits in profile at a table, with a patterned carpet bag beside her.\nMarie Dihau was a pianist and singer and a friend of Degas. Painted as if glimpsed in a restaurant, the small picture feels informal and immediate, with the brushwork left loose around the carefully observed face.', [
    sp(0.508, 0.398, 0.08, 'Face', 'Her calm profile and dark earring are the most finished part of the work.'),
    sp(0.192, 0.545, 0.1, 'Carpet bag', 'The bold red, black and white pattern fills the left side.'),
], ['Metropolitan Museum of Art: Marie Dihau (1843–1935)', 'https://www.metmuseum.org/art/collection/search/436150'])
A('MET436162', 'Sulking', 'A man slumps at a cluttered desk while a young woman leans on a chair and looks out at the viewer.\nDegas leaves the story open: the pair may have quarrelled, or may simply have been interrupted in an office. The racing print behind them adds movement and colour to a tense and silent moment.', [
    sp(0.468, 0.349, 0.07, "Woman's glance", 'She looks directly out, as though someone has just entered the room.'),
    sp(0.596, 0.228, 0.1, 'Racing picture', 'A lively print of galloping horses hangs on the wall between the two figures.'),
], ['Metropolitan Museum of Art: Sulking', 'https://www.metmuseum.org/art/collection/search/436162'])
A('MET436174', 'A Woman Ironing', 'A laundress bends over her work, seen as a dark shape against the glare of white linen and a window.\nDegas made many studies of women ironing in Paris. Here the figure is almost a silhouette, painted thinly and freely, so that the gesture of pressing down with both arms becomes the heart of the picture.', [
    sp(0.387, 0.365, 0.08, 'Silhouette', 'Her bowed head and shoulders stand dark against the bright background.'),
    sp(0.286, 0.762, 0.07, 'The iron', 'Both hands bear down on the iron as she presses the cloth.'),
], ['Metropolitan Museum of Art: A Woman Ironing', 'https://www.metmuseum.org/art/collection/search/436174'])
A('MET436175', 'Basket of Flowers', 'A tipped basket spills a mass of bright blooms beneath an arch of climbing plants in a garden.\nDelacroix painted a group of large flower pictures with exhibition in mind. He brings the energy of his history scenes to the subject, setting vivid reds, oranges and whites against deep greens and blue sky.', [
    sp(0.508, 0.760, 0.1, 'Spilled blooms', 'Dahlias, asters and marigolds tumble from the basket across the path.'),
    sp(0.508, 0.196, 0.1, 'Flowering arch', 'A trailing vine with pale blossoms frames the top of the composition.'),
], ['Metropolitan Museum of Art: Basket of Flowers', 'https://www.metmuseum.org/art/collection/search/436175'])
A('MET436177', "George Sand's Garden at Nohant", 'A shaded lawn with a stone table lies among tall dark trees.\nDelacroix was a close friend of the writer George Sand and visited her country house at Nohant. This quiet study records a corner of the park, with a narrow range of deep greens that conveys the coolness of a summer evening.', [
    sp(0.417, 0.702, 0.06, 'Stone table', 'A low table in the clearing suggests a place for reading and talk.'),
    sp(0.478, 0.246, 0.12, 'Tall fir', 'The dark tree rises through the middle and closes off the view.'),
], ["Metropolitan Museum of Art: George Sand's Garden at Nohant", 'https://www.metmuseum.org/art/collection/search/436177'])
A('MET436241', 'Cows Crossing a Ford', 'Herdsmen drive cattle into shallow water across a wide open plain beneath a great cloudy sky.\nDupré was among the French painters who turned to direct study of the countryside, inspired by Dutch and English landscape. The low horizon gives the sky room, and the reflections stretch the calm light across the river.', [
    sp(0.285, 0.774, 0.07, 'Herdsmen', 'A rider with a long stick and a companion guide the animals to the water.'),
    sp(0.59, 0.241, 0.14, 'Towering clouds', 'Bright heaped clouds take up most of the canvas and light the whole scene.'),
], ['Metropolitan Museum of Art: Cows Crossing a Ford', 'https://www.metmuseum.org/art/collection/search/436241'])
A('MET436292', 'Still Life with Roses and Fruit', 'White and cream roses stand in a glass goblet beside a golden pear and a bunch of grapes.\nFantin-Latour was admired for calm, truthful flower pieces, which found eager buyers in England. The plain dark background and polished table let each petal and the bright skin of the fruit glow with soft light.', [
    sp(0.325, 0.327, 0.09, 'Roses', 'Full blooms in ivory tones are built up with delicate, crisp strokes.'),
    sp(0.783, 0.69, 0.07, 'Pear', 'Its warm yellow skin with touches of red makes a bold accent.'),
], ['Metropolitan Museum of Art: Still Life with Roses and Fruit', 'https://www.metmuseum.org/art/collection/search/436292'])
A('MET436320', 'Portrait of a Young Woman', 'A young woman with braided hair leans on a ledge and turns her head aside, within an oval frame.\nFragonard is famous for lively scenes of love and play, and he brought a light touch to portraits too. Soft pinks, creams and pale blue give the sitter a fresh, airy grace typical of French taste of the period.', [
    sp(0.491, 0.282, 0.08, 'Face', 'Rosy cheeks and a sideways glance give her an alert, gentle charm.'),
    sp(0.372, 0.803, 0.08, 'Crossed arms', 'She rests her hands lightly on the stone ledge before her.'),
], ['Metropolitan Museum of Art: Portrait of a Young Woman', 'https://www.metmuseum.org/art/collection/search/436320'])
A('MET436431', 'Charles Rousseau Burney (1747–1819)', 'A man in a bright red coat holds sheets of music and looks calmly out at the viewer.\nBurney was a keyboard player from a well known family of musicians. Gainsborough loved music and had many friends who played, and his quick, feathery brushwork gives the powdered hair, lace and paper a lively sparkle.', [
    sp(0.486, 0.334, 0.08, 'Face', 'The powdered hair frames a thoughtful and friendly expression. He seems at ease.'),
    sp(0.748, 0.866, 0.09, 'Sheet music', 'The pages in his hand announce his profession at a glance.'),
], ['Metropolitan Museum of Art: Charles Rousseau Burney (1747–1819)', 'https://www.metmuseum.org/art/collection/search/436431'])
A('MET436433', 'A Boy with a Cat—Morning', 'A small child in a simple white smock leans against a tree beside a watchful cat.\nLate in life Gainsborough painted imaginative pictures of country children, which he called fancy pictures. The dark woodland and the pale glow of morning surround the small figure with a wistful, dreamlike mood. The mood is tender.', [
    sp(0.439, 0.325, 0.07, "Child's face", 'Large dark eyes look aside as one hand reaches up to the head.'),
    sp(0.222, 0.706, 0.06, 'Cat', "The tabby sits at the child's feet, half hidden in the shadows."),
], ['Metropolitan Museum of Art: A Boy with a Cat—Morning', 'https://www.metmuseum.org/art/collection/search/436433'])
A('MET436448', 'A Farm in Brittany', 'Red-roofed cottages nestle among rounded trees and poplars, with bold bands of green, rose and orange.\nGauguin returned to Brittany between his stays in Tahiti. The strong flat colour and simplified shapes show how far he had moved from Impressionism, turning a rural corner into a decorative and vivid design.', [
    sp(0.254, 0.675, 0.1, 'Cottages', 'White walls and steep red roofs cluster at the left side.'),
    sp(0.742, 0.599, 0.08, 'Golden tree', 'A rounded orange crown glows like a mound above the grass.'),
], ['Metropolitan Museum of Art: A Farm in Brittany', 'https://www.metmuseum.org/art/collection/search/436448'])
A('MET436525', 'Bouquet of Flowers in a Vase', 'A burst of white, yellow and pink blooms fills a vase against a deep blue ground streaked with paint.\nVan Gogh painted this in his final months. Thick short strokes set every petal and leaf in motion, and the single red flower near the vase flares brightly against the cooler colours around it.', [
    sp(0.547, 0.691, 0.07, 'Red blossom', 'One strong red bloom stands out at the lower centre of the bouquet.'),
    sp(0.128, 0.361, 0.09, 'Blue ground', 'Upright strokes of dark blue pulse behind the pale flowers.'),
], ['Metropolitan Museum of Art: Bouquet of Flowers in a Vase', 'https://www.metmuseum.org/art/collection/search/436525'])
A('MET436536', 'Women Picking Olives', 'Women on a ladder and on the ground gather olives in a grove under a pink sky.\nVan Gogh painted this at Saint-Rémy and made more than one version. Soft harmonies of pale green, rose and grey, laid in rhythmic curling strokes, unite the pickers with the twisting trees and rolling ground.', [
    sp(0.504, 0.592, 0.09, 'Pickers', 'One woman stands on the ladder while another waits below with her apron.'),
    sp(0.287, 0.195, 0.11, 'Pink sky', 'Swirls of rose and white give the air a lively, woven texture.'),
], ['Metropolitan Museum of Art: Women Picking Olives', 'https://www.metmuseum.org/art/collection/search/436536'])
A('MET436547', 'Narcisa Barañano Gayoso de Goicoechea', "A young woman in a black lace veil topped with blue ribbons sits holding a closed fan.\nThe sitter was related by marriage to Goya's own family. Her dark dress and mantilla follow Spanish fashion, while the gold chair, pale face and a pink flower at her breast lighten the sober harmony.", [
    sp(0.506, 0.339, 0.08, 'Face', 'A faint smile and dark eyes meet the viewer beneath the lace veil.'),
    sp(0.320, 0.673, 0.07, 'Fan', 'Her hands rest in her lap, holding the folded fan lightly.'),
], ['Metropolitan Museum of Art: Narcisa Barañano Gayoso de Goicoechea', 'https://www.metmuseum.org/art/collection/search/436547'])
A('MET436574', 'Portrait of an Old Man', 'A bald, bearded man with a white ruff and fur-edged coat gazes intently from a grey ground.\nEl Greco painted this in Toledo. Some have thought it a likeness of the artist himself, though that is not certain. Rapid, visible strokes and a narrow range of colour give the face striking nervous life.', [
    sp(0.486, 0.443, 0.08, 'Piercing eyes', 'His wide, watchful gaze is the first thing that holds attention.'),
    sp(0.424, 0.590, 0.09, 'White ruff', 'Loose dabs of white paint form the crisp pleated collar.'),
], ['Metropolitan Museum of Art: Portrait of an Old Man', 'https://www.metmuseum.org/art/collection/search/436574'])
A('MET436596', 'Venice from the Bacino di San Marco', "The waterfront of Venice stretches beyond a crowd of boats, with the Doge's palace and bell tower in view.\nGuardi painted his city with flickering touches that suggest movement and moist air. A wide sky fills the upper half, and masts and gondolas make a busy rhythm across the shining lagoon.", [
    sp(0.301, 0.572, 0.08, "Doge's palace", 'The long pale front of the palace marks the heart of the city.'),
    sp(0.823, 0.385, 0.1, 'Tall sail', 'A raised sail and rigging frame the right side of the harbour.'),
], ['Metropolitan Museum of Art: Venice from the Bacino di San Marco', 'https://www.metmuseum.org/art/collection/search/436596'])
A('MET436615', 'A Banquet', 'Elegantly dressed young people feast, flirt and chat around a long table in a tiled room.\nDirck Hals, brother of Frans Hals, specialised in such merry companies. Silks and lace are painted brightly, while the wine cooler and the servant boy show the comfort of this society and perhaps warn against excess.', [
    sp(0.533, 0.515, 0.07, 'Woman in green', 'Seated in a wide dark green skirt, she is the brightest figure at the table.'),
    sp(0.847, 0.902, 0.05, 'Wine cooler', 'A large stone basin on the floor keeps flasks of wine cool.'),
], ['Metropolitan Museum of Art: A Banquet', 'https://www.metmuseum.org/art/collection/search/436615'])
A('MET436653', 'Woodland Road', 'A rutted track winds past tall oaks and a cottage under a sky full of bright clouds.\nHobbema, a pupil of Ruisdael, made the wooded countryside his speciality. Alternating patches of light and shade lead the eye deep into the view, where small travellers pause on the sandy road. The scene is peaceful.', [
    sp(0.631, 0.417, 0.12, 'Great oak', 'The tallest tree rises in the centre, its leaves finely picked out.'),
    sp(0.59, 0.792, 0.05, 'Travellers', 'Small figures stop to talk where the road bends among the trees.'),
], ['Metropolitan Museum of Art: Woodland Road', 'https://www.metmuseum.org/art/collection/search/436653'])
A('MET436659', 'Derick Berck of Cologne', 'A bearded merchant in black sits behind a red ledge holding a letter, before a green curtain.\nHolbein painted several German merchants working in London. The letter identifies the sitter, and the exact drawing of the face, the sheen of the satin sleeves and the strong flat colours give the portrait great clarity.', [
    sp(0.514, 0.271, 0.08, 'Face', 'His direct gaze and reddish beard are rendered with calm precision.'),
    sp(0.422, 0.918, 0.06, 'Letter', 'The folded paper in his hand bears an address naming him.'),
], ['Metropolitan Museum of Art: Derick Berck of Cologne', 'https://www.metmuseum.org/art/collection/search/436659'])
A('MET436665', 'Lady Lee (Margaret Wyatt, born about 1509)', 'A woman in a dark red gown and jewelled black hood turns in three-quarter view against blue.\nProduced in the workshop of Holbein, the portrait shows a sister of the poet Thomas Wyatt. The gold lettering gives her age, and the neat hands, rose and hanging locket add elegance to a composed likeness.', [
    sp(0.489, 0.261, 0.08, 'Face', 'Pale skin and steady eyes stand out beneath the pearl-edged hood.'),
    sp(0.285, 0.939, 0.07, 'Locket', 'A round golden ornament hangs from a chain below her joined hands.'),
], ['Metropolitan Museum of Art: Lady Lee (Margaret Wyatt, born about 1509)', 'https://www.metmuseum.org/art/collection/search/436665'])
A('MET436787', 'The Pont Neuf', 'Barges line the Seine below an old stone bridge, with the towers of Notre-Dame beyond, under stormy clouds.\nJongkind, a Dutch painter working in France, loved the river life of Paris. His lively touch and attention to changing skies would later encourage Monet and other painters of the open air.', [
    sp(0.323, 0.400, 0.06, 'Notre-Dame', 'The twin towers of the cathedral rise above the rooftops.'),
    sp(0.444, 0.678, 0.08, 'Washing barges', 'Long boats moored by the bridge serve people working along the river.'),
], ['Metropolitan Museum of Art: The Pont Neuf', 'https://www.metmuseum.org/art/collection/search/436787'])
A('MET436963', 'Strawberries', 'A wicker basket heaped with red strawberries sits on a pale cloth against a soft grey wall.\nManet painted small still lifes with great freedom, especially late in life when illness limited larger work. A few bold strokes are enough to make the fruit glisten and the woven basket seem solid.', [
    sp(0.407, 0.409, 0.1, 'Heaped fruit', 'Dabs of red, orange and white make each berry catch the light.'),
    sp(0.903, 0.945, 0.05, 'Painted name', "The painter's name is brushed lightly across the lower right corner."),
], ['Metropolitan Museum of Art: Strawberries', 'https://www.metmuseum.org/art/collection/search/436963'])
A('MET437095', 'Calling the Cows Home', 'A herdsman blows a horn on a ridge against a glowing orange sky while cattle make their way down.\nMillet grew up on a farm in Normandy and painted rural work with dignity. The figure in silhouette and the slow, heavy animals turn an ordinary evening task into something solemn and timeless.', [
    sp(0.691, 0.177, 0.08, 'Horn blower', 'The dark figure raises the horn to summon the herd at dusk.'),
    sp(0.424, 0.636, 0.1, 'Nearest cow', 'A large animal walks toward the viewer out of the shadows.'),
], ['Metropolitan Museum of Art: Calling the Cows Home', 'https://www.metmuseum.org/art/collection/search/437095'])
A('MET437301', 'The Public Garden at Pontoise', 'Townspeople stroll on a sunlit terrace shaded by a tall tree, with gardens rising behind.\nPissarro lived for many years at Pontoise and painted its daily life. Pale sandy ground, fresh greens and small lively figures convey a bright day, painted in the year of the first Impressionist exhibition. It feels airy.', [
    sp(0.651, 0.761, 0.06, 'Child with ball', 'A small child in a blue dress plays on the open ground.'),
    sp(0.335, 0.674, 0.07, 'Strollers', 'Ladies and children walk together at the edge of the terrace.'),
], ['Metropolitan Museum of Art: The Public Garden at Pontoise', 'https://www.metmuseum.org/art/collection/search/437301'])
A('MET437355', 'George Harley Drummond (1783–1855)', 'A young man in riding dress stands beside a glossy bay horse in a landscape.\nRaeburn was the leading portrait painter of Scotland. He lights the sitter boldly against the dark trees and places the horse seen from behind, an unusual arrangement that gives the composition depth and swagger. The effect is grand.', [
    sp(0.254, 0.25, 0.07, 'Face', 'Tousled hair and a confident look suggest youth and self-assurance.'),
    sp(0.627, 0.48, 0.1, 'Horse', "The animal's shining flank fills the right side of the picture."),
], ['Metropolitan Museum of Art: George Harley Drummond (1783–1855)', 'https://www.metmuseum.org/art/collection/search/437355'])
A('MET437378', 'Bouquet in a Chinese Vase', 'A loose bunch of poppies, daisies and other blooms rises from a white porcelain vase on a warm red ground.\nRedon turned in later life from dark, dreamlike drawings to radiant colour. The flowers seem to float, partly real and partly imagined, against a flat backdrop that makes each hue glow.', [
    sp(0.488, 0.797, 0.09, 'Vase', 'The pale vessel with faint decoration gives the bouquet a calm base.'),
    sp(0.762, 0.502, 0.07, 'Poppy', 'A large soft pink flower opens at the right side of the bunch.'),
], ['Metropolitan Museum of Art: Bouquet in a Chinese Vase', 'https://www.metmuseum.org/art/collection/search/437378'])
A('MET437445', 'George Capel, Viscount Malden (1757–1839), and Lady Elizabeth Capel (1755–1834)', "A boy in a pink suit stands with a cane while his sister, seated, trails a garland of flowers.\nReynolds gave children's portraits the grandeur of history painting, posing them like figures from the old masters. The red drapery, park setting and costume recall the age of Van Dyck. The pose is lively.", [
    sp(0.300, 0.299, 0.07, 'Young boy', 'He stands very upright, one hand resting on his hip.'),
    sp(0.861, 0.755, 0.09, 'Flower garland', "Blooms spill from the basket and across his sister's arm."),
], ['Metropolitan Museum of Art: George Capel, Viscount Malden (1757–1839), and Lady Elizabeth Capel (1755–1834)', 'https://www.metmuseum.org/art/collection/search/437445'])
A('MET437547', 'Grainfields', 'A sandy track crosses open farmland toward ripening fields and a windmill under heavy clouds.\nRuisdael was the greatest Dutch landscape painter of his time. The sky takes up most of the canvas, and drifting shadows and bright patches make the plain country feel vast and full of weather. The view feels calm.', [
    sp(0.173, 0.624, 0.05, 'Windmill', 'The dark sails stand out small against the grey horizon.'),
    sp(0.569, 0.22, 0.14, 'Cloudy sky', 'Banks of grey and white cloud roll over the whole landscape.'),
], ['Metropolitan Museum of Art: Grainfields', 'https://www.metmuseum.org/art/collection/search/437547'])
A('MET437586', 'A Country Road', 'Drovers lead cattle along a road past a thatched cottage and tall trees beneath an airy blue sky.\nSalomon van Ruysdael, uncle of Jacob, painted such travellers many times. Light, feathery foliage and towering white clouds give the everyday scene a breezy freshness and a sense of open space. It is a cheerful view.', [
    sp(0.498, 0.881, 0.09, 'Cattle', 'A small herd moves down the sandy road toward the viewer.'),
    sp(0.285, 0.399, 0.1, 'Tall trees', 'Slender crowns lean together above the roof of the cottage.'),
], ['Metropolitan Museum of Art: A Country Road', 'https://www.metmuseum.org/art/collection/search/437586'])
A('MET437656', 'The Gardener', 'A man in a white shirt bends low to his work in a sunny patch of garden between slim trunks.\nThis small early panel shows Seurat experimenting with separate strokes of bright colour, before he developed his system of tiny dots. Blue shadows and yellow light flicker around the simple figure.', [
    sp(0.437, 0.288, 0.09, 'Bent back', 'The broad white shape of the shirt is the focus of the picture.'),
    sp(0.793, 0.64, 0.09, 'Sunlit grass', 'Crisscross touches of yellow and green fill the background with light.'),
], ['Metropolitan Museum of Art: The Gardener', 'https://www.metmuseum.org/art/collection/search/437656'])
A('MET437683', 'Sahurs Meadows in Morning Sun', 'A pale pink meadow runs toward a distant line of hills and thin trees under a clear blue sky.\nSisley painted this during a stay in Normandy. He stayed faithful to Impressionism throughout his career, using broken strokes of fresh colour to catch the clear morning air and long cool shadows.', [
    sp(0.189, 0.380, 0.1, 'Leafy trees', 'A dense green mass rises on the left and casts its shadow.'),
    sp(0.666, 0.807, 0.1, 'Meadow', 'Short strokes of pink, yellow and green suggest dry summer grass.'),
], ['Metropolitan Museum of Art: Sahurs Meadows in Morning Sun', 'https://www.metmuseum.org/art/collection/search/437683'])
A('MET437847', 'Road in the Woods', 'A country road curves through tall trees, where a woman in a white cap walks in the dappled light.\nTroyon began as a landscape painter before becoming known for animals. The close study of foliage and sunlight shows his ties to the painters who worked in the forest of Fontainebleau.', [
    sp(0.547, 0.776, 0.06, 'Walking woman', 'Her dark dress and white cap stand out in a patch of light.'),
    sp(0.756, 0.25, 0.12, 'High foliage', 'Dense leaves rise on the right and frame the bright sky.'),
], ['Metropolitan Museum of Art: Road in the Woods', 'https://www.metmuseum.org/art/collection/search/437847'])
A('MET437872', 'Mariana of Austria (1634–1696), Queen of Spain', 'A young queen in a silver and black gown with an enormous hairstyle rests her hand on a chair.\nMade in the workshop of Velázquez, this follows a court likeness of the second wife of Philip IV. The broad wig, ribbons and stiff skirt express royal dignity more than personal feeling.', [
    sp(0.546, 0.269, 0.08, 'Face', 'Her rouged cheeks and serious mouth sit within the wide wig.'),
    sp(0.090, 0.743, 0.06, 'Hand on chair', 'Her hand rests on the chair back, a sign of rank and composure.'),
], ['Metropolitan Museum of Art: Mariana of Austria (1634–1696), Queen of Spain', 'https://www.metmuseum.org/art/collection/search/437872'])
A('MET437953', 'A Man and a Woman on Horseback', 'Riders halt on a sandy road where a horse draws a sledge, under a broad cloudy sky.\nWouwerman was renowned for small, detailed scenes with horses, often featuring a bright white one as here. Children, dogs and labourers fill the foreground with incident against the cool wintry distance. The pace is unhurried.', [
    sp(0.656, 0.582, 0.07, 'Riders', 'A man in a hat sits astride the white horse beside his companion.'),
    sp(0.365, 0.733, 0.08, 'Draught horse', 'The brown horse waits patiently in harness by the roadside.'),
], ['Metropolitan Museum of Art: A Man and a Woman on Horseback', 'https://www.metmuseum.org/art/collection/search/437953'])
A('MET438100', 'The Grand Canal, Venice, Looking South toward the Rialto Bridge', "Gondolas and cargo boats cross the green water of the Grand Canal between rows of palaces.\nCanaletto's precise views were eagerly bought by British travellers as mementoes of Venice. Clear sunlight picks out windows, chimneys and tiny figures, and the lines of the buildings draw the eye into the distance.", [
    sp(0.840, 0.579, 0.09, 'Market buildings', 'The long arcaded front on the right catches the warm sun.'),
    sp(0.507, 0.923, 0.06, 'Gondola', 'A black boat with standing oarsman glides across the foreground.'),
], ['Metropolitan Museum of Art: The Grand Canal, Venice, Looking South toward the Rialto Bridge', 'https://www.metmuseum.org/art/collection/search/438100'])
A('MET436209', 'An Evening School', 'A schoolmaster sharpens a pen by candlelight while pupils bend over their books in the gloom.\nDou, the first pupil of Rembrandt, led the Leiden school of minutely finished painting. He was celebrated for candlelit scenes, where a single small flame models faces and hands out of deep shadow. The mood is hushed.', [
    sp(0.452, 0.555, 0.05, 'Candle flame', 'The small light is the only source and draws the group together.'),
    sp(0.276, 0.533, 0.08, 'Schoolmaster', "The old man's face and beard glow as he works at the quill."),
], ['Metropolitan Museum of Art: An Evening School', 'https://www.metmuseum.org/art/collection/search/436209'])
A('MET435969', 'The Ferryman', 'A man poles a flat boat across quiet water beneath a tree with delicate bare branches.\nCorot painted many such scenes in his later years, drawing on memory as much as observation. Silvery greys and soft greens blur water, sky and leaves into a single hushed and poetic atmosphere. Nothing stirs much.', [
    sp(0.328, 0.852, 0.07, 'Ferryman', 'The standing figure leans on his pole at the stern of the boat.'),
    sp(0.667, 0.337, 0.11, 'Feathery branches', 'Fine twigs and loose leaves spread across the pale sky.'),
], ['Metropolitan Museum of Art: The Ferryman', 'https://www.metmuseum.org/art/collection/search/435969'])
A('MET435803', "Cosimo I de' Medici (1519–1574)", "A young ruler in polished armour rests his hand on a helmet and gazes to one side.\nBronzino's workshop produced many versions of this official image of the duke of Florence. The gleaming steel and cool, smooth face project power and self-control, the qualities a prince wished to show. The image was widely admired.", [
    sp(0.476, 0.209, 0.08, 'Face', 'His aloof sideways glance gives nothing of his thoughts away.'),
    sp(0.649, 0.626, 0.1, 'Armour', 'Highlights across the plates show a delight in shining metal.'),
], ["Metropolitan Museum of Art: Cosimo I de' Medici (1519–1574)", 'https://www.metmuseum.org/art/collection/search/435803'])
A('MET436047', 'Martin Luther (1483–1546)', "The religious reformer, in black cap and gown, is shown against a clear blue ground.\nCranach was a friend of Luther, and his workshop spread the reformer's likeness widely. The simple design and firm outlines made the face easy to copy and instantly recognisable across Germany. His likeness became famous across Europe.", [
    sp(0.543, 0.376, 0.09, 'Face', 'Firm mouth and watchful eyes convey determination and conviction. The chin is firm.'),
    sp(0.501, 0.115, 0.09, 'Black cap', 'The broad dark beret marks him as a scholar. It suits his office.'),
], ['Metropolitan Museum of Art: Martin Luther (1483–1546)', 'https://www.metmuseum.org/art/collection/search/436047'])

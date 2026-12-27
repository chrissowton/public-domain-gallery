# Batch 224: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA114776', 'Horse Stable', 'A pair of screens shows horses tethered in their stalls while men sit, talk and play below.\nPainted in Japan in the early sixteenth century, stable screens celebrated the fine horses prized by the warrior class. Each animal is given its own colour and lively pose.', [
    sp(0.417, 0.257, 0.06, 'Black horse', 'One spirited animal tosses its head against the rope that holds it.'),
    sp(0.397, 0.375, 0.06, 'Visitors', 'Small groups of men sit on the platform below the stalls.'),
    sp(0.295, 0.77, 0.06, 'White horse', 'A pale horse stands out brightly in the middle of the lower screen.'),
], ['Cleveland Museum of Art: Horse Stable', 'https://clevelandart.org/art/1934.373'])
A('CMA151543', 'Calligraphy and Painting Party', 'A packed hall of artists and onlookers kneels around huge sheets as brushes fly.\nKawanabe Kyōsai, famous for his quick and witty brush, dated this 1880. It shows a gathering where painters and calligraphers performed for an audience, surrounded by finished works.', [
    sp(0.487, 0.762, 0.07, 'Giant character', 'A man wields an enormous brush to write on a sheet spread across the floor.'),
    sp(0.763, 0.532, 0.07, 'Lotus painting', 'A tall panel of lotus leaves stands behind the busy crowd.'),
    sp(0.804, 0.125, 0.07, 'Landscape', 'A freshly painted mountain hangs at the upper right side of the hall.'),
], ['Cleveland Museum of Art: Calligraphy and Painting Party', 'https://clevelandart.org/art/1983.88'])
A('CMA137044', 'Fishing in a Springtime Valley', 'Blue green mountains rise above fields, streams and blossoming groves.\nIke Taiga, a leading painter of the Japanese literati school, built this eighteenth century view from countless small dabs of colour, giving the valley a soft, breathing texture.', [
    sp(0.344, 0.198, 0.07, 'Main peak', 'The tallest summit swells at the head of the valley.'),
    sp(0.369, 0.376, 0.06, 'Hillside village', 'Small roofs cluster on the slope among the trees below the peak.'),
    sp(0.32, 0.803, 0.08, 'Foreground groves', 'Dotted foliage crowds the lower edge in layers of green.'),
], ['Cleveland Museum of Art: Fishing in a Springtime Valley', 'https://clevelandart.org/art/1961.47'])
A('CMA140155', 'The Woodcutter of Luofu', 'Massive mountains built from long, rope like strokes fill the scroll above a wooded stream.\nChen Ruyan painted this in 1366, near the end of the Yuan dynasty. Luofu, a mountain in southern China, was associated with Daoist retreat from the troubled world.', [
    sp(0.459, 0.189, 0.08, 'Summit', 'Rounded peaks pile up toward the top of the silk.'),
    sp(0.372, 0.467, 0.08, 'Central slopes', 'Flowing texture lines give the rock a sense of movement.'),
    sp(0.241, 0.856, 0.08, 'Woodland', 'Dense trees gather along the water at the foot of the mountain.'),
], ['Cleveland Museum of Art: The Woodcutter of Luofu', 'https://clevelandart.org/art/1964.156'])
A('CMA130219', 'Landscape after Jing Hao and Guan Tong', 'Steep cliffs, tall pines and falling water climb a narrow scroll below lines of writing.\nLi Shizhuo, a Qing official and painter, pays tribute to two masters of the tenth century who were famed for monumental mountains. The work uses dry ink with great delicacy.', [
    sp(0.582, 0.062, 0.06, 'Inscription', "The painter's writing and red seals occupy the top of the sheet."),
    sp(0.272, 0.480, 0.07, 'Waterfall cliff', 'Sheer rock faces frame a thin drop of water on the left.'),
    sp(0.838, 0.410, 0.07, 'Tall pines', 'Slender trunks stand high against the right side of the composition.'),
], ['Cleveland Museum of Art: Landscape after Jing Hao and Guan Tong', 'https://clevelandart.org/art/1952.588'])
A('CMA159742', 'Riding in Springtime Mountains', 'Soft, rounded peaks surround a hidden house, with blossoming and leafy trees along the path.\nIke Taiga painted and titled this scene in the eighteenth century. Fine looping lines shape the hills, and pale blue and brown washes suggest the mild air of spring.', [
    sp(0.437, 0.219, 0.08, 'Rounded peaks', 'Tall dome shaped mountains rise one behind another toward the sky.'),
    sp(0.486, 0.501, 0.06, 'Hidden house', 'Roofs nestle among trees in a sheltered hollow below the hills.'),
    sp(0.486, 0.772, 0.08, 'Path and trees', 'Dark topped trees mark the way up from the valley.'),
], ['Cleveland Museum of Art: Riding in Springtime Mountains', 'https://clevelandart.org/art/1997.114'])
A('CMA152424', 'Spring Dancers (Manzai)', 'Two performers dance beneath a budding plum branch, one raising a fan and the other holding a hand drum.\nMiyagawa Chōshun painted this in the early eighteenth century. Manzai entertainers went from house to house at New Year, offering songs and wishes for good fortune.', [
    sp(0.48, 0.522, 0.06, 'Fan dancer', 'A white fan is lifted high above the robed performer.'),
    sp(0.355, 0.772, 0.07, 'Drummer', 'The crouching partner keeps time with a small drum held in one hand.'),
    sp(0.818, 0.261, 0.06, 'Plum branch', 'A single branch in bud marks the start of spring.'),
], ['Cleveland Museum of Art: Spring Dancers (Manzai)', 'https://clevelandart.org/art/1985.252'])
A('CMA151340', 'Gathering of Poetic Immortals with Poem Drafts', 'Monks and poets sit close together with a kettle, beneath columns of lively writing.\nMatsumura Goshun painted these friendly figures in the late eighteenth century, combining quick ink outlines and pale washes with draft poems, so that picture and words share the scroll.', [
    sp(0.511, 0.058, 0.06, 'Poem drafts', 'Small columns of text fill the top of the scroll.'),
    sp(0.731, 0.402, 0.06, 'Upper company', 'Figures in dark and pale robes lean in to talk.'),
    sp(0.423, 0.814, 0.06, 'Lower circle', 'Shaven headed companions sit together at the bottom of the long scroll.'),
], ['Cleveland Museum of Art: Gathering of Poetic Immortals with Poem Drafts', 'https://clevelandart.org/art/1983.188'])
A('CMA135487', 'Winter and Spring Landscape', 'A six panel screen joins pavilions, pines and misty cliffs into one wide ink landscape.\nIt is attributed to Tenshō Shūbun, a monk painter of the fifteenth century whose style shaped Japanese ink painting. Bare paper stands for mist and snow.', [
    sp(0.081, 0.39, 0.05, 'Pavilion', 'Roofs sit among tall pines at the left end of the screen.'),
    sp(0.447, 0.545, 0.05, 'Pines', 'Dark needles stand out against pale rock and haze along the screen.'),
    sp(0.702, 0.402, 0.05, 'Snowy cliff', 'A massive slope rises toward the right hand panels of the set.'),
], ['Cleveland Museum of Art: Winter and Spring Landscape', 'https://clevelandart.org/art/1958.476'])
A('CMA152551', 'Birds on a Peach Branch', 'Two small birds perch among ripening peaches and leaves on a fan shaped piece of silk.\nThis Chinese painting of the Song period shows the close study of nature prized at that time. One bird sits upright while the other bends sharply downward.', [
    sp(0.287, 0.303, 0.06, 'Upright bird', 'A pale breasted bird turns its head toward its companion.'),
    sp(0.729, 0.454, 0.06, 'Bending bird', 'The second bird tips headfirst along the twig to peck below.'),
    sp(0.353, 0.654, 0.07, 'Peaches', 'Round pale fruit hang among soft green leaves near the bottom.'),
], ['Cleveland Museum of Art: Birds on a Peach Branch', 'https://clevelandart.org/art/1985.367'])
A('CMA131335', 'Spring Mist over Jiangnan', 'A twisting pine and dark roofs stand before mist covered water and hills, with a long poem above.\nShitao, one of the most original painters of the early Qing, made this in 1697. Loose dots and wet washes capture the damp spring of the lower Yangzi region.', [
    sp(0.524, 0.200, 0.09, 'Poem', 'Dense columns of writing take up the whole upper sky.'),
    sp(0.353, 0.820, 0.08, 'Pine', 'A gnarled pine spreads across the foreground of the sheet below the poem.'),
    sp(0.779, 0.463, 0.08, 'Misty hills', 'Dark dotted slopes emerge from the white haze across the river.'),
], ['Cleveland Museum of Art: Spring Mist over Jiangnan', 'https://clevelandart.org/art/1954.126'])
A('CMA146030', 'The Peach Blossom Spring', 'Golden cliffs and tall pines surround a winding stream that leads into a secluded valley.\nLiu Du painted this in 1650. The old tale of the Peach Blossom Spring tells of a fisherman who finds a peaceful village cut off from the wars of the outside world.', [
    sp(0.453, 0.198, 0.07, 'Golden peaks', 'Jagged cliffs of warm colour wall in the valley on each side.'),
    sp(0.747, 0.668, 0.07, 'Tall pines', 'A stand of dark green pines rises in the foreground.'),
    sp(0.187, 0.814, 0.05, 'Stream', 'Water at the lower left leads the way into the gorge.'),
], ['Cleveland Museum of Art: The Peach Blossom Spring', 'https://clevelandart.org/art/1971.227'])
A('CMA145207', 'Old Trees by a Cool Spring', 'A great ancient tree draped with hanging vines stands beside a bare companion on a rocky shore.\nLi Shixing painted it in 1326. Old trees that endure harsh seasons were a favourite image of steadfast character among scholar painters of the Yuan dynasty.', [
    sp(0.427, 0.276, 0.08, 'Old tree', 'The tall crown trails long strands of growth from its upper boughs.'),
    sp(0.747, 0.475, 0.07, 'Bare tree', 'Leafless branches reach out beside the larger trunk of the old survivor.'),
    sp(0.158, 0.849, 0.08, 'Rocks', 'Rounded stones line the edge of the spring below the roots.'),
], ['Cleveland Museum of Art: Old Trees by a Cool Spring', 'https://clevelandart.org/art/1970.41'])
A('CMA138542', 'Daoist Retreat in Mountain and Stream', 'Pale cliffs, sparse trees and a winding stream rise in fine, light ink.\nLu Zhi painted this in 1567, after the manner of the Yuan master Ni Zan. The clean, angular rocks and open paper give the retreat an air of cool stillness.', [
    sp(0.736, 0.074, 0.06, 'Inscription', 'A long block of small writing sits beside the peaks.'),
    sp(0.444, 0.464, 0.08, 'Cliffs', 'Flat topped rock walls stand across the middle of the landscape.'),
    sp(0.444, 0.817, 0.07, 'Winding way', 'A thin route threads between bare trees toward the hills.'),
], ['Cleveland Museum of Art: Daoist Retreat in Mountain and Stream', 'https://clevelandart.org/art/1962.43'])
A('CMA97468', 'Ducks and Reeds', 'Ducks rest quietly together on the water among long, bending reeds.\nThis Japanese ink painting of the early seventeenth century uses soft washes for the birds and sharp strokes for the leaves, leaving much to the imagination.', [
    sp(0.363, 0.587, 0.08, 'Resting ducks', 'The birds huddle closely with their heads turned in toward one another.'),
    sp(0.800, 0.566, 0.09, 'Reeds', 'Slender leaves sweep across from the right above the water and the birds.'),
    sp(0.113, 0.326, 0.07, 'Left reeds', 'A second clump leans in to frame the birds at the water.'),
], ['Cleveland Museum of Art: Ducks and Reeds', 'https://clevelandart.org/art/1917.104'])
A('CMA146708', 'Waterfall', 'Thin streams of water fall in parallel lines down a dark mountain face above rocks and pines.\nThe Chinese painting dates from the Yuan dynasty. Its silk has darkened with age, so that the white threads of the falls now stand out all the more.', [
    sp(0.345, 0.607, 0.06, 'Falls', 'Long pale ribbons drop into the pool below far below the cliff.'),
    sp(0.483, 0.187, 0.07, 'Pines', 'Twisted trees crown the top of the cliff of the cliff edge.'),
    sp(0.725, 0.877, 0.05, 'Rocks', 'Boulders break the water at the foot of the scroll.'),
], ['Cleveland Museum of Art: Waterfall', 'https://clevelandart.org/art/1972.157'])
A('CMA143318', 'Sleeping Bird on a Prunus Branch', 'A small bird sleeps, feathers fluffed, on a crooked plum branch against darkened silk.\nThe painting is linked to Bian Wenjin, a court painter of the early Ming dynasty noted for birds and flowers. The wide quiet ground suggests a cold, still evening.', [
    sp(0.544, 0.539, 0.07, 'Sleeping bird', 'Its head is drawn down into a rounded mass of feathers.'),
    sp(0.766, 0.265, 0.07, 'Upper twigs', 'Thin angular shoots reach up to the right of the scroll.'),
    sp(0.351, 0.858, 0.09, 'Old wood', 'The knotted base of the branch is brushed in dark ink.'),
], ['Cleveland Museum of Art: Sleeping Bird on a Prunus Branch', 'https://clevelandart.org/art/1967.249'])
A('CMA160126', 'Magpies and Wild Rabbits', 'Two rabbits feed on a bank below a flowering bush where magpies call.\nThis album leaf is linked to Li Yong, a Chinese painter active in the thirteenth century. Fur, feathers and twigs are described with patient, delicate strokes.', [
    sp(0.379, 0.640, 0.06, 'Crouching rabbit', 'The speckled animal pauses with its ears raised beside the water.'),
    sp(0.639, 0.673, 0.06, 'Feeding rabbit', 'Its companion bends to nibble at the grass on the bank.'),
    sp(0.673, 0.179, 0.05, 'Magpie', 'A black and white bird balances on a thin branch.'),
], ['Cleveland Museum of Art: Magpies and Wild Rabbits', 'https://clevelandart.org/art/1997.87'])
A('CMA150862', 'Mountains and Distant Boats', 'A towering wall of dark ink plunges down one side of a very narrow scroll, opening onto faraway water and peaks.\nNagasawa Rosetsu, a bold pupil of Maruyama Ōkyo, painted it in the late eighteenth century. The sudden change of scale is startling.', [
    sp(0.213, 0.417, 0.07, 'Cliff', 'A single broad stroke of wet ink forms the mountain face.'),
    sp(0.766, 0.657, 0.06, 'Travellers', 'Tiny figures cross a ledge above the drop beside the dark cliff.'),
    sp(0.638, 0.501, 0.07, 'Far peaks', 'Faint outlines float across the open distance beyond the river mouth.'),
], ['Cleveland Museum of Art: Mountains and Distant Boats', 'https://clevelandart.org/art/1982.261'])
A('CMA153353', 'River Village in High Summer', 'Willows, thatched houses and inlets spread toward a rounded mountain.\nZhai Dakun painted this album leaf in 1775 and wrote verses in the corner. Light colour and gentle brushwork convey the heat and ease of summer by the water.', [
    sp(0.677, 0.188, 0.09, 'Mountain', 'A tall domed peak rises over the far shore of the leaf.'),
    sp(0.379, 0.543, 0.09, 'Willows', 'Trailing branches hang above the water and soften the whole river bank.'),
    sp(0.84, 0.866, 0.07, 'Thatched house', 'A small dwelling sits near the lower right bank of the leaf.'),
], ['Cleveland Museum of Art: River Village in High Summer', 'https://clevelandart.org/art/1986.49.5'])
A('CMA160678', 'Monkeys in a Cherry Tree; Monkeys on a Rock Ledge', 'Two hanging scrolls show families of monkeys, one group on a rock and the other swinging in a tree.\nMori Sosen, who painted monkeys so often that he became famous for them, made this pair in the early nineteenth century. Soft fur strokes make them seem alive.', [
    sp(0.166, 0.71, 0.08, 'Ledge group', 'Monkeys crowd together on the rock below red leaves in the left scroll.'),
    sp(0.749, 0.344, 0.08, 'Swinging monkeys', 'The animals hang and clamber among slender boughs of the right scroll.'),
    sp(0.198, 0.313, 0.07, 'Leafy branch', 'A leafy limb stretches across the left scroll from the side.'),
], ['Cleveland Museum of Art: Monkeys in a Cherry Tree; Monkeys on a Rock Ledge', 'https://clevelandart.org/art/1998.425'])

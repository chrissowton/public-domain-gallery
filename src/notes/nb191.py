# Batch 191: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435581', 'Portrait of a Young Man', 'A young man with reddish hair and a dark cap turns toward the viewer with a faint smile.\nAntonello da Messina, born in Sicily, was one of the first Italians to master oil painting in the Netherlandish manner. Soft light models the face against darkness, making the sitter seem strikingly alive and present.', [
    sp(0.382, 0.413, 0.09, 'Direct gaze', 'Clear eyes and a slight smile meet the viewer with confidence.'),
    sp(0.509, 0.209, 0.1, 'Cap and hair', 'A dark cap sits above thick curls of warm copper hair.'),
], ['Metropolitan Museum of Art: Portrait of a Young Man', 'https://www.metmuseum.org/art/collection/search/435581'])
A('MET435585', 'Portrait of a Married Couple (Lorenz Kraffter and Honesta Merz)', 'A man in a fur hat and collar and a woman in a white headdress sit before a window.\nUlrich Apt, a painter of Augsburg, shows the couple side by side in one picture. The detailed landscape behind them and the careful textures of fur and linen display both skill and prosperity.', [
    sp(0.254, 0.289, 0.08, 'Husband', 'His heavy fur hat and broad collar suggest comfortable wealth.'),
    sp(0.742, 0.347, 0.08, 'Wife', 'A full white cap frames her steady and serious face.'),
], ['Metropolitan Museum of Art: Portrait of a Married Couple (Lorenz Kraffter and Honesta Merz)', 'https://www.metmuseum.org/art/collection/search/435585'])
A('MET435663', 'Still Life with Lobster and Fruit', 'A red lobster, peaches, grapes and a tall gilt cup crowd a table draped in dark cloth.\nAbraham van Beyeren specialised in sumptuous displays of costly food and vessels. Glints on glass and metal and a curling lemon peel show off his skill, while hinting that such pleasures pass. The effect is rich.', [
    sp(0.175, 0.679, 0.08, 'Lobster', 'The bright shell is the strongest note of colour in the gloom.'),
    sp(0.593, 0.269, 0.07, 'Gilt cup', 'A tall covered goblet rises above the heaped fruit. It gleams softly.'),
], ['Metropolitan Museum of Art: Still Life with Lobster and Fruit', 'https://www.metmuseum.org/art/collection/search/435663'])
A('MET435670', 'A Young Woman and a Cavalier', 'A man in a plumed hat leans close behind a young woman holding a candlestick and a jug.\nBisschop painted in Dordrecht and was fond of strong light and warm colour. Her red bodice glows against the dark wall, while his gestures suggest flirtation that she does not quite ignore.', [
    sp(0.207, 0.156, 0.08, 'Cavalier', 'He bends over her shoulder with a smile and raised hand.'),
    sp(0.266, 0.595, 0.08, 'Candlestick', 'She holds the dark metal stick as though about to clean it.'),
], ['Metropolitan Museum of Art: A Young Woman and a Cavalier', 'https://www.metmuseum.org/art/collection/search/435670'])
A('MET435673', 'The Outer Harbor of Brest', 'Tall ships, rowing boats and crowds fill the busy naval port of Brest under a glowing sky.\nVan Blarenberghe was admired for views crowded with tiny, accurate figures. Masts, house fronts and quaysides are drawn with patient precision, so that the eye can wander through the daily work of the harbor.', [
    sp(0.279, 0.755, 0.09, 'Tall ships', 'A forest of masts rises from the vessels moored at the left.'),
    sp(0.689, 0.905, 0.09, 'Quayside crowd', 'Hundreds of small people work and stroll along the shore.'),
], ['Metropolitan Museum of Art: The Outer Harbor of Brest', 'https://www.metmuseum.org/art/collection/search/435673'])
A('MET435690', 'Petronella Elias (1648–1667) with a Basket of Fruit', "A young girl in a rose-coloured dress holds a gilded basket heaped with peaches.\nBol, a former pupil of Rembrandt, became a fashionable portraitist in Amsterdam. The child's calm gaze, the pearls in her hair and the rich fruit speak of a prosperous and cherished household. The likeness is tender and dignified.", [
    sp(0.551, 0.334, 0.08, 'Face', 'She looks out steadily, her hair dressed with pearls and ribbons.'),
    sp(0.189, 0.626, 0.09, 'Fruit basket', 'Ripe peaches and leaves are piled in an ornate gilt holder.'),
], ['Metropolitan Museum of Art: Petronella Elias (1648–1667) with a Basket of Fruit', 'https://www.metmuseum.org/art/collection/search/435690'])
A('MET435707', 'Roadside Halt', 'Travellers rest beside a sandy road while a rider on a white horse pauses under tall pines.\nBonington, an English painter trained in France, was admired for fresh colour and fluent touch. A broad cloudy sky fills the upper part of the canvas and gives the scene an airy brightness.', [
    sp(0.491, 0.808, 0.07, 'White horse', 'The rider in red and blue stops to talk with those resting.'),
    sp(0.486, 0.289, 0.1, 'Pines', 'Slender trunks carry dark crowns high against the clouds. They sway gently.'),
], ['Metropolitan Museum of Art: Roadside Halt', 'https://www.metmuseum.org/art/collection/search/435707'])
A('MET435745', "Shepherd's Idyll", 'Young shepherds and shepherdesses rest with their animals among flowers, water and leafy ruins.\nBoucher was the favourite painter of Madame de Pompadour. His imaginary countryside knows no hard work: a youth plays a pipe, garlands are exchanged and the soft blue-green foliage enfolds them all. The mood is gentle and idle.', [
    sp(0.52, 0.741, 0.08, 'Piper', 'The young man reclines among his companions with his instrument.'),
    sp(0.605, 0.543, 0.09, 'Stone fountain', 'A carved relief spouts water behind the happy group. It is moss covered.'),
], ["Metropolitan Museum of Art: Shepherd's Idyll", 'https://www.metmuseum.org/art/collection/search/435745'])
A('MET435814', 'A Basket of Flowers', 'A woven basket overflows with tulips, roses and many smaller blooms on a plain ledge.\nJan Brueghel the Younger continued the flower pieces made famous by his father. Blossoms from different seasons appear together, each painted with care, and fallen petals and stems lie scattered in front. The effect is lush and lively.', [
    sp(0.417, 0.438, 0.1, 'Blossoms', 'White, yellow and red flowers are packed closely together. Some droop low.'),
    sp(0.346, 0.748, 0.09, 'Basket', 'The golden wickerwork is described strand by strand. It is finely plaited.'),
], ['Metropolitan Museum of Art: A Basket of Flowers', 'https://www.metmuseum.org/art/collection/search/435814'])
A('MET435864', 'A Woman with a Dog', 'A young woman holding a small dog stretches out her open hand toward the viewer.\nCeruti, who worked in northern Italy, is known for dignified pictures of ordinary people. The plain dark ground and direct light make the meeting of eyes, gesture and attentive animal unusually immediate. The moment feels alive.', [
    sp(0.513, 0.271, 0.08, 'Face', 'She regards the viewer with a calm, frank expression. She smiles slightly.'),
    sp(0.513, 0.500, 0.07, 'Little dog', 'The pale animal nestles in the crook of her arm.'),
], ['Metropolitan Museum of Art: A Woman with a Dog', 'https://www.metmuseum.org/art/collection/search/435864'])
A('MET435986', 'View of Lormes', 'A long green hill rises with farm buildings and a church along its crest under a pale sky.\nCorot painted this unusually wide view in central France. Simple bands of fields, earth and trees are observed directly, with the clear light and calm structure that later landscape painters admired. The effect is calm.', [
    sp(0.635, 0.274, 0.06, 'Church and farms', 'Small roofs and towers crown the top of the hill.'),
    sp(0.468, 0.767, 0.08, 'Fields', 'Patches of green and ochre step down toward the viewer.'),
], ['Metropolitan Museum of Art: View of Lormes', 'https://www.metmuseum.org/art/collection/search/435986'])
A('MET436006', 'Marine: The Waterspout', 'A dark column of rain and water sweeps down to the sea while waves break on a rocky shore.\nCourbet painted many seascapes on the Normandy coast. Thick paint, partly spread with a knife, gives the surf and cliffs a solid, physical force under the threatening sky. The effect is dramatic.', [
    sp(0.285, 0.249, 0.1, 'Waterspout', 'Slanting dark streaks join the heavy clouds to the sea.'),
    sp(0.193, 0.778, 0.09, 'Breaking wave', 'A foaming crest curls toward the rocks in the foreground.'),
], ['Metropolitan Museum of Art: Marine: The Waterspout', 'https://www.metmuseum.org/art/collection/search/436006'])
A('MET436186', 'Still Life with Silver', 'Silver ewers, gilt dishes and pyramids of fruit are piled before a garden beneath a red curtain.\nDesportes served the French court as a painter of hunts and still lifes. This grand display records the splendour of a princely sideboard, crowned by a carved mask and garlands of flowers. The effect is lavish.', [
    sp(0.495, 0.188, 0.08, 'Carved mask', 'A bearded stone face wreathed in flowers presides over the display.'),
    sp(0.495, 0.751, 0.09, 'Fruit pyramid', 'Peaches and figs are stacked high on silver stands. It towers high.'),
], ['Metropolitan Museum of Art: Still Life with Silver', 'https://www.metmuseum.org/art/collection/search/436186'])
A('MET436221', 'A Couple in an Interior with a Fortune-Teller', 'A finely dressed woman sits by a fire while a gallant and a fortune-teller crowd around her.\nDuck painted lively scenes of company and soldiers in the Dutch Republic. The stiff white ruff and black gown contrast with the loose striped cloak, and the sly gestures hint at trickery. The mood is sly.', [
    sp(0.254, 0.386, 0.07, 'Lady in a ruff', 'She leans back with a smile as the others attend to her.'),
    sp(0.844, 0.732, 0.06, 'Fire', 'A small blaze crackles in the hearth of the bare room.'),
], ['Metropolitan Museum of Art: A Couple in an Interior with a Fortune-Teller', 'https://www.metmuseum.org/art/collection/search/436221'])
A('MET436309', 'Bearded Man with a Velvet Cap', 'An old man with a flowing white beard wears a red velvet cap and a gold chain.\nFlinck studied with Rembrandt and at first worked closely in that manner. Such character heads were not always portraits of particular people, but showed skill in painting age, texture and thoughtful expression. The effect is solemn.', [
    sp(0.553, 0.157, 0.09, 'Red cap', 'Soft velvet folds make a warm accent above the lined forehead.'),
    sp(0.505, 0.544, 0.11, 'White beard', 'Fine strokes follow the curling hairs as they catch the light.'),
], ['Metropolitan Museum of Art: Bearded Man with a Velvet Cap', 'https://www.metmuseum.org/art/collection/search/436309'])
A('MET436521', 'Portrait of a Man', 'A dark-haired man joins his hands in prayer beside a column and a window onto a landscape.\nHugo van der Goes was one of the great painters of fifteenth-century Flanders. The intent profile and clasped hands suggest that the figure once faced a sacred image in a larger work. The mood is devout.', [
    sp(0.496, 0.313, 0.09, 'Face', 'His eyes are fixed with quiet devotion on something beyond the frame.'),
    sp(0.707, 0.856, 0.07, 'Praying hands', 'Long fingers meet in a gesture of reverence. They rest together.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/436521'])
A('MET436588', 'Head of a Young Boy', 'A boy with tousled fair hair turns his head sharply to one side, lips slightly parted.\nGreuze painted many expressive heads of children, which were much collected. The open collar, unbuttoned waistcoat and lively brushwork catch a moment of attention, as though something has just called him. The effect is vivid.', [
    sp(0.648, 0.421, 0.09, 'Turned face', 'His sideways glance and rosy cheek are full of life.'),
    sp(0.592, 0.725, 0.08, 'Waistcoat', 'Round brass buttons run down the warm brown cloth. The shirt hangs open.'),
], ['Metropolitan Museum of Art: Head of a Young Boy', 'https://www.metmuseum.org/art/collection/search/436588'])
A('MET698749', 'Self-Portrait at Spurveskjul', 'The painter stands at his work beside a white glazed door in a cool, quiet room.\nHammershøi, a Danish artist, is known for silent interiors in muted greys. Spurveskjul was a house where he spent a summer, and the calm geometry of door and panes is as important as the face.', [
    sp(0.252, 0.410, 0.08, 'Face', 'He turns a searching glance toward the viewer as he paints.'),
    sp(0.781, 0.373, 0.11, 'Window door', 'Pale panes and frames divide the right side into simple shapes.'),
], ['Metropolitan Museum of Art: Self-Portrait at Spurveskjul', 'https://www.metmuseum.org/art/collection/search/698749'])
A('MET436648', 'The Huis ten Bosch at The Hague and Its Formal Garden', 'A clipped green pavilion rises in an ordered garden, with a country palace behind.\nVan der Heyden was celebrated for minutely detailed views of buildings. Here hedges, paths and obelisk are drawn with great clarity, while elegant visitors stroll along the walk in the evening light. The whole view is serene and orderly.', [
    sp(0.611, 0.541, 0.1, 'Pavilion', 'A domed structure covered in greenery dominates the garden. It casts shade.'),
    sp(0.683, 0.888, 0.07, 'Strollers', 'Small figures and a dog pass along the sandy path.'),
], ['Metropolitan Museum of Art: The Huis ten Bosch at The Hague and Its Formal Garden', 'https://www.metmuseum.org/art/collection/search/436648'])
A('MET436685', 'Mrs. John Garden (Ann Garden, 1769–1842) and Her Children', 'A mother in white sits with her two young children beneath a sweep of red curtain.\nHoppner was a leading London portraitist with a gift for family groups. The pale dresses link the three figures, and their clustered hands and faces create a mood of gentle affection. The effect is warm and natural.', [
    sp(0.447, 0.292, 0.08, 'Mother', 'She gazes out calmly from beneath her banded hair. She sits upright.'),
    sp(0.661, 0.355, 0.08, 'Younger child', "The little one sits on her mother's lap with auburn curls."),
], ['Metropolitan Museum of Art: Mrs. John Garden (Ann Garden, 1769–1842) and Her Children', 'https://www.metmuseum.org/art/collection/search/436685'])
A('MET436790', 'Portrait of a Man with a Watch', 'A man in black with a broad white collar sits before a blue curtain, holding a watch.\nCornelis Jonson worked in England before settling in the Dutch Republic. The open timepiece on its ribbon may be a reminder that life is brief, and the smooth finish shows his refined technique.', [
    sp(0.458, 0.261, 0.08, 'Face', 'Dark curls and a neat moustache frame a thoughtful expression.'),
    sp(0.866, 0.678, 0.06, 'Watch', 'He displays a small timepiece with a pale blue ribbon.'),
], ['Metropolitan Museum of Art: Portrait of a Man with a Watch', 'https://www.metmuseum.org/art/collection/search/436790'])
A('MET436826', 'Winter Landscape, Holland', 'Villagers walk along a snowy track and skate on a frozen stream beneath a broad winter sky.\nKoekkoek was the most admired Dutch landscape painter of the Romantic age. Bare branches, red roofs and soft clouds are finely observed, turning a cold day into a warm and orderly vision. The scene is calm.', [
    sp(0.253, 0.795, 0.07, 'Walkers', 'Two people make their way along the white path. One carries a stick.'),
    sp(0.785, 0.832, 0.07, 'Skaters', 'Small figures move across the smooth ice near the bridge.'),
], ['Metropolitan Museum of Art: Winter Landscape, Holland', 'https://www.metmuseum.org/art/collection/search/436826'])
A('MET436832', 'Wide River Landscape', 'A flat land stretches to a distant town, with a winding river and sailing boats below.\nPhilips Koninck specialised in vast panoramas seen from a height. Alternating bands of light and shadow lead the eye far into the distance, while the great cloudy sky occupies much of the canvas. The effect is immense.', [
    sp(0.190, 0.714, 0.06, 'White sail', 'A boat glides on the bright water near the foreground.'),
    sp(0.497, 0.338, 0.14, 'Clouded heavens', 'Heavy grey and rose clouds roll over the open country.'),
], ['Metropolitan Museum of Art: Wide River Landscape', 'https://www.metmuseum.org/art/collection/search/436832'])
A('MET437087', 'Portrait of a Woman with a Lace Collar', 'An elderly woman in black wears a wide collar edged with fine lace and strings of pearls.\nVan Miereveld ran a highly successful portrait workshop in Delft. His exact, smooth manner records every thread of the lace and every soft line of the face with sober respect. The effect is calm and honest.', [
    sp(0.511, 0.395, 0.08, 'Face', 'Her small smile and clear eyes give warmth to a formal pose.'),
    sp(0.496, 0.606, 0.11, 'Lace collar', 'Layers of delicate openwork spread across her shoulders. It is very fine.'),
], ['Metropolitan Museum of Art: Portrait of a Woman with a Lace Collar', 'https://www.metmuseum.org/art/collection/search/437087'])
A('MET437191', 'Landscape at Sunset', 'A river winds past cottages and cattle as the setting sun turns the clouds rose and gold.\nAert van der Neer specialised in evening and moonlit scenes. Riders and country people pause in the darkening foreground, while the water carries the last light toward the horizon. The whole scene feels hushed and warm.', [
    sp(0.803, 0.345, 0.11, 'Rosy cloud', 'A great bank of cloud glows with the light of the vanished sun.'),
    sp(0.305, 0.771, 0.06, 'Rider', 'A figure on a white horse stands out on the shadowed road.'),
], ['Metropolitan Museum of Art: Landscape at Sunset', 'https://www.metmuseum.org/art/collection/search/437191'])
A('MET437282', 'Man with a Celestial Globe', 'A man in black with a full white ruff rests his hand on a globe of the stars.\nPickenoy was a prominent Amsterdam portraitist before Rembrandt arrived. The globe, painted with constellation figures, points to an interest in astronomy or navigation, and the inscription records age and date. The pose is assured.', [
    sp(0.41, 0.198, 0.08, 'Face and ruff', 'A reddish beard and crisp pleated linen frame the features.'),
    sp(0.877, 0.678, 0.08, 'Celestial globe', 'Figures of the constellations curl across its pale surface. He holds it proudly.'),
], ['Metropolitan Museum of Art: Man with a Celestial Globe', 'https://www.metmuseum.org/art/collection/search/437282'])
A('MET437323', 'A Brazilian Landscape', 'A wide green land with a distant river stretches behind a group of people carrying loads.\nFrans Post travelled to Dutch-ruled Brazil and painted its scenery for the rest of his career. A papaya tree and cacti mark the foreign setting, presented to European buyers as calm and fertile. The sky is vast.', [
    sp(0.868, 0.398, 0.09, 'Papaya tree', 'Its tall bare trunk and crown rise at the right.'),
    sp(0.407, 0.885, 0.08, 'Porters', 'Figures in white walk in file across the foreground. They walk steadily.'),
], ['Metropolitan Museum of Art: A Brazilian Landscape', 'https://www.metmuseum.org/art/collection/search/437323'])
A('MET437764', "The Third Duke of Dorset's Hunter with a Groom and a Dog", 'A bay horse stands under a spreading oak while a groom sits resting beside it.\nStubbs made a close study of anatomy and became the finest British painter of horses. The clear profile, glossy coat and calm landscape make the animal as dignified as any aristocratic sitter. The mood is calm and stately.', [
    sp(0.397, 0.695, 0.11, 'Hunter', 'The sleek bay is drawn with precise knowledge of muscle and bone.'),
    sp(0.142, 0.796, 0.07, 'Groom', 'A man in a blue coat sits by the trunk of the tree.'),
], ["Metropolitan Museum of Art: The Third Duke of Dorset's Hunter with a Groom and a Dog", 'https://www.metmuseum.org/art/collection/search/437764'])
A('MET437859', 'Portrait of a Woman', 'A woman is shown in strict profile within a painted grey niche, her hair bound and netted.\nSuch profile portraits were favoured in fifteenth-century Florence. The crisp outline, pale skin and patterned sleeve present an ideal of dignity and beauty, perhaps connected with a marriage. The effect is still, measured and very elegant.', [
    sp(0.363, 0.438, 0.09, 'Profile', 'A long neck and firm outline stand out against the stone frame.'),
    sp(0.712, 0.866, 0.09, 'Sleeve', 'A slash of red shows within the dark ornamented fabric.'),
], ['Metropolitan Museum of Art: Portrait of a Woman', 'https://www.metmuseum.org/art/collection/search/437859'])
A('MET437914', 'Calm Sea', 'Small boats rest on still grey water under a high sky of soft clouds.\nSimon de Vlieger helped to create the quiet, atmospheric Dutch sea picture. With very few colours he conveys damp air and stillness, while men work around the vessel with its hanging sail. The effect is profoundly peaceful.', [
    sp(0.793, 0.643, 0.09, 'Sailing boat', 'Its pale sail hangs slack above the busy crew. Its mast leans.'),
    sp(0.468, 0.31, 0.13, 'Cloud banks', 'Towering soft forms fill most of the panel. They drift slowly.'),
], ['Metropolitan Museum of Art: Calm Sea', 'https://www.metmuseum.org/art/collection/search/437914'])
A('MET437916', 'Still Life with Cheese', 'A soft white cheese, a yellow bowl, red fruit and strung onions sit in a dim larder.\nVollon was admired for still lifes painted with bold, fat strokes. The thick paint of the cheese almost imitates its texture, and it shines against the deep brown shadows. The effect is rich and simple.', [
    sp(0.385, 0.715, 0.09, 'Cheese', 'Heavy creamy paint builds the broken rind and soft middle.'),
    sp(0.693, 0.541, 0.09, 'Yellow bowl', 'The glazed rim catches a band of light. It holds milk or cream.'),
], ['Metropolitan Museum of Art: Still Life with Cheese', 'https://www.metmuseum.org/art/collection/search/437916'])
A('MET438375', 'A View of The Hague from the Northwest', 'A distant city with a tall church tower lies beyond dunes and pools under towering clouds.\nVan Goyen often showed Dutch towns from the surrounding countryside. Earthy browns and silvery greys unite land and sky, and tiny travellers and cattle give measure to the great open space. The mood is calm and airy.', [
    sp(0.452, 0.675, 0.06, 'Church tower', "The tower of the city's great church marks the horizon."),
    sp(0.631, 0.88, 0.07, 'Travellers', 'Small figures pause on the sandy ground in front. Cattle stand nearby.'),
], ['Metropolitan Museum of Art: A View of The Hague from the Northwest', 'https://www.metmuseum.org/art/collection/search/438375'])
A('MET438449', 'View near Rouen', "Sunlit trees shade a yard where stones lie about and figures sit at work, with towers beyond.\nBonington's quick, bright oil sketches were admired by French painters such as Delacroix. Juicy strokes of green, gold and blue convey the sparkle of a warm day near the city. The effect is fresh and gay.", [
    sp(0.436, 0.264, 0.11, 'Sunlit foliage', 'Loose dabs of yellow and green suggest leaves in sunlight.'),
    sp(0.272, 0.857, 0.07, 'Seated figure', 'A person in green bends beside the pale blocks of stone.'),
], ['Metropolitan Museum of Art: View near Rouen', 'https://www.metmuseum.org/art/collection/search/438449'])
A('MET438465', 'Landscape with Travelers on a Woodland Path', 'Carts, riders and walkers make their way along a track through a dense blue-green wood.\nJan Brueghel the Elder was renowned for small, richly detailed pictures on copper and panel. Spots of red and white draw the eye from one traveller to the next through the shadows. The mood is busy yet calm.', [
    sp(0.609, 0.777, 0.08, 'Horses and wagon', 'A loaded cart creaks along the rutted road. Dust rises behind it.'),
    sp(0.700, 0.546, 0.07, 'Covered cart', 'Further back another wagon catches the light on the rise.'),
], ['Metropolitan Museum of Art: Landscape with Travelers on a Woodland Path', 'https://www.metmuseum.org/art/collection/search/438465'])
A('MET438644', 'View on the Quirinal Hill, Rome', 'Tiled roofs, a small dome and a parasol pine stand beneath an immense clear evening sky.\nSimon Denis painted this view from a high point in Rome. The warm walls and simple geometry, observed with freshness, anticipate the open-air studies of Corot and others. The evening light makes everything feel still and clear.', [
    sp(0.296, 0.587, 0.06, 'Parasol pine', 'A single umbrella-shaped tree stands against the pale sky. It marks the height.'),
    sp(0.742, 0.636, 0.08, 'Dome', 'A rounded roof rises among the clustered buildings. It catches warm light.'),
], ['Metropolitan Museum of Art: View on the Quirinal Hill, Rome', 'https://www.metmuseum.org/art/collection/search/438644'])
A('MET438670', 'View of the Colosseum and the Arch of Constantine from the Palatine', 'Ancient ruins, old towers and gardens glow in warm light under a wide Roman sky.\nRémond worked in Italy and painted oil studies out of doors. The great wall of the Colosseum rises at the right, with the triumphal arch below it among trees and houses. The view is calm and clear.', [
    sp(0.895, 0.384, 0.09, 'Colosseum', 'Tiers of broken arches close the view at the right.'),
    sp(0.742, 0.726, 0.08, 'Arch of Constantine', 'The marble arch sits low among the greenery. It is richly carved.'),
], ['Metropolitan Museum of Art: View of the Colosseum and the Arch of Constantine from the Palatine', 'https://www.metmuseum.org/art/collection/search/438670'])
A('MET922227', 'Bouquet of Flowers in a Roemer', 'Tulips, roses, an iris and other blooms rise from a green glass before a distant landscape.\nAmbrosius Bosschaert was a founder of Dutch flower painting. The blooms could not all open in one season, so the bouquet is an ideal assembly, painted with jewel-like precision. Small insects and a shell add to the marvel.', [
    sp(0.433, 0.123, 0.08, 'Yellow iris', 'The tallest flower crowns the arrangement against the blue sky.'),
    sp(0.500, 0.836, 0.08, 'Glass roemer', 'Raised knobs on the stem sparkle with reflected light. It holds clear water.'),
], ['Metropolitan Museum of Art: Bouquet of Flowers in a Roemer', 'https://www.metmuseum.org/art/collection/search/922227'])
A('MET438952', 'View from the Citadel Ramparts in Copenhagen by Moonlight', 'Men stand by a red sentry box and look across the moonlit water to passing ships.\nRørbye was a painter of the Danish Golden Age. Cool blue light, sharp silhouettes and careful detail give this quiet night watch a mood of stillness and longing for distant places. The night is calm and clear.', [
    sp(0.301, 0.325, 0.09, 'Sentry box', 'Its pointed roof rises dark against the evening sky. Its door stands dark.'),
    sp(0.532, 0.612, 0.08, 'Watchers', 'A man in a top hat stands with hands behind his back.'),
], ['Metropolitan Museum of Art: View from the Citadel Ramparts in Copenhagen by Moonlight', 'https://www.metmuseum.org/art/collection/search/438952'])
A('MET438954', 'Mother and Child by the Sea', 'A woman and child wait on a rocky shore beside an anchor, watching a boat on the moonlit sea.\nDahl, a Norwegian who settled in Dresden, painted this in the Romantic spirit. The heavy sky and silver band of light suggest the anxiety of families of those at sea. The mood is tense.', [
    sp(0.327, 0.651, 0.07, 'Mother and child', 'Two small dark figures look out toward the water. They stand close together.'),
    sp(0.613, 0.567, 0.07, 'Boat', 'A sail approaches across the shining surface. It may bring them home.'),
], ['Metropolitan Museum of Art: Mother and Child by the Sea', 'https://www.metmuseum.org/art/collection/search/438954'])
A('MET439333', 'Wanderer in the Storm', 'A lone man in a dark coat strides along a path past bare trees and an old wall.\nVon Leypold studied in Dresden under the influence of Caspar David Friedrich. Wind-bent willows and racing clouds make the small figure an image of human life facing hardship. The mood is wild and lonely.', [
    sp(0.606, 0.771, 0.05, 'Wanderer', 'His coat tails fly behind him as he presses on.'),
    sp(0.596, 0.271, 0.11, 'Bare tree', 'Great twisted branches spread against the storm clouds. No leaves remain on it.'),
], ['Metropolitan Museum of Art: Wanderer in the Storm', 'https://www.metmuseum.org/art/collection/search/439333'])
A('MET439346', 'At the Edge of the Forest', 'Young trees, ferns and mossy stones form a dense green screen before a distant meadow.\nAugust Heinrich died young and left few paintings. His patient observation of each leaf, encouraged by study with Romantic painters in Dresden, gives an ordinary corner of nature great intensity. The result feels hushed, fresh and close.', [
    sp(0.248, 0.269, 0.1, 'Young trees', 'Slender trunks and fine leaves are traced one by one.'),
    sp(0.405, 0.851, 0.08, 'Mossy rocks', 'Boulders lie half hidden among the thick undergrowth. Moss softens their shapes.'),
], ['Metropolitan Museum of Art: At the Edge of the Forest', 'https://www.metmuseum.org/art/collection/search/439346'])
A('MET439844', 'Heroic Landscape with Rainbow', 'A rainbow arches over mountains, a bay and a classical town, while shepherds rest below.\nKoch, an Austrian who settled in Rome, painted ideal landscapes in the tradition of Poussin. Every plane is clearly drawn, joining nature, ancient architecture and pastoral life in one harmonious world. The effect is noble and serene.', [
    sp(0.489, 0.069, 0.06, 'Rainbow', 'The thin bright arc spans the clouds above the valley.'),
    sp(0.193, 0.780, 0.08, 'Shepherds', 'A piper and two women sit among their goats. Animals graze close by.'),
], ['Metropolitan Museum of Art: Heroic Landscape with Rainbow', 'https://www.metmuseum.org/art/collection/search/439844'])
A('MET912940', 'Interior of the Sint-Bavokerk, Haarlem', 'Tall white arches lead the eye down the aisle of a great church in Haarlem.\nJob Berckheyde painted the buildings of his native city. After the Reformation such churches were whitewashed and plain, so that light and architecture become the subject, with a few small figures for scale. The space feels cool.', [
    sp(0.489, 0.277, 0.11, 'Vaulted arch', 'The pointed stone arch frames the long view beyond. Light falls across it.'),
    sp(0.249, 0.857, 0.05, 'Seated figure', 'Someone rests on the floor near the foot of a pillar.'),
], ['Metropolitan Museum of Art: Interior of the Sint-Bavokerk, Haarlem', 'https://www.metmuseum.org/art/collection/search/912940'])
A('MET440727', 'German Landscape with View toward a Broad Valley', 'A wooded slope and rocky bank fall away to a wide valley under a sky of thin cloud.\nPetzholdt, a Danish painter, made this oil study on his way south. Broad fresh strokes record the colours of the land exactly, as seen on the spot. The effect is airy, direct and unstudied.', [
    sp(0.285, 0.505, 0.11, 'Wooded ridge', 'Dense shrubs and trees cover the near hillside. It slopes steeply down.'),
    sp(0.875, 0.595, 0.06, 'Distant valley', 'The pale plain opens out toward the horizon. It fades into haze.'),
], ['Metropolitan Museum of Art: German Landscape with View toward a Broad Valley', 'https://www.metmuseum.org/art/collection/search/440727'])
A('MET441967', 'View over Hallingdal', 'Dark firs stand on a rocky height above a deep valley and blue mountains under a stormy sky.\nDahl returned from Germany to travel in Norway and became the founder of its landscape painting. Evening light breaks through the clouds and gives the wild country a solemn grandeur. The effect is majestic.', [
    sp(0.301, 0.603, 0.08, 'Fir tree', 'A tall dark spruce stands out against the misty valley.'),
    sp(0.498, 0.332, 0.11, 'Breaking light', 'A band of warm glow opens beneath the heavy clouds.'),
], ['Metropolitan Museum of Art: View over Hallingdal', 'https://www.metmuseum.org/art/collection/search/441967'])
A('MET671456', 'Chrysanthemums in the Garden at Petit-Gennevilliers', 'Masses of white, yellow and red chrysanthemums fill the whole canvas, seen close at hand.\nCaillebotte was a keen gardener as well as a painter and patron of the Impressionists. By leaving out sky and horizon, he makes the flower bed an all-over decorative surface. The effect is dense, lively and modern.', [
    sp(0.541, 0.146, 0.1, 'White blooms', 'Shaggy pale heads cluster near the top of the picture.'),
    sp(0.321, 0.626, 0.07, 'Red blooms', 'Deep crimson flowers glow among the dark leaves. They stand out sharply.'),
], ['Metropolitan Museum of Art: Chrysanthemums in the Garden at Petit-Gennevilliers', 'https://www.metmuseum.org/art/collection/search/671456'])
A('MET816624', 'Basket of Fruit', 'Grapes, figs, pomegranates and a quince spill from a basket crowned with large leaves.\nCavarozzi was a follower of Caravaggio who helped carry that manner to Spain. Strong light against darkness gives each fruit great solidity, down to the split skins and fading leaves. The effect is grave, rich and surprisingly lifelike.', [
    sp(0.189, 0.524, 0.09, 'Grapes', 'Translucent pale berries hang over the edge of the basket.'),
    sp(0.742, 0.570, 0.07, 'Split pomegranate', 'The broken rind reveals a cluster of red seeds. It looks freshly opened.'),
], ['Metropolitan Museum of Art: Basket of Fruit', 'https://www.metmuseum.org/art/collection/search/816624'])

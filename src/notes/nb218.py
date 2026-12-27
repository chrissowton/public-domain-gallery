# Batch 218: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA118116', 'Harvest Time', 'Haymakers load a cart in a broad meadow while heavy summer trees and a clouded sky fill most of the view.\nGeorge Inness painted this scene in 1864. The workers are tiny beside the dense mass of foliage, and patches of light move across the grass, giving the sense that the weather may turn before the hay is safely in.', [
    sp(0.183, 0.694, 0.07, 'Hay cart', 'Small figures gather around a heaped load of hay at the left of the field.'),
    sp(0.732, 0.444, 0.12, 'Great trees', 'A rounded bank of dark green crowns dominates the right half of the composition.'),
    sp(0.407, 0.167, 0.1, 'Sky', 'Broken clouds let pale light through and hint at changing summer weather.'),
], ['Cleveland Museum of Art: Harvest Time', 'https://clevelandart.org/art/1939.234'])
A('CMA133296', 'Gray Day on the Esopus', 'A quiet river bends past muddy shallows and a clump of rust coloured trees beneath a low grey sky.\nJasper Cropsey, known for bright autumn views, here keeps to a subdued key in 1882. Soft browns and silvers record an overcast day in the Hudson River region, where even the water seems to pause.', [
    sp(0.437, 0.452, 0.08, 'Autumn trees', 'A tall cluster of russet foliage stands out as the focal point by the water.'),
    sp(0.264, 0.79, 0.09, 'Shallows', 'Bare mud and reflections show that the river is running low and very still.'),
    sp(0.508, 0.161, 0.1, 'Grey sky', 'Layered clouds in cool tones set the muted mood of the whole scene.'),
], ['Cleveland Museum of Art: Gray Day on the Esopus', 'https://clevelandart.org/art/1955.669'])
A('CMA107283', 'Alvan Clark', 'An older man with flowing grey hair turns toward the viewer against a warm, dim background.\nThis American portrait from the 1870s shows Alvan Clark, a maker of telescope lenses who had earlier worked as a portrait painter. The painter is not recorded. Light falls strongly on the face, leaving the dark coat to merge with the shadows.', [
    sp(0.479, 0.282, 0.09, 'Face', 'Deep lines, steady eyes and a firm mouth give a thoughtful, searching expression.'),
    sp(0.647, 0.179, 0.08, 'Grey hair', 'Loose curls catch the light and frame the high forehead with soft movement.'),
    sp(0.433, 0.595, 0.09, 'Dark coat', 'A black cravat and coat are painted broadly so attention stays on the head.'),
], ['Cleveland Museum of Art: Alvan Clark', 'https://clevelandart.org/art/1925.126'])
A('CMA155821', 'Sally Avery Olds', 'A woman in a frilled white cap and broad black cape sits upright and meets the viewer directly.\nJeptha Homer Wade painted this portrait in 1837, before he made his fortune in the telegraph business. Crisp outlines and flat, strong shapes give the likeness the clarity often found in self taught American portraiture.', [
    sp(0.487, 0.136, 0.08, 'Lace cap', 'Tiny ruffles and a ribbon bow are picked out with great care around the face.'),
    sp(0.5, 0.323, 0.07, 'Steady gaze', 'Large clear eyes and a closed mouth convey a calm, serious character.'),
    sp(0.474, 0.501, 0.08, 'Ribbon', 'Long pale silk ties fall in sharp folds against the black dress.'),
], ['Cleveland Museum of Art: Sally Avery Olds', 'https://clevelandart.org/art/1991.134.1'])
A('CMA97420', 'Mary Fairlie Cooper', 'A young woman in a pale high waisted gown and deep red shawl looks out from a dark background.\nWilliam Dunlap, a painter who also wrote plays and histories of American art, probably made this portrait in the 1810s. The warm shawl wraps the sitter and sets off the light on the face.', [
    sp(0.492, 0.303, 0.08, 'Face', 'Soft light models the features, and small curls frame the forehead and cheeks.'),
    sp(0.263, 0.543, 0.09, 'Red shawl', 'Rich folds of crimson sweep around the shoulder and give the picture its colour.'),
    sp(0.661, 0.912, 0.06, 'Hand', 'Fingers lightly gather the fringed edge of the shawl near the lower corner.'),
], ['Cleveland Museum of Art: Mary Fairlie Cooper', 'https://clevelandart.org/art/1916.997'])
A('CMA99750', 'Niagara Falls', 'The great falls curve across the view as clouds of spray rise from the churning green river below.\nAugustin Satra painted this panorama in the early twentieth century. Seen from above the near bank, the water is treated as soft veils of white, contrasted with the reddish rocks in the foreground.', [
    sp(0.163, 0.296, 0.08, 'Near cascade', 'A broad curtain of white water pours over the edge at the left.'),
    sp(0.407, 0.532, 0.1, 'Spray', 'Mist billows upward and blurs the meeting of the falls and the river.'),
    sp(0.264, 0.783, 0.08, 'Rocks', 'A tumble of warm toned boulders anchors the lower left of the composition.'),
], ['Cleveland Museum of Art: Niagara Falls', 'https://clevelandart.org/art/1919.32'])
A('CMA150042', 'Still Life with Pipe and Matches', 'A long ornate pipe leans against a plain wall beside a red case and a small jug of matches.\nAlexandre-Gabriel Decamps, who was a smoker, gave the pipe the place of honour in this work of 1858. The Latin words above advise using without abusing, a wry remark on a favourite habit.', [
    sp(0.496, 0.501, 0.07, 'Pipe bowl', 'The carved bowl with its silver lid is made the gleaming heart of the arrangement.'),
    sp(0.324, 0.083, 0.07, 'Motto', 'Gold capitals across the wall spell out a Latin warning against excess.'),
    sp(0.814, 0.741, 0.07, 'Match jug', 'Slender spills stand ready in a small painted white vessel.'),
], ['Cleveland Museum of Art: Still Life with Pipe and Matches', 'https://clevelandart.org/art/1980.254.1'])
A('CMA150721', 'Easter Monday, Hélène Daurmont', 'A woman in a flowered hat stands in profile in a shadowy green room, her head bent over her hands.\nWalter Sickert painted this in 1906, using thick, broken touches in muted colour. The sitter is absorbed and unposed, and the bed and framed pictures suggest a modest private room.', [
    sp(0.591, 0.23, 0.08, 'Hat and face', 'A trimmed hat shades the lowered profile as she attends to something.'),
    sp(0.54, 0.71, 0.1, 'Skirt', 'Warm brown strokes build the long skirt that anchors the composition.'),
    sp(0.809, 0.063, 0.06, 'Picture frame', 'A gilt frame on the wall gives a glint of light in the dim room.'),
], ['Cleveland Museum of Art: Easter Monday, Hélène Daurmont', 'https://clevelandart.org/art/1982.145'])
A('CMA173632', 'Landscape near Granby, Connecticut', 'A calm river winds through wooded banks under a wide sky filled with small bright clouds.\nHendrik Kruseman van Elten, born in the Netherlands, settled in the United States and painted this view in the 1870s. Autumn colour and clear reflections give the countryside an ordered, peaceful air. The broad view rewards a slow look.', [
    sp(0.356, 0.421, 0.07, 'Autumn tree', 'A tree turning orange and gold rises from the left bank.'),
    sp(0.773, 0.8, 0.06, 'Small boat', 'Two tiny figures in a boat give scale to the broad smooth water.'),
    sp(0.671, 0.211, 0.11, 'Clouds', 'Rows of white and grey puffs carry the eye far into the distance.'),
], ['Cleveland Museum of Art: Landscape near Granby, Connecticut', 'https://clevelandart.org/art/1915.690'])
A('CMA117758', 'Carmel Hills', 'Pale dunes, blue hills and wind shaped pines spread out under drifting mist near the California coast.\nGuy Rose painted this view around 1918 to 1920. Light, feathery strokes of blue, green and cream reflect his years in France and capture the soft, hazy light of the shore. The road ahead seems quiet and empty.', [
    sp(0.732, 0.244, 0.1, 'Misty hills', 'Low cloud settles over the blue slopes and softens their outlines.'),
    sp(0.671, 0.58, 0.09, 'Pines', 'A small group of dark trees stands firm in the middle ground.'),
    sp(0.508, 0.72, 0.07, 'Fence', 'A rough wooden rail leads the eye across the sandy foreground.'),
], ['Cleveland Museum of Art: Carmel Hills', 'https://clevelandart.org/art/1938.38'])
A('CMA133298', 'Montclair, New Jersey', 'A dark ridge rises above green fields and rows of fruit trees beneath a heavy, broken sky.\nGeorge Inness lived in Montclair and painted its countryside many times. In this work of about 1878, quick dense brushwork turns a familiar view into a study of weather and shifting light. The farm buildings sit low and hidden.', [
    sp(0.814, 0.327, 0.09, 'Ridge', 'A steep wooded height closes the right side with a bold dark shape.'),
    sp(0.366, 0.163, 0.11, 'Storm clouds', 'Thick grey cloud rolls overhead and lets a pale band of light through.'),
    sp(0.732, 0.772, 0.09, 'Orchard', 'Loosely dabbed trees stand in the meadow across the foreground.'),
], ['Cleveland Museum of Art: Montclair, New Jersey', 'https://clevelandart.org/art/1955.670'])
A('CMA97267', 'James G. McKinney', 'A young man with tousled dark hair and a white cravat looks steadily out from a plain brown ground.\nMatthew Harris Jouett, a leading portraitist in Kentucky, painted this likeness in the early nineteenth century. Smooth modelling in the face contrasts with the quick, crisp strokes of the linen. His dark coat frames the face.', [
    sp(0.496, 0.334, 0.09, 'Face', 'Pale eyes and a firm mouth give a direct and self possessed look.'),
    sp(0.440, 0.593, 0.07, 'White cravat', 'Bright folds of linen make the strongest light in the lower half.'),
    sp(0.574, 0.199, 0.07, 'Dark hair', 'Loose locks sweep forward in the fashion of the period.'),
], ['Cleveland Museum of Art: James G. McKinney', 'https://clevelandart.org/art/1916.903'])
A('CMA159230', 'Elisa Pearson Playter', 'A young woman turns her head in profile, showing an elaborate looped hairstyle and a long gold earring.\nPieter Christoffel Wonder painted this small portrait around 1837. A blue scarf knotted over a sheer white collar adds cool colour against the warm brown background and rosy cheeks. Her calm glance gives the panel a quiet poise.', [
    sp(0.539, 0.177, 0.09, 'Hairstyle', 'Glossy coils and a black bow are piled high in the latest fashion.'),
    sp(0.599, 0.543, 0.05, 'Earring', 'A slender gold drop catches the light below the ear.'),
    sp(0.512, 0.751, 0.09, 'Blue scarf', 'A bright knotted scarf falls in soft folds over the white collar.'),
], ['Cleveland Museum of Art: Elisa Pearson Playter', 'https://clevelandart.org/art/1995.46'])
A('CMA166507', 'An Estuary Scene with Fishermen', 'Two fishermen haul a net from their boat on still water under a great mass of night clouds.\nThis small panel is attributed to Rafel Camphuysen, a Dutch painter of moonlit views. Silvery greys unite sea and sky, and the dark shapes of the men and posts stand sharply against the glow.', [
    sp(0.356, 0.715, 0.09, 'Net haulers', 'Two figures bend together over the side of the boat as they work.'),
    sp(0.712, 0.705, 0.05, 'Sailing boat', 'A distant sail marks how far the calm water stretches.'),
    sp(0.407, 0.233, 0.12, 'Clouds', 'Billowing dark forms are edged with light from a hidden moon.'),
], ['Cleveland Museum of Art: An Estuary Scene with Fishermen', 'https://clevelandart.org/art/2008.288'])
A('CMA173640', 'Autumn in the Catskills', 'A still woodland stream reflects a tall screen of golden trees on an autumn day.\nJervis McEntee, a painter of the Hudson River School, was especially drawn to the fading season. In this work of 1873 thin trunks and warm browns create a secluded, gently melancholy mood. The season feels close to its end.', [
    sp(0.547, 0.23, 0.12, 'Golden canopy', 'Slender trees with thinning leaves fill the upper picture with warm light.'),
    sp(0.447, 0.803, 0.1, 'Pool', 'Dark water mirrors the trunks and the amber colours above.'),
    sp(0.795, 0.699, 0.07, 'Rocks', 'Stones and fallen branches break the surface of the slow stream.'),
], ['Cleveland Museum of Art: Autumn in the Catskills', 'https://clevelandart.org/art/1915.692'])
A('CMA102100', 'The Last Price', 'At a shop doorway hung with vines, a woman with a parasol bargains over a paper fan.\nThe American painter Charles Arter travelled to Japan and painted this scene in 1895. The title suggests the closing moment of haggling, as buyer and sellers study one another amid lanterns and umbrellas.', [
    sp(0.527, 0.475, 0.06, 'Fan', 'The open fan held between two hands is the object of the bargain.'),
    sp(0.294, 0.574, 0.05, 'Lantern', 'A round paper lamp glows softly among the goods on display.'),
    sp(0.771, 0.772, 0.09, 'Customer', 'A figure in a rose brown robe leans in with a furled parasol.'),
], ['Cleveland Museum of Art: The Last Price', 'https://clevelandart.org/art/1920.751'])
A('CMA150031', 'The Marl Pit at Mulcent: Evening', 'Bare sandy hollows and thin grass stretch toward a line of trees under a pale evening sky.\nAntoine Chintreuil found beauty in this plain working site, where marl, a limy earth used to enrich fields, was dug. A thin crescent moon and bands of rose and yellow close the day.', [
    sp(0.193, 0.158, 0.04, 'Crescent moon', 'A tiny sliver of moon appears high in the fading sky.'),
    sp(0.671, 0.895, 0.1, 'Pit floor', 'Broken pale earth and hollows show where the marl has been dug.'),
    sp(0.397, 0.333, 0.07, 'Poplars', 'A close row of slim trees makes a dark mark on the horizon.'),
], ['Cleveland Museum of Art: The Marl Pit at Mulcent: Evening', 'https://clevelandart.org/art/1980.245'])
A('CMA150010', 'Well at the Side of a Road', 'A shaded lane passes a stone trough where animals and a figure pause, before opening into bright light.\nAdolphe Appian painted this view in the 1860s. Deep greens and browns frame a small patch of glare at the end of the road, drawing the eye through the cool shadow. The scene is hushed and warm.', [
    sp(0.376, 0.317, 0.07, 'Bright opening', 'Sunlight beyond the trees frames a tiny walker far down the lane.'),
    sp(0.671, 0.717, 0.07, 'Trough', 'A block of stone holds water for travellers and their beasts.'),
    sp(0.203, 0.333, 0.1, 'Overhanging trees', 'Dense branches arch above the road and cast broad shadow.'),
], ['Cleveland Museum of Art: Well at the Side of a Road', 'https://clevelandart.org/art/1980.227'])
A('CMA109354', 'A Summer Afternoon', 'Tall slender trees rise from a shady forest floor where two small figures rest beside a brook.\nR. Way Smith, who worked in Cleveland, painted this woodland interior in 1882. Fine leaf by leaf detail and narrow shafts of light convey the coolness and hush of a warm day under the canopy.', [
    sp(0.32, 0.824, 0.05, 'Figures', 'Two small visitors sit among the roots and show the great height of the trees.'),
    sp(0.176, 0.522, 0.08, 'Leaning trunk', 'A pale, twisting stem leads the eye upward from the forest floor.'),
    sp(0.624, 0.887, 0.07, 'Brook', 'Stones and shallow water catch scattered light in the foreground.'),
], ['Cleveland Museum of Art: A Summer Afternoon', 'https://clevelandart.org/art/1927.5'])
A('CMA109242', 'Autumn Landscape and Pool', 'A marshy pool mirrors a pale sky between brown hillsides and russet trees.\nAlexander Wyant painted this quiet scene in the 1870s or 1880s. Close harmonies of rust, olive and grey show a taste for mood over detail, inviting slow looking at an ordinary stretch of wild country. The light is soft and even.', [
    sp(0.763, 0.761, 0.08, 'Pool', 'A patch of still water gleams as the brightest note in the low ground.'),
    sp(0.539, 0.393, 0.08, 'Russet tree', 'A rounded crown of deep red foliage stands against the clouds.'),
    sp(0.142, 0.393, 0.1, 'Hillside', 'A dark slope of scrub rises along the left of the view.'),
], ['Cleveland Museum of Art: Autumn Landscape and Pool', 'https://clevelandart.org/art/1927.390'])
A('CMA140341', 'Marshland', 'Cattle graze on a flat, wet plain beneath an immense sky piled with warm clouds.\nJules Dupré, a painter linked with the Barbizon school, gave most of this canvas to the heavens. Thickly brushed cream and ochre clouds tower above a narrow strip of land, water and distant trees. The land seems small beneath it.', [
    sp(0.488, 0.264, 0.13, 'Cloud bank', 'Heavy strokes build a rising column of light across the sky.'),
    sp(0.519, 0.826, 0.08, 'Herd', 'Small cows scatter over the pasture and give a sense of space.'),
    sp(0.58, 0.711, 0.05, 'Lone trees', 'A few taller crowns break the long line of the horizon.'),
], ['Cleveland Museum of Art: Marshland', 'https://clevelandart.org/art/1964.291'])
A('CMA150040', 'The Good Samaritan', 'Rose light falls on ruined walls and umbrella pines while a traveller tends another by the roadside.\nAlexandre-Gabriel Decamps painted the parable around 1842, setting it in a dry, sunlit land inspired by his travels in the eastern Mediterranean. The act of mercy is small against the vast evening. The distant riders add to the stillness.', [
    sp(0.539, 0.876, 0.07, 'Act of mercy', 'Two figures huddle low in shadow as one cares for the other.'),
    sp(0.834, 0.843, 0.07, 'Mounts', 'A pale animal with a red saddle cloth waits nearby.'),
    sp(0.325, 0.519, 0.1, 'Ruined walls', 'Tall sections of broken masonry glow warmly in the late sun.'),
], ['Cleveland Museum of Art: The Good Samaritan', 'https://clevelandart.org/art/1980.253'])
A('CMA124082', 'The River Loire at Nevers', 'A wide river with pale sandbanks curves past a dark grove under a blue sky flecked with small clouds.\nHenri Harpignies painted this view in 1901, late in a long life. Firm, simple masses of foliage stand against the open sky, giving a familiar French riverside a calm sense of order.', [
    sp(0.732, 0.43, 0.11, 'Grove', 'Tall trees form a solid dark shape that balances the open left side.'),
    sp(0.325, 0.722, 0.08, 'River', 'Shallow channels wind between bars of sand and reflect the light.'),
    sp(0.264, 0.203, 0.11, 'Sky', 'Scattered white clouds enliven a broad field of clear blue.'),
], ['Cleveland Museum of Art: The River Loire at Nevers', 'https://clevelandart.org/art/1944.84'])
A('CMA99444', 'Samuel Barber Clark', 'A boy in a dark jacket with a wide ruffled white collar stands with one hand tucked at his chest.\nJames Frothingham, a portrait painter from Massachusetts, made this likeness around 1810. The grown up gesture and serious look give the young sitter an air of composure against the softly lit wall.', [
    sp(0.486, 0.344, 0.08, 'Face', 'Clear eyes and short curls are painted with smooth, gentle shading.'),
    sp(0.486, 0.501, 0.08, 'Collar', 'Crisp white frills fan out over the dark cloth of the jacket.'),
    sp(0.588, 0.741, 0.06, 'Hand', 'The hand slipped into the coat copies a pose used for adults.'),
], ['Cleveland Museum of Art: Samuel Barber Clark', 'https://clevelandart.org/art/1919.1017'])
A('CMA168366', 'Landscape with Rider on a White Horse', 'A lone rider on a white horse gallops along a path through a broad valley under a restless sky.\nJean-Achille Benouville painted this ideal landscape in 1846 within an oval. Dark windblown trees, still water and blue mountains are arranged in clear layers, adding a romantic note to a classical design.', [
    sp(0.783, 0.715, 0.05, 'Rider', 'A tiny horseman hurries along the track and gives the scene its story.'),
    sp(0.275, 0.497, 0.08, 'Dark trees', 'A dense clump of foliage rises against the light at the left.'),
    sp(0.427, 0.497, 0.06, 'Mountains', 'A blue range marks the far distance beyond the valley.'),
], ['Cleveland Museum of Art: Landscape with Rider on a White Horse', 'https://clevelandart.org/art/2010.19'])
A('CMA96334', 'Tompkins Matteson', 'A young man in black sits half turned in a red chair and looks calmly toward the viewer.\nCharles Loring Elliott painted this portrait around 1840. The sitter, Tompkins Matteson, was himself a painter. Strong light on the face stands out from the deep shadow that absorbs hair, coat and background.', [
    sp(0.467, 0.323, 0.08, 'Face', 'Warm light picks out the steady eyes and faint smile.'),
    sp(0.543, 0.657, 0.1, 'Black cravat', 'Folds of dark silk are barely separated from the coat around them.'),
    sp(0.076, 0.626, 0.05, 'Red chair', 'A glimpse of crimson upholstery adds the only strong colour.'),
], ['Cleveland Museum of Art: Tompkins Matteson', 'https://clevelandart.org/art/1916.2062'])

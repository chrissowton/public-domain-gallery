# Batch 158: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA153388', 'View of Bordeaux, from the Quai des Chartrons', 'Tall-masted ships lie at anchor on the broad river at Bordeaux under a pale, cloudy sky.\nEugène Boudin first visited the port in 1873 and painted its harbour over the following years, a time when he was also showing with the group soon known as the Impressionists. The low horizon gives most of the canvas to sky, masts and reflections.', [
    sp(0.62, 0.404, 0.11, 'Rigging', 'A thicket of masts and ropes rises from the ships beside the quay.'),
    sp(0.35, 0.799, 0.08, 'Dinghy', 'A small boat carries sailors out towards the larger vessels at anchor.'),
    sp(0.891, 0.607, 0.11, 'Quayside trees', 'Trees and houses line the working dock where goods were loaded.'),
], ['Cleveland Museum of Art: View of Bordeaux, from the Quai des Chartrons', 'https://clevelandart.org/art/1986.73'])
A('CMA97167', 'Portrait of a Young Man', "A young man in dark clothes turns sharply aside, holding a crumpled letter.\nThe portrait comes from the workshop of Dosso Dossi in Ferrara. Words on the paper mention a ship's mast, the sea and the body, hinting at trade and at learned interests, and so at the sitter's education. It was once wrongly thought to show Giuliano de' Medici.", [
    sp(0.437, 0.916, 0.1, 'Crumpled letter', 'The creased paper carries Italian words that point to trade and learning.'),
    sp(0.519, 0.23, 0.11, 'Sideways glance', 'His head turns away from his shoulders, giving the pose a restless energy.'),
    sp(0.127, 0.25, 0.09, 'Distant trees', 'A leafy landscape opens behind him, beside the dark wall.'),
], ['Cleveland Museum of Art: Portrait of a Young Man', 'https://clevelandart.org/art/1916.803'])
A('CMA173169', 'The Tired Gleaner', 'A barefoot woman stretches her aching back as the sun sinks red behind the fields.\nGleaning, the gathering of grain left after the harvest, was usually work for the poor. Jules Breton turns one weary labourer into a monumental figure whose wide gesture and earthy colours bind her to the land, while others still bend to their task in the distance.', [
    sp(0.43, 0.219, 0.11, 'Stretch', 'Her raised arm and closed eyes show the weariness of a long day.'),
    sp(0.853, 0.532, 0.06, 'Setting sun', 'A red disc touches the horizon and marks the end of work.'),
    sp(0.399, 0.845, 0.1, 'Bare feet', 'Her unshod feet on the stubble tell of her poverty.'),
], ['Cleveland Museum of Art: The Tired Gleaner', 'https://clevelandart.org/art/1915.721'])
A('CMA150697', 'Travelers by a Lake', 'Riders pause beneath two tall trees beside a still pool, with a cottage among the woods behind.\nEsaias van de Velde was one of the Haarlem painters who, in the 1610s, began to treat the ordinary Dutch countryside as a subject worth painting for its own sake. The round panel and calm water give the scene a quiet, enclosed feeling.', [
    sp(0.496, 0.23, 0.13, 'Tall trees', 'Two slender crowns reach almost to the top of the round panel.'),
    sp(0.567, 0.866, 0.08, 'Rider in red', 'A red cloak makes this traveller on a pale horse stand out.'),
    sp(0.735, 0.689, 0.09, 'Cottage', 'A brick house with a tiled roof sits snugly among the trees.'),
], ['Cleveland Museum of Art: Travelers by a Lake', 'https://clevelandart.org/art/1982.128'])
A('CMA140342', 'Madame Dufresne', "A woman in a high-waisted white dress sits in a shadowy garden and looks out at the viewer.\nPierre-Paul Prud'hon made this sketch for a full-length portrait that is now lost. The pose is said to derive from one he had devised for the Empress Josephine. Even in this rough, rapid state, it has the gentle melancholy typical of his portraits.", [
    sp(0.382, 0.334, 0.08, 'Face', 'Dark curls frame a steady, thoughtful gaze turned towards the viewer.'),
    sp(0.647, 0.762, 0.13, 'White gown', 'Quick pale strokes model the flowing dress against the dark foliage.'),
    sp(0.237, 0.73, 0.09, 'Shawl', 'A patterned golden wrap spills over the seat beside her.'),
], ['Cleveland Museum of Art: Madame Dufresne', 'https://clevelandart.org/art/1964.292'])
A('CMA127573', 'A Bearded Man Wearing a Hat', "A bearded man in a soft black hat and fur-trimmed coat looks down, absorbed in thought.\nThis belongs to Rembrandt's late years, when he painted unknown sitters with broad, rich brushwork. Such portraits were once often linked to the Jewish community among which he lived in Amsterdam, but there is not enough evidence to identify this man.", [
    sp(0.541, 0.23, 0.1, 'Hat brim', 'The wide dark hat throws a shadow across the upper face.'),
    sp(0.485, 0.438, 0.11, 'Lowered eyes', 'Light falls on the cheek and nose while the eyes turn inward.'),
    sp(0.396, 0.626, 0.1, 'Fur collar', 'Thick, loosely handled paint suggests the fur edging the coat.'),
], ['Cleveland Museum of Art: A Bearded Man Wearing a Hat', 'https://clevelandart.org/art/1950.252'])
A('CMA126769', 'Fight Between a Tiger and a Buffalo', 'A tiger sinks its claws into a buffalo amid gigantic leaves, fruit and flowers.\nHenri Rousseau never left France; he built his jungles from travel books and visits to the botanical garden in Paris, caring little for accuracy. He was working on this canvas while held for fraud in 1907 and was released early to finish it for exhibition.', [
    sp(0.391, 0.794, 0.13, 'Tiger and prey', 'The striped hunter clamps onto the dark buffalo, half hidden in grass.'),
    sp(0.417, 0.431, 0.11, 'Upside-down bananas', 'The pale clusters hang the wrong way, one sign of an imagined jungle.'),
    sp(0.783, 0.51, 0.11, 'Oranges', 'Bright round fruit dot the dense green of the undergrowth.'),
], ['Cleveland Museum of Art: Fight Between a Tiger and a Buffalo', 'https://clevelandart.org/art/1949.186'])
A('CMA93014', 'View of Schroon Mountain after a Storm', 'A pointed mountain rises above forests blazing with autumn colour as storm clouds clear away.\nThomas Cole championed the American wilderness. He sketched this Adirondack view in early summer but painted it in his studio in fall colours, which he considered a particular glory of American forests. Two tiny Indigenous figures stand in the foreground foliage.', [
    sp(0.458, 0.215, 0.09, 'Summit', 'The sharp peak catches the light as the weather moves off.'),
    sp(0.081, 0.63, 0.11, 'Blasted tree', 'A broken, pale trunk frames the view and hints at the storm.'),
    sp(0.864, 0.149, 0.1, 'Retreating rain', 'Sheets of rain still fall from the pink clouds at the right.'),
], ['Cleveland Museum of Art: View of Schroon Mountain after a Storm', 'https://clevelandart.org/art/1917.1335'])
A('CMA138359', 'Wineglass and a Bowl of Fruit', 'Glassware, a silver platter and a Chinese bowl of fruit gleam out of deep shadow.\nWillem Kalf arranged costly objects that spoke of the reach of Dutch trade, and used them to show his skill with surfaces. Dots, lines and dabs of paint make each material catch the light differently: porcelain, metal, glass, fruit skin and thick carpet.', [
    sp(0.499, 0.344, 0.09, 'Wineglass', 'A delicate glass of red wine stands on an ornate gilded foot.'),
    sp(0.728, 0.616, 0.09, 'Orange', 'Tiny touches of paint mimic the dimpled skin of the fruit.'),
    sp(0.823, 0.845, 0.12, 'Carpet', 'A thick patterned rug is rumpled over the edge of the stone table.'),
], ['Cleveland Museum of Art: Wineglass and a Bowl of Fruit', 'https://clevelandart.org/art/1962.292'])
A('CMA148971', 'Glaucus and Nydia', "A young man lounges on a couch while a girl kneels beside it, weaving a garland of roses.\nThe scene comes from Bulwer-Lytton's novel The Last Days of Pompeii. Nydia, a blind servant, secretly loves her master Glaucus and keeps silent. Lawrence Alma-Tadema surrounds them with carefully observed Roman furnishings that appealed to the age's appetite for antiquity.", [
    sp(0.565, 0.16, 0.1, 'Glaucus', 'Propped on one elbow, he relaxes, unaware of her feelings.'),
    sp(0.443, 0.351, 0.1, 'Nydia', 'The blind girl raises her face as her fingers work the flowers.'),
    sp(0.708, 0.786, 0.07, 'Flower basket', 'Loose blooms wait in a small basket on the floor.'),
], ['Cleveland Museum of Art: Glaucus and Nydia', 'https://clevelandart.org/art/1977.128'])
A('CMA128072', 'Reading', "A woman in a flowered white dress sits on her shawl in a meadow, absorbed in a book.\nBerthe Morisot's sister Edma posed for the picture. X-rays show that the painter changed the eyes, which first looked straight out, so that the reader seems wholly taken up with her page. A fan and parasol lie forgotten in the grass.", [
    sp(0.423, 0.302, 0.09, 'Hat and face', 'A small dark hat with a green veil tops her lowered head.'),
    sp(0.728, 0.643, 0.08, 'Fan', 'An open fan rests on the grass where she has set it down.'),
    sp(0.431, 0.605, 0.09, 'Book', 'Her attention is fixed on the pages held in her lap.'),
], ['Cleveland Museum of Art: Reading', 'https://clevelandart.org/art/1950.89'])
A('CMA159502', 'A Calling', 'A barefoot girl sits on a stone step with a sketchbook and red crayon, gazing straight at us.\nThe title suggests that she has discovered her vocation as an artist. William Bouguereau was celebrated for his pictures of children and for an extremely lifelike finish, seen here in the soft skin, the coarse clothing and the intent expression.', [
    sp(0.52, 0.198, 0.14, 'Intent gaze', 'Her direct look and half smile hint at newfound purpose.'),
    sp(0.278, 0.568, 0.11, 'Sketchbook', 'She holds a red crayon over the page, about to draw.'),
    sp(0.232, 0.918, 0.11, 'Bare feet', 'Her feet rest on the dusty ground, painted with great care.'),
], ['Cleveland Museum of Art: A Calling', 'https://clevelandart.org/art/1996.272'])
A('CMA172815', 'Mount Starr King, Yosemite', 'Light breaks through heavy clouds over a still river and the granite walls of Yosemite Valley.\nAlbert Bierstadt sketched in Yosemite in 1863 and worked up grand canvases back in New York. Such views thrilled eastern audiences and helped win support for protecting the valley. Two Native Americans with a packhorse recall the people who already lived there.', [
    sp(0.431, 0.48, 0.08, 'Distant peak', 'The pale granite dome of Mount Starr King stands in the haze.'),
    sp(0.702, 0.84, 0.06, 'Travellers', 'Two small figures and a packhorse cross the sunlit meadow.'),
    sp(0.61, 0.225, 0.14, 'Shafts of light', 'Sunbeams pour through the clouds and give the valley drama.'),
], ['Cleveland Museum of Art: Mount Starr King, Yosemite', 'https://clevelandart.org/art/1922.684'])
A('CMA84371', 'The Pink Cloud', "A great rose-coloured cloud swells above the sea and a garden with a tall cypress.\nHenri-Edmond Cross moved to the Mediterranean village of Saint-Clair in 1891 for his health and wrote that he had discovered happiness there. He adopted Pointillism, setting small dabs of complementary colour side by side so that they blend in the viewer's eye.", [
    sp(0.447, 0.344, 0.15, 'Pink cloud', 'Dots of pink, orange and white build up the billowing mass.'),
    sp(0.382, 0.664, 0.07, 'Cypress', 'A slim blue tree rises like a flame against the glowing sky.'),
    sp(0.092, 0.676, 0.07, 'Boats', 'Tiny masts on the left mark the line of the sea.'),
], ['Cleveland Museum of Art: The Pink Cloud', 'https://clevelandart.org/art/2020.106'])
A('CMA122351', 'The Burning of the Houses of Lords and Commons', "Flames and smoke roar into the night sky above the Thames as London's Houses of Parliament burn.\nCrowds gathered to watch the fire of 16 October 1834, which raged for hours while a low tide hampered the fight against it. J. M. W. Turner heightened the blaze, turning a news event into a vision of human helplessness before nature's force.", [
    sp(0.437, 0.37, 0.14, 'Inferno', 'The towering flames are far larger than any witness would have seen.'),
    sp(0.224, 0.57, 0.07, 'Bridge', 'The pale arches of a stone bridge stretch across the glowing river.'),
    sp(0.875, 0.822, 0.09, 'Boats', 'Small craft at the lower right head towards the fire.'),
], ['Cleveland Museum of Art: The Burning of the Houses of Lords and Commons', 'https://clevelandart.org/art/1942.647'])
A('CMA135661', 'Diana and Her Nymphs Departing for the Hunt', "The goddess Diana strides forward with her hounds, while her nymphs crowd around her and a satyr grabs at one of them.\nPeter Paul Rubens sets the life-size figures right at the front of the picture. The nymph's resistance to the satyr suggests a contest between virtue and vice, giving a moral edge to a richly sensual scene.", [
    sp(0.5, 0.157, 0.08, 'Crescent crown', 'The jewel on her forehead marks Diana as goddess of the moon too.'),
    sp(0.125, 0.397, 0.11, 'Satyr', 'The goat-legged intruder clutches at a nymph, who pushes him away.'),
    sp(0.188, 0.647, 0.11, 'Hound', 'A tall pale dog noses up to its mistress, eager to set out.'),
], ['Cleveland Museum of Art: Diana and Her Nymphs Departing for the Hunt', 'https://clevelandart.org/art/1959.190'])
A('CMA141936', 'Portrait of Genio C. Scott', 'A bearded man in a dark robe with red cuffs looks up from a table strewn with fishing tackle.\nGenio Scott made his living as a fashion illustrator and publisher, but his passion was fly-fishing. Eastman Johnson fills the room with signs of it: rods against the wall, tied flies on the table and a wallet to store them in.', [
    sp(0.275, 0.63, 0.1, 'Flies and wallet', 'He is about to tuck a tied fly into its leather case.'),
    sp(0.93, 0.27, 0.07, 'Rods', 'Long fishing poles lean upright against the plain wall behind his shoulder.'),
    sp(0.58, 0.202, 0.11, 'Sitter', "He pauses at his hobby and meets the viewer's eye."),
], ['Cleveland Museum of Art: Portrait of Genio C. Scott', 'https://clevelandart.org/art/1965.475'])
A('CMA120286', 'Roses in a Vase', 'Full-blown roses in red, pink, cream and yellow spill from a round green vase.\nPierre-Auguste Renoir said that painting flowers rested his mind, letting him try out tones boldly without fear of losing a canvas. He was especially fond of roses, and builds their heavy heads with soft, curling strokes against a warm, loosely brushed background.', [
    sp(0.519, 0.126, 0.11, 'Red rose', 'Swirls of deep pink paint shape the flower at the top.'),
    sp(0.447, 0.771, 0.11, 'Green vase', 'A bright highlight gives the rounded pot its glossy surface.'),
    sp(0.26, 0.905, 0.09, 'Fallen petals', 'A few pale petals lie scattered on the table beside the pot.'),
], ['Cleveland Museum of Art: Roses in a Vase', 'https://clevelandart.org/art/1941.14'])
A('CMA102578', 'Portrait of Dora Wheeler', "A young woman in a blue dress sits in a carved chair before a golden embroidered hanging.\nDora Wheeler was William Merritt Chase's first private pupil in New York, at a time when few artists would teach women. She went on to design textiles for a decorating firm run by women, and the sumptuous fabric behind her alludes to that work.", [
    sp(0.702, 0.244, 0.09, 'Thoughtful pose', 'Chin on hand, she looks out with a searching, self-assured gaze.'),
    sp(0.417, 0.297, 0.11, 'Yellow flowers', 'Daffodils in a blue and white vase echo the colours of the room.'),
    sp(0.193, 0.117, 0.09, 'Embroidered cat', 'A playful cat is stitched into the silk hanging at upper left.'),
], ['Cleveland Museum of Art: Portrait of Dora Wheeler', 'https://clevelandart.org/art/1921.1239'])
A('CMA151904', 'The Biglin Brothers Turning the Stake', 'Two oarsmen swing their racing shell around a flag on the Schuylkill River as crowds watch from the bank.\nThomas Eakins records a famous Philadelphia race of May 1872. Barney and John Biglin were the best-known rowers of the day, and here they negotiate the halfway turn while their rivals lag behind. They went on to win.', [
    sp(0.707, 0.19, 0.11, 'Turning stake', 'A blue flag on a pole marks the halfway point of the course.'),
    sp(0.386, 0.662, 0.11, 'The brothers', 'Barney and John Biglin work their oars to bring the boat round.'),
    sp(0.638, 0.537, 0.06, 'Rivals', 'The other crew can be seen far behind across the water.'),
], ['Cleveland Museum of Art: The Biglin Brothers Turning the Stake', 'https://clevelandart.org/art/1927.1984'])
A('CMA135265', 'The Duchess of Montejasi', 'An older woman in black sits very still, her eyes heavy and her mouth set.\nEdgar Degas painted many of his relatives, and this is his aunt Stefanina Carafa, probably done during a long stay in Naples. Though a duchess, she wears no finery, only what may be mourning for her brother, and looks stoical and weary.', [
    sp(0.571, 0.355, 0.15, 'Weary face', 'Reddened lids and a level mouth convey tiredness and reserve.'),
    sp(0.498, 0.772, 0.16, 'Black dress', 'The dark mass of mourning clothes anchors the whole composition.'),
    sp(0.157, 0.689, 0.1, 'Bare canvas', 'Loose, unfinished strokes around her leave parts of the background bare and open.'),
], ['Cleveland Museum of Art: The Duchess of Montejasi', 'https://clevelandart.org/art/1958.28'])
A('CMA125104', 'Frieze of Dancers', 'Four dancers in pale skirts bend to tie their slippers along a long, narrow canvas.\nThey may all be the same young woman seen from four sides, an idea Edgar Degas might have drawn from photographs of movement. He let paint run and drip and even dabbed with his thumb, a daring freedom on so large a scale.', [
    sp(0.193, 0.466, 0.14, 'First dancer', 'She leans far over her foot, her red hair catching the light.'),
    sp(0.372, 0.495, 0.14, 'Tying a slipper', 'A second figure repeats the gesture from a different angle.'),
    sp(0.925, 0.641, 0.14, 'Chair', 'A spindly chair closes the sequence at the right edge.'),
], ['Cleveland Museum of Art: Frieze of Dancers', 'https://clevelandart.org/art/1946.83'])
A('CMA136760', 'Saint-Mammès, Loing Canal', 'Boats lie drawn up on the bank beside a canal, with village houses under a wide, shimmering sky.\nSaint-Mammès, where the Loing joins the Seine south of Paris, was cheap to live in, which mattered to the hard-up Alfred Sisley. He painted it often in the 1880s with flickering touches of pure colour that evoke bright outdoor light.', [
    sp(0.199, 0.772, 0.1, 'Beached boat', 'A hull rests on trestles on the sandy bank for repair.'),
    sp(0.626, 0.668, 0.09, 'Village houses', 'Pale walls and red roofs stand among trees across the canal.'),
    sp(0.508, 0.243, 0.19, 'Speckled sky', 'Small broken strokes make the air seem to vibrate with light.'),
], ['Cleveland Museum of Art: Saint-Mammès, Loing Canal', 'https://clevelandart.org/art/1961.262'])
A('CMA152765', "The Doge's Palace, Venice", 'Moored boats and white sails stand before the pink palace of the Doges under a lively blue sky.\nRichard Parkes Bonington reached Venice in 1826. After days of dismal rain the weather cleared, and he painted this study from a boat on the lagoon. Thick swirls of colour mixed while wet show how quickly he worked.', [
    sp(0.818, 0.589, 0.11, "Doge's Palace", 'The patterned pink facade and pointed crest glow in the sun.'),
    sp(0.376, 0.724, 0.1, 'White sail', 'A furled sail forms a bright triangle beside the tall mast.'),
    sp(0.671, 0.196, 0.17, 'Clearing weather', 'Heavy curls of white paint sweep across the sky after days of rain.'),
], ["Cleveland Museum of Art: The Doge's Palace, Venice", 'https://clevelandart.org/art/1985.56'])
A('CMA148969', 'Leaving the Oasis', 'Camel riders set out along a sandy ridge as evening light tints the sky pink.\nJean-Léon Gérôme painted with a polish so fine that the result can seem photographic, yet he composed such scenes in his Paris studio from memories and sketches of his travels. Violet shadows under the camels and the leaping dogs are closely observed.', [
    sp(0.336, 0.717, 0.11, 'Riders', 'Cloaked travellers on tall camels lead the small caravan forward.'),
    sp(0.153, 0.84, 0.07, 'Running dogs', 'Two dark hounds bound ahead, their shadows cast on the sand.'),
    sp(0.783, 0.333, 0.08, 'Date palms', 'Slender trunks rise against the fading sky at the right.'),
], ['Cleveland Museum of Art: Leaving the Oasis', 'https://clevelandart.org/art/1977.126'])
A('CMA124040', 'The Brierwood Pipe', 'Two soldiers in bright red trousers rest by their tents, one with a pipe, the other whittling.\nWinslow Homer painted these Union volunteers during the American Civil War. Their Zouave uniforms were colourful but dangerously visible to sharpshooters. The title echoes a poem in which a soldier smokes and dreams of going home when the fighting ends.', [
    sp(0.576, 0.605, 0.09, 'The pipe', 'One man holds his briar pipe while watching the other work.'),
    sp(0.318, 0.563, 0.08, 'Whittling', 'His companion shapes a small block of wood with a knife.'),
    sp(0.612, 0.313, 0.11, 'Tents', 'White canvas behind them places the quiet moment in an army camp.'),
], ['Cleveland Museum of Art: The Brierwood Pipe', 'https://clevelandart.org/art/1944.524'])
A('CMA111470', 'Outskirts of Paris', 'A tidy house, a canal and green trees lie under fat grey and white clouds at the edge of the city.\nHenri Rousseau, self-taught, left his job at the Paris toll service to paint. Beside his famous jungles he made small local views like this one, in which every house, cloud and tree has its own clear, calm place.', [
    sp(0.132, 0.543, 0.1, 'Red-roofed house', 'Shuttered windows and a tiled roof anchor the left side.'),
    sp(0.32, 0.5, 0.09, 'Tall tree', 'A dark upright tree divides the houses from the open water.'),
    sp(0.336, 0.84, 0.08, 'Strollers', 'Tiny figures walk beside the canal, giving a sense of scale.'),
], ['Cleveland Museum of Art: Outskirts of Paris', 'https://clevelandart.org/art/1929.951'])
A('CMA150851', 'Marie-Yolande de Fitz-James', 'A girl of twelve looks gravely out from a plain reddish-brown background.\nHenri Fantin-Latour painted several members of her family in preparation for a group portrait that was never completed. She wears the same pink and white dress in which her elder sister was painted, with no jewels and her hair simply arranged, as suited her age.', [
    sp(0.423, 0.365, 0.13, 'Solemn eyes', 'Her dark, direct gaze is calm and a little shy.'),
    sp(0.498, 0.803, 0.16, 'White dress', 'Crisp fabric trimmed with lace sets off her bare shoulders.'),
    sp(0.56, 0.17, 0.1, 'Dark hair', 'Her dark hair is drawn up simply at the back, without any ornament.'),
], ['Cleveland Museum of Art: Marie-Yolande de Fitz-James', 'https://clevelandart.org/art/1982.256'])
A('CMA151298', 'Prater Landscape', 'Sunlight floods a park of great trees, where a lone man sits on the grass.\nFerdinand Georg Waldmüller often went to the Prater in Vienna to paint its oaks. Every mass of leaves is closely observed, in keeping with his insistence on truth to nature, a view that cost him his professorship at the Vienna Academy.', [
    sp(0.146, 0.843, 0.05, 'Seated man', 'A small figure rests in the sun, dwarfed by the trees.'),
    sp(0.086, 0.377, 0.1, 'Great oaks', 'Fine touches pick out the foliage of the old trees.'),
    sp(0.447, 0.792, 0.09, 'Bands of light', 'Stripes of sun and shade lead the eye back into the park.'),
], ['Cleveland Museum of Art: Prater Landscape', 'https://clevelandart.org/art/1983.155'])
A('CMA128842', 'Saint Peter Repentant', 'An old man sits with clasped hands and reddened eyes, a rooster beside him and a lantern at his feet.\nThe apostle Peter denied knowing Jesus before the cock crowed, and was overcome with guilt. Georges de La Tour, working in Lorraine, uses simple shapes, muted colour and uncertain lantern light to give that lasting remorse a solemn stillness.', [
    sp(0.115, 0.282, 0.08, 'Rooster', 'The bird recalls the crowing that reminded Peter of his denial.'),
    sp(0.41, 0.313, 0.09, 'Clasped hands', 'His knotted fingers are tightly joined together in prayer and regret.'),
    sp(0.115, 0.835, 0.09, 'Lantern', 'The dim light at his feet suggests long and sleepless nights.'),
], ['Cleveland Museum of Art: Saint Peter Repentant', 'https://clevelandart.org/art/1951.454'])
A('CMA148297', 'The Large Tree', 'Women rest and stand beneath spreading trees in front of a thatched house in Tahiti.\nPaul Gauguin painted this soon after arriving on the island in 1891, having left Europe and his life as a stockbroker behind. Rich colour and simplified figures are meant to be mysterious; he spoke of creating harmonies that represent nothing literally real.', [
    sp(0.183, 0.192, 0.13, 'Great tree', 'Broad dark leaves and pale twisting trunks shelter the group gathered below.'),
    sp(0.624, 0.603, 0.11, 'Woman in red', 'A standing figure in a red wrap forms the centre of the frieze.'),
    sp(0.447, 0.397, 0.11, 'Thatched house', 'A long pale hut with a straw roof stretches across the background.'),
], ['Cleveland Museum of Art: The Large Tree', 'https://clevelandart.org/art/1975.263'])
A('CMA145450', 'Interior of a Church', 'Light falls across the whitewashed arches and tall windows of a Dutch church as two men talk below.\nThe space is largely invented, but Emanuel de Witte borrowed features from the Old Church in Amsterdam. Protestants had stripped such buildings of their images, and painters were drawn to the play of light and shadow on the bare walls.', [
    sp(0.193, 0.908, 0.09, 'Two men', 'Small dark figures give the measure of the huge building.'),
    sp(0.459, 0.605, 0.11, 'Great window', 'Daylight streams through the leaded glass at the far end.'),
    sp(0.633, 0.553, 0.07, 'Memorial board', 'A dark diamond-shaped board with a coat of arms hangs on the pillar.'),
], ['Cleveland Museum of Art: Interior of a Church', 'https://clevelandart.org/art/1971.1'])
A('CMA136510', 'Water Lilies (Agapanthus)', 'Lily pads and blossoms float across a vast field of violet and green water.\nClaude Monet spent his last decades painting the garden he made at Giverny. On this very wide canvas he leaves out both banks and horizon, so that the pond seems limitless, with reflections and the surface itself merging in shifting light.', [
    sp(0.62, 0.175, 0.1, 'Lily cluster', 'Pale pads and flowers gather at the top of the pond.'),
    sp(0.895, 0.854, 0.11, 'Red blooms', 'Small touches of red and yellow glow near the lower right corner.'),
    sp(0.163, 0.657, 0.17, 'Violet water', 'Layers of paint blend reflection and depth into one surface.'),
], ['Cleveland Museum of Art: Water Lilies (Agapanthus)', 'https://clevelandart.org/art/1960.81'])
A('CMA135336', 'Berthe Morisot with a Muff', 'A woman in a feathered hat and fur coat is shown in profile, her hands in a muff.\nÉdouard Manet painted his fellow artist Berthe Morisot ten times between 1868 and 1874, when she married his brother. The quick, broad brushwork and unfinished lower part may be a nod to the sketch-like manner of her own paintings.', [
    sp(0.497, 0.146, 0.11, 'Feathered hat', 'Dashes of white and black make the plumes seem to flutter.'),
    sp(0.427, 0.359, 0.09, 'Profile', 'Her sharp features and dark wisps of hair are full of life.'),
    sp(0.272, 0.793, 0.14, 'Sketched coat', 'Slashing strokes of black and brown dissolve towards the bottom of the canvas.'),
], ['Cleveland Museum of Art: Berthe Morisot with a Muff', 'https://clevelandart.org/art/1958.34'])
A('CMA124092', 'Portrait of a Woman', 'A young woman in black and shimmering white satin stands between a red table and chair.\nGerard ter Borch was famous for painting satin, flicking and wiping paint to make it gleam. He records the jewels, lace and ribbons of her costume with great care, then isolates her in a bare room so that her cool composure holds our attention.', [
    sp(0.479, 0.23, 0.07, 'Face', 'Her pale, composed features are framed by clusters of curls.'),
    sp(0.391, 0.751, 0.1, 'Satin skirt', 'Fine strokes of light make the folds of silver fabric shine.'),
    sp(0.905, 0.689, 0.09, 'Red chair', 'The velvet seat adds warmth to the plain grey room.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1944.93'])
A('CMA153603', 'Portrait of Machtelt Suijs', "A seated woman in a white headdress and fur-lined gown holds a long rosary.\nMaarten van Heemskerck painted her in Alkmaar after several years in Rome. The classical mask and tense, elegant hands show what he learned there, while the careful textures are very Netherlandish. The coat of arms combines her family's emblems with her husband's.", [
    sp(0.092, 0.163, 0.09, 'Mask and arms', 'A grotesque face holds up the coat of arms beside her.'),
    sp(0.446, 0.897, 0.09, 'Elegant hands', 'Long fingers wearing several rings are posed with an Italian kind of grace.'),
    sp(0.8, 0.772, 0.1, 'Fur', 'Soft dark fur is rendered hair by hair along her sleeve.'),
], ['Cleveland Museum of Art: Portrait of Machtelt Suijs', 'https://clevelandart.org/art/1987.136'])
A('CMA148369', 'Portrait of Elizabeth Spiegel', "An eleven-year-old girl in a golden-brown satin gown holds a recorder and looks out.\nThe picture belongs to a series on the five senses, each showing a daughter of a wealthy Amsterdam family; Elizabeth stands for hearing. Her pearls, satin and imported ostrich feathers display both family prosperity and the city's world-wide trade.", [
    sp(0.132, 0.762, 0.09, 'Recorder', 'The wooden instrument in her hands identifies her as the sense of hearing.'),
    sp(0.607, 0.094, 0.08, 'Ostrich feathers', 'Soft reddish plumes, brought all the way from Africa, crown her dark hair.'),
    sp(0.501, 0.47, 0.08, 'Pearls', 'A short necklace of pearls shines above the broad pale collar of her gown.'),
], ['Cleveland Museum of Art: Portrait of Elizabeth Spiegel', 'https://clevelandart.org/art/1975.81'])
A('CMA146469', 'Portrait of a Woman', 'A woman with braided hair and a lace collar rests her spread fingers against her chest.\nAgnolo Bronzino was court painter to the Medici in Florence, and the sitter was probably connected with the court. Smooth, flawless paint and a plain background favour status and refinement over personality; the hand gesture is an ancient sign of modesty.', [
    sp(0.477, 0.835, 0.11, 'Poised hand', 'Her elegantly spread fingers press lightly against the front of her dark bodice.'),
    sp(0.437, 0.104, 0.11, 'Jewelled net', 'A net set with beads covers her tightly braided hair.'),
    sp(0.549, 0.553, 0.09, 'Gold chain', 'A heavy necklace and long chain signal wealth and rank.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1972.121'])
A('CMA135185', 'Mount Sainte-Victoire', "The blue-grey mountain rises above patches of green pines and orange earth.\nPaul Cezanne returned to this peak near Aix-en-Provence again and again in his last twenty years. He set up his easel beside a road, letting a pine branch at the top echo the mountain's slope and tie the near view to the far.", [
    sp(0.539, 0.256, 0.13, 'Summit', 'The mountain is built from flat planes of cool colour.'),
    sp(0.687, 0.59, 0.13, 'Pine', 'A rounded dark crown stands out in the middle ground.'),
    sp(0.163, 0.821, 0.12, 'Warm earth', 'Broad orange and pink strokes of bare ground bring the foreground towards us.'),
], ['Cleveland Museum of Art: Mount Sainte-Victoire', 'https://clevelandart.org/art/1958.21'])
A('CMA119697', 'Boats at Berck-sur-Mer', 'Dark-sailed fishing boats dot a choppy blue-green sea under a grey sky.\nÉdouard Manet loved the coast and had gone to sea as a youth. Staying at Berck on the Channel in 1873, he sketched the boats rapidly, with touches of white for the waves and a horizon that curves slightly, as the sea does.', [
    sp(0.214, 0.49, 0.13, 'Near boat', 'A dark-hulled boat with brown sails leans over into the stiff breeze.'),
    sp(0.671, 0.473, 0.13, 'Fishing fleet', 'A long line of small craft crowds towards the slightly curving horizon.'),
    sp(0.468, 0.811, 0.14, 'White caps', 'Quick horizontal strokes of white suggest the restless, wind-ruffled water.'),
], ['Cleveland Museum of Art: Boats at Berck-sur-Mer', 'https://clevelandart.org/art/1940.534'])
A('CMA95272', "Gardener's House at Antibes", 'Blossoming trees screen a pink-roofed house, with the sea and distant Alps beyond.\nClaude Monet spent four months at Antibes in 1888, struggling at times against winds that threatened his easel, and finished nearly forty works. Thick, bright paint conveys the glare of southern midday, and small dabs of green announce the start of spring.', [
    sp(0.356, 0.757, 0.11, 'Tiled roof', 'Pink and orange strokes shimmer across the roof of the low house.'),
    sp(0.122, 0.343, 0.11, 'Spring buds', 'Flecks of green and white scatter over the slender branches.'),
    sp(0.336, 0.443, 0.06, 'Town across the water', 'The pale towers of a town are glimpsed far off beyond the blue bay.'),
], ["Cleveland Museum of Art: Gardener's House at Antibes", 'https://clevelandart.org/art/1916.1044'])
A('CMA154283', 'Symbolic Head', 'A helmeted head in strict profile gazes out from a red and brown ground.\nOdilon Redon often painted heads like this as images of the spirit turning away from material things towards dreams and reverie. Study of the painting shows a woman holding a green staff. Its frames within frames reinforce the sense of inward vision.', [
    sp(0.294, 0.303, 0.11, 'Closed profile', 'The dark face looks steadily to the left, as if inward.'),
    sp(0.559, 0.292, 0.11, 'Helmet', 'A broad pale band of paint outlines the close-fitting headgear.'),
    sp(0.647, 0.783, 0.11, 'Ornaments', "Flecks of red and gold glint on the figure's garment."),
], ['Cleveland Museum of Art: Symbolic Head', 'https://clevelandart.org/art/1988.91'])
A('CMA92951', 'The Lovers', 'A young couple step from a sunny garden through French windows into an upholstered room.\nJames Tissot painted this early in his London years, for an audience that enjoyed pictures hinting at a story. The woman presses her hands together as if weighing something, perhaps a proposal from the man behind her; nothing is settled.', [
    sp(0.414, 0.344, 0.1, 'Her gesture', 'With her joined fingers raised to her lips, she seems lost in deliberation.'),
    sp(0.595, 0.351, 0.1, 'The suitor', 'He follows closely behind her in the doorway, watching for her answer.'),
    sp(0.354, 0.626, 0.14, 'Fashionable dress', "Tight drapery and fringe show the painter's eye for fashion."),
], ['Cleveland Museum of Art: The Lovers', 'https://clevelandart.org/art/2022.140'])
A('CMA160289', 'Portrait of Lisa Colt Curtis', 'A young woman in a pale satin gown stands beside a small table, as if about to welcome guests.\nJohn Singer Sargent painted her in 1898, soon after she married his distant cousin Ralph Curtis, whose family had a palace in Venice. An inscription dedicates the portrait to the couple, suggesting it was a wedding present.', [
    sp(0.463, 0.157, 0.14, 'Easy smile', 'Her tilted head and direct look give a gracious air.'),
    sp(0.419, 0.584, 0.16, 'Satin gown', 'Long, fluid strokes of the brush catch the gleam of the pale fabric.'),
    sp(0.199, 0.48, 0.12, 'Side table', 'One hand trails back to rest on the small table behind her.'),
], ['Cleveland Museum of Art: Portrait of Lisa Colt Curtis', 'https://clevelandart.org/art/1998.168'])
A('CMA122348', 'A Young Man with a Chain', 'A young man with curly hair, a striped scarf and a jewelled chain emerges from a dim oval.\nThis is a tronie, a Dutch study of a face and costume, not a portrait of a named person. Rembrandt used such heads to try out light and expression. It bears his monogram, though its authorship has been debated.', [
    sp(0.497, 0.334, 0.11, 'Lit face', 'Strong light falls from one side, modelling the young features against shadow.'),
    sp(0.469, 0.553, 0.1, 'Striped scarf', 'An unusual wrap adds an exotic note to the costume.'),
    sp(0.363, 0.872, 0.08, 'Pendant', 'A glittering gold jewel hangs low on the chain across his dark clothes.'),
], ['Cleveland Museum of Art: A Young Man with a Chain', 'https://clevelandart.org/art/1942.644'])
A('CMA131819', 'A Genoese Lady with Her Child', "A woman in a sweeping red gown turns towards us as a small child reaches up for her hand.\nAnthony van Dyck transformed grand portraiture in Genoa. Earlier full-lengths stressed rank above likeness, but he joins magnificence with warmth: the lively face, the dark curtain and great column, and the child's eager gesture make the sitters seem present.", [
    sp(0.476, 0.157, 0.08, 'Face and ruff', 'A wide pleated blue-grey collar frames her alert and rosy face.'),
    sp(0.188, 0.72, 0.11, 'Child', "The little one looks up and clutches at the mother's hand."),
    sp(0.658, 0.689, 0.14, 'Red gown', 'The rich cloth fills the lower canvas with glowing colour.'),
], ['Cleveland Museum of Art: A Genoese Lady with Her Child', 'https://clevelandart.org/art/1954.392'])
A('CMA150840', 'Flowers in a Vase', 'A great pink rose, a red flower and a pale narcissus stand in a glass flask against darkness.\nSimon Verelst achieves elegance with very few blooms. A window shines in the glass, and small chips in the stone ledge make it feel solid. The Dutch painter later moved to London and won fame there.', [
    sp(0.169, 0.449, 0.13, 'Pink rose', 'Layer upon layer of petals form the heart of the composition.'),
    sp(0.783, 0.157, 0.1, 'Narcissus', 'The pale bloom with its frilled centre bends out at the upper right.'),
    sp(0.683, 0.845, 0.09, 'Reflection', 'A window glints on the curve of the glass vase.'),
], ['Cleveland Museum of Art: Flowers in a Vase', 'https://clevelandart.org/art/1982.246'])
A('CMA117715', 'The Old Road to the Sea', 'A sandy track runs through dune grass towards a strip of blue water under puffy clouds.\nWilliam Merritt Chase ran a summer school at Shinnecock on Long Island, where he and his students were early champions of painting outdoors in America. Varied brushwork and warm colour make this open view glow with summer light.', [
    sp(0.153, 0.803, 0.13, 'Sandy track', 'Twin ruts lead the eye from the corner towards the shore.'),
    sp(0.722, 0.497, 0.08, 'Shrubs', 'A low clump of yellowing bushes breaks the long, flat line of the horizon.'),
    sp(0.264, 0.14, 0.14, 'Shinnecock sky', 'Bright white heaped masses drift across a wide blue summer sky.'),
], ['Cleveland Museum of Art: The Old Road to the Sea', 'https://clevelandart.org/art/1938.333'])
A('CMA144431', 'Peasants Crossing a Stream', 'Country people drive cattle and sheep through a shallow ford overhung by willows.\nJan Siberechts, working in Antwerp, made such river crossings his speciality. The bright clothes of the peasants stand out against cool greens, and the still water gives back silvery reflections. He reused favourite figures, such as the woman with a jug, in other pictures.', [
    sp(0.443, 0.794, 0.08, 'Wading woman', 'She picks her way through the water carrying a vessel.'),
    sp(0.596, 0.668, 0.07, 'Rider', 'A figure in red on horseback keeps the herd moving.'),
    sp(0.687, 0.416, 0.11, 'Pollard willow', 'The gnarled trunk of a cropped tree leans out over the crossing.'),
], ['Cleveland Museum of Art: Peasants Crossing a Stream', 'https://clevelandart.org/art/1969.18'])
A('CMA143261', 'Landscape with Saint John the Baptist', 'John the Baptist preaches to a colourful crowd on a ledge above a vast panorama of crags, coast and sea.\nThis is a world landscape, a type made popular by Joachim Patinir, in which a small religious scene sits before an immense view. Herri met de Bles invented the harbour city and the fantastic cliffs to suggest the breadth of creation.', [
    sp(0.153, 0.809, 0.13, 'Preacher and crowd', 'Listeners in bright and exotic dress gather around the Baptist.'),
    sp(0.773, 0.34, 0.11, 'Harbour city', 'An imaginary port with round towers and walls spreads along the water.'),
    sp(0.153, 0.213, 0.13, 'Fantastic cliffs', 'Jagged grey rocks topped with small castle buildings loom at the left.'),
], ['Cleveland Museum of Art: Landscape with Saint John the Baptist', 'https://clevelandart.org/art/1967.20'])
A('CMA148959', 'Portrait of a Woman', 'A woman in black with a broad lace collar looks quietly and seriously at the viewer.\nGovaert Flinck, who trained with Rembrandt, painted her in 1646. An inscription added later to the back led people to take her for the scholar Anna Maria van Schurman, but her age and features do not fit, so she remains unknown.', [
    sp(0.475, 0.334, 0.11, 'Expression', 'Her level eyes and closed lips convey dignity and reflection.'),
    sp(0.68, 0.67, 0.09, 'Lace collar', 'Delicate openwork is described thread by thread against the black.'),
    sp(0.42, 0.726, 0.07, 'Ribbon bow', 'A small striped bow ties the collar at the front.'),
], ['Cleveland Museum of Art: Portrait of a Woman', 'https://clevelandart.org/art/1977.117'])
A('CMA125091', 'The Beach at Deauville', 'Holidaymakers sit on chairs beside a bathing hut as the sea breeze ruffles the shore.\nIn the 1860s Eugène Boudin often painted fashionable visitors to the Normandy resorts. The relaxed group and the chair tipped over in the foreground give the sense of a passing moment, set down on a small wooden panel beneath a big grey sky.', [
    sp(0.346, 0.689, 0.14, 'Seated party', 'Wide skirts and dark coats cluster in the shelter of the hut.'),
    sp(0.199, 0.86, 0.09, 'Fallen chair', 'An overturned seat suggests a gust or a hasty departure.'),
    sp(0.741, 0.685, 0.09, 'Figure in red', 'A red jacket adds a bright accent near the water.'),
], ['Cleveland Museum of Art: The Beach at Deauville', 'https://clevelandart.org/art/1946.71'])

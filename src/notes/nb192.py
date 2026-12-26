# Batch 192: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435590', 'Family Group in a Landscape', "A father in black points into the distance while a mother in red sits among their children.\nJacques d'Arthois, a Brussels landscape painter, gives the setting as much care as the sitters. Tall trees shelter the family, and a broad blue plain opens beyond the father's outstretched arm. The formal poses sit comfortably within the relaxed outdoor setting.", [
    sp(0.435, 0.506, 0.05, 'Pointing hand', "The father's outstretched arm leads the eye toward the open country."),
    sp(0.707, 0.787, 0.08, 'Mother in red', 'Her bright dress is the strongest colour in the whole group.'),
], ['Metropolitan Museum of Art: Family Group in a Landscape', 'https://www.metmuseum.org/art/collection/search/435590'])
A('MET435603', 'A Footman Sleeping', 'A footman in a braided coat and yellow breeches has dozed off on a carved bench.\nCharles Bargue, known for small, exact pictures, renders wood, tapestry and fabric with great precision. The dropped gloves and slumped head make a quiet joke about a servant off duty. It rewards a slow look at every surface and texture.', [
    sp(0.466, 0.397, 0.07, 'Bowed head', 'His chin sinks toward the chest as sleep takes over.'),
    sp(0.184, 0.908, 0.05, 'Fallen glove', 'A white glove lies forgotten on the floor beside the bench.'),
], ['Metropolitan Museum of Art: A Footman Sleeping', 'https://www.metmuseum.org/art/collection/search/435603'])
A('MET435633', 'Skating at Sloten, near Amsterdam', 'Villagers skate, walk and pull sledges on a frozen waterway below a church under a dark sky.\nJohannes Beerstraten often painted winter views of Dutch villages. Heavy clouds press down, so the snow-covered roofs and the warm brick church glow all the more brightly against them. Dozens of tiny figures give the village a lively winter bustle.', [
    sp(0.539, 0.652, 0.08, 'Village church', 'Its lit walls and slender spire anchor the whole scene.'),
    sp(0.437, 0.942, 0.05, 'Sledge', 'A red sledge adds a bright note to the busy ice.'),
], ['Metropolitan Museum of Art: Skating at Sloten, near Amsterdam', 'https://www.metmuseum.org/art/collection/search/435633'])
A('MET435647', "Vaprio d'Adda", 'White villas and houses line the far bank of a broad river under a dramatic blue sky.\nBernardo Bellotto, nephew of Canaletto, painted this town in Lombardy with sharp, clear detail. Small figures on the near bank give a sense of scale and leisure. The calm water and lively clouds give the view unusual atmosphere.', [
    sp(0.396, 0.562, 0.08, 'White villas', 'Crisp light picks out the walls and windows across the water.'),
    sp(0.856, 0.879, 0.07, 'Figures on the bank', 'A small group in bright clothes pauses beside the river.'),
], ["Metropolitan Museum of Art: Vaprio d'Adda", 'https://www.metmuseum.org/art/collection/search/435647'])
A('MET435655', 'Rest', 'Herders pause beneath a tall tree with cattle, sheep, goats and a dog around them.\nNicolaes Berchem became famous for pastoral scenes filled with animals and warm light. Painted early in his career, this one sets resting figures against a wide, softly clouded sky. The bare branches and drifting sky add height and air to the scene.', [
    sp(0.348, 0.617, 0.07, 'Cow', 'The brown cow stands patiently over the flock. He towers above.'),
    sp(0.601, 0.787, 0.07, 'Resting woman', 'She sits on the ground with animals gathered close by.'),
    sp(0.828, 0.924, 0.04, 'Dog', 'The dog noses at the earth at the edge of the group.'),
], ['Metropolitan Museum of Art: Rest', 'https://www.metmuseum.org/art/collection/search/435655'])
A('MET435664', 'Portrait of a Young Man', "A young man with bushy auburn hair holds a red cloak and looks directly outward.\nBiagio d'Antonio worked in Florence in the later fifteenth century. The crisp outline of the sitter stands against a bright blue sky and a distant landscape of hills, fields and water. The portrait combines sharp observation with a proud, reserved bearing.", [
    sp(0.380, 0.289, 0.07, 'Steady look', 'Dark eyes meet the viewer with calm self-possession. The gaze holds.'),
    sp(0.273, 0.803, 0.05, 'Hand on cloak', 'His fingers grip the fold of red cloth at his chest.'),
    sp(0.815, 0.438, 0.07, 'Distant country', 'Fields and a lone tree recede into the far background.'),
], ['Metropolitan Museum of Art: Portrait of a Young Man', 'https://www.metmuseum.org/art/collection/search/435664'])
A('MET435684', 'Roman Landscape', 'Figures rest on a sunlit slope beneath tall trees, with a fortified town on the far hill.\nArnold Böcklin, born in Basel, spent long periods in Italy. This early view, painted on several joined pieces of canvas, blends careful observation of the Roman countryside with a dreamy, poetic mood. The dry, sunlit ground and dark trees set up a gentle contrast.', [
    sp(0.250, 0.440, 0.07, 'Hill town', 'Towers rise in dark silhouette against the pale evening. Beyond lies open country.'),
    sp(0.656, 0.653, 0.07, 'Resting women', 'Figures in light dresses sit among the grasses. They rest at ease.'),
], ['Metropolitan Museum of Art: Roman Landscape', 'https://www.metmuseum.org/art/collection/search/435684'])
A('MET435708', 'Roman Girl at a Fountain', 'A girl stretches on tiptoe to drink from a stream of water above a stone basin.\nLéon Bonnat painted Italian subjects with strong light and solid form. Her red, white and green costume and the warm stone stand out clearly against the blue sky. Her bare feet and lifted heels show the effort of reaching.', [
    sp(0.669, 0.123, 0.04, 'Water spout', 'A thin stream falls from the carved mouth in the wall.'),
    sp(0.544, 0.243, 0.07, 'Upturned face', 'She tilts her head back to catch the cool water.'),
    sp(0.669, 0.626, 0.1, 'Stone basin', 'The broad bowl gives the composition a calm, weighty centre.'),
], ['Metropolitan Museum of Art: Roman Girl at a Fountain', 'https://www.metmuseum.org/art/collection/search/435708'])
A('MET435723', 'Barnyard Scene', 'Cows, pigs and a milkmaid gather beside a low barn below a brick church tower.\nAnthonie van Borssom worked near Amsterdam and admired the animal painters of his day. The shaded farmyard contrasts with the open sky, giving an everyday chore a quiet dignity. Sheep and pigs add to the busy but peaceful mood of evening.', [
    sp(0.312, 0.820, 0.06, 'Milking', 'A woman crouches beside her cow to fill the pail.'),
    sp(0.558, 0.807, 0.07, 'Lying cow', 'Its white and brown coat catches the light in the yard.'),
    sp(0.784, 0.284, 0.07, 'Church tower', 'The red brick tower rises above the dark trees. It marks the village.'),
], ['Metropolitan Museum of Art: Barnyard Scene', 'https://www.metmuseum.org/art/collection/search/435723'])
A('MET435771', 'The Spinner', 'An old woman works a spinning wheel while an old man sits beside her with his stick.\nQuirijn van Brekelenkam of Leiden specialised in modest interiors. The quiet light and simple furnishings suggest the patient rhythm of work and rest in a humble household. A cupboard, chair and dishes complete the picture of everyday life.', [
    sp(0.243, 0.569, 0.08, 'Spinning wheel', 'The large wooden wheel draws the eye to her labour.'),
    sp(0.620, 0.460, 0.07, 'Old man', 'He sits quietly in his chair and looks outward. His stick rests nearby.'),
    sp(0.733, 0.908, 0.04, 'Simple meal', 'A bit of food waits on a plate on the floor.'),
], ['Metropolitan Museum of Art: The Spinner', 'https://www.metmuseum.org/art/collection/search/435771'])
A('MET435775', 'Kynance', 'Dark, jagged rocks rise from a pale sandy beach on the coast of Cornwall.\nJohn Brett, linked early in life with the Pre-Raphaelites, painted the sea and shore with geological care. Every ledge and stain of the serpentine stone is set out under a soft, milky sky. The wet beach reflects the colours of rock and sky.', [
    sp(0.437, 0.367, 0.08, 'Tall rock', 'The pointed stack towers over the wet sand. Its ridges catch soft light.'),
    sp(0.081, 0.735, 0.05, 'Breaking surf', 'White foam curls in from the left edge. It brings movement to the calm.'),
], ['Metropolitan Museum of Art: Kynance', 'https://www.metmuseum.org/art/collection/search/435775'])
A('MET435842', 'A State Yacht and Other Craft in Calm Water', 'Sailing boats rest on glassy water beneath a huge sky of soft clouds.\nJan van de Cappelle was a wealthy Amsterdam dyer who painted superbly in his spare time. Calm reflections and muted silver and brown tones create a feeling of complete stillness. The low horizon gives most of the picture over to the air.', [
    sp(0.498, 0.51, 0.09, 'Large sails', 'Slack canvas hangs high in the motionless air. They tower above the fleet.'),
    sp(0.264, 0.792, 0.06, 'Rowing boat', 'A crowded small boat crosses the smooth surface. Passengers crowd together inside.'),
], ['Metropolitan Museum of Art: A State Yacht and Other Craft in Calm Water', 'https://www.metmuseum.org/art/collection/search/435842'])
A('MET435849', 'Mrs. William Astor (Caroline Webster Schermerhorn, 1831–1908)', 'A woman in a black evening gown with lace collar stands against a golden-brown backdrop.\nCarolus-Duran was a fashionable Paris portraitist who taught John Singer Sargent. He shows the leader of New York society full length, poised and commanding, with hands clasped before her. The rich backdrop sets off the dark dress with theatrical effect.', [
    sp(0.467, 0.209, 0.05, 'Poised face', 'Her level gaze suggests confidence and social authority. A small dark ornament crowns it.'),
    sp(0.396, 0.511, 0.05, 'Clasped hands', 'Folded hands stand out pale against the dark satin. The gesture is calm.'),
], ['Metropolitan Museum of Art: Mrs. William Astor (Caroline Webster Schermerhorn, 1831–1908)', 'https://www.metmuseum.org/art/collection/search/435849'])
A('MET435862', 'The Route Nationale at Samer', 'A long pale road runs past red-roofed cottages under a cloudy evening sky.\nJean-Charles Cazin painted the region around Samer, his birthplace in northern France. A lone walker, a distant cart and bare trees give the ordinary highway a gentle melancholy. Muted pinks and greys unite the sky, road and houses.', [
    sp(0.372, 0.731, 0.05, 'Walker', 'A single figure stands small on the broad road. The figure adds quiet scale.'),
    sp(0.783, 0.472, 0.09, 'Cottages', 'Warm red roofs gather along the right side. They offer a homely note.'),
], ['Metropolitan Museum of Art: The Route Nationale at Samer', 'https://www.metmuseum.org/art/collection/search/435862'])
A('MET435886', 'Jean-Baptiste Colbert (1619–1683)', "A man with long dark curls and black robes holds a folded paper and smiles slightly.\nPhilippe de Champaigne painted Colbert in 1655, before the sitter became Louis XIV's chief minister of finance. The sober colours and crisp white collar and cuff focus attention on face and hand. The result is dignified, direct and quietly confident.", [
    sp(0.486, 0.238, 0.07, 'Faint smile', 'A guarded, knowing expression plays across his face. It seems watchful and shrewd.'),
    sp(0.788, 0.661, 0.05, 'Folded letter', 'The paper in his hand hints at official business. He holds it forward.'),
], ['Metropolitan Museum of Art: Jean-Baptiste Colbert (1619–1683)', 'https://www.metmuseum.org/art/collection/search/435886'])
A('MET435895', 'Self-Portrait', 'A man in spectacles and a fur collar turns sharply to look over his shoulder.\nGeorge Chinnery, born in London, spent much of his life in India and on the China coast. Quick, loose brushwork leaves the lower part sketchy while the ruddy face is fully alive. The pose gives the likeness a sense of sudden, lively attention.', [
    sp(0.472, 0.313, 0.07, 'Spectacles', 'He peers over the small round lenses with a searching eye.'),
    sp(0.199, 0.835, 0.09, 'Free brushwork', 'Broad brown strokes merely suggest the coat. The canvas shows through in places.'),
], ['Metropolitan Museum of Art: Self-Portrait', 'https://www.metmuseum.org/art/collection/search/435895'])
A('MET435916', 'Henry II (1519–1559), King of France', "A king in black and white rides a stepping horse decked in silver-trimmed cloth.\nThis equestrian portrait comes from the circle of the French court painter François Clouet. The horse's profile, the plumes and the classical columns present the ruler with formal grandeur. The careful patterns show a love of costly courtly display.", [
    sp(0.499, 0.138, 0.04, 'The king', 'His calm face sits beneath a dark feathered cap. He rides with upright ease.'),
    sp(0.104, 0.282, 0.06, 'White plumes', "Tall feathers crown the horse's head. They echo his own feathered cap."),
    sp(0.711, 0.561, 0.08, 'Rich trappings', "Patterned cloth and tassels drape the horse's body. They fall almost to the ground."),
], ['Metropolitan Museum of Art: Henry II (1519–1559), King of France', 'https://www.metmuseum.org/art/collection/search/435916'])
A('MET435918', 'Vanitas Still Life', 'A globe, violin, books, jewels and a skull crowd a table under a looped curtain.\nEdwaert Collier painted many such reminders that wealth, learning and music do not last. Each object is rendered precisely, inviting a slow look before its sober message sinks in. The dark background makes the metal, paper and wood gleam.', [
    sp(0.478, 0.258, 0.06, 'Globe', 'The world itself sits among the passing treasures. It rests on an ornate stand.'),
    sp(0.946, 0.65, 0.04, 'Skull', 'Half hidden at the edge, it reminds us of death.'),
    sp(0.567, 0.848, 0.06, 'Printed portrait', 'An engraved face hangs over the edge of the table.'),
], ['Metropolitan Museum of Art: Vanitas Still Life', 'https://www.metmuseum.org/art/collection/search/435918'])
A('MET436009', 'A Brook in a Clearing', 'A quiet stream winds between tall trunks in a deep green wood.\nGustave Courbet, leader of the Realists, often painted the forests and streams of his native region. Thick, broad strokes build up leaves and reflections, inviting us into cool shade. Only a little pale light breaks through the dense canopy overhead.', [
    sp(0.305, 0.6, 0.09, 'Still water', 'The dark brook mirrors the foliage above it. Soft reflections blur its surface.'),
    sp(0.153, 0.35, 0.07, 'Tall trunks', 'Slim reddish stems frame the left side. They rise out of view.'),
], ['Metropolitan Museum of Art: A Brook in a Clearing', 'https://www.metmuseum.org/art/collection/search/436009'])
A('MET436057', 'Hautbois Common, Norfolk', 'A grove of trees stands on open common land beneath rolling grey clouds.\nJohn Crome founded the Norwich school of landscape painting and drew on the countryside around his home. Cattle and a sandy track give scale to the broad, windy view. The low horizon leaves plenty of room for changing weather.', [
    sp(0.458, 0.47, 0.1, 'Grove', 'A dense cluster of crowns dominates the flat ground. Their shapes stand against the clouds.'),
    sp(0.417, 0.893, 0.07, 'Sandy track', 'The pale path leads the eye into the distance. It winds gently away.'),
], ['Metropolitan Museum of Art: Hautbois Common, Norfolk', 'https://www.metmuseum.org/art/collection/search/436057'])
A('MET436229', 'Imaginary Landscape', 'Great trees frame a deep valley with water, small figures and blue mountains beyond.\nGaspard Dughet, brother-in-law of Nicolas Poussin, painted idealised views inspired by the hills around Rome. Light and shade are arranged in layers that draw the eye far into the distance. The calm order makes nature seem both grand and welcoming.', [
    sp(0.433, 0.802, 0.07, 'Small figures', 'Travellers rest in the shadow beside the path. Their small scale emphasises the trees.'),
    sp(0.497, 0.417, 0.06, 'Blue peaks', 'Pale mountains close the view under a glowing sky. They seem very far away.'),
], ['Metropolitan Museum of Art: Imaginary Landscape', 'https://www.metmuseum.org/art/collection/search/436229'])
A('MET436230', 'Card Players in a Drawing Room', 'Elegantly dressed people gather around card tables in a crimson room.\nPierre Louis Dumesnil records polite evening entertainment in mid eighteenth century Paris. Candlelight, mirrors and framed pictures create a warm, enclosed world, while a servant tends the fire at the left. Guests chat, watch and play in small, lively groups.', [
    sp(0.641, 0.507, 0.05, 'Card table', 'Players lean in over the green cloth by candlelight. Cards and coins lie there.'),
    sp(0.244, 0.723, 0.06, 'Tending the fire', 'A figure kneels at the hearth away from the game.'),
    sp(0.885, 0.901, 0.04, 'Little dog', 'A small pet curls on the floor at the right.'),
], ['Metropolitan Museum of Art: Card Players in a Drawing Room', 'https://www.metmuseum.org/art/collection/search/436230'])
A('MET436267', 'A Musical Party', 'A richly dressed man listens as a woman and a young man share a song book.\nGerbrand van den Eeckhout was a pupil and friend of Rembrandt. Warm light picks the players out of the deep shadow, and a sleeping dog completes the relaxed, private gathering. The quiet moment feels as if a visitor has just walked in.', [
    sp(0.305, 0.533, 0.06, 'Listening man', 'His yellow jacket glows as he leans back. He seems lost in thought.'),
    sp(0.540, 0.533, 0.06, 'Singer', 'The woman bends over the music in her lap. Her headscarf catches light.'),
    sp(0.202, 0.834, 0.07, 'Dog', "The hound lies quietly at the man's feet. Its head rests low."),
], ['Metropolitan Museum of Art: A Musical Party', 'https://www.metmuseum.org/art/collection/search/436267'])
A('MET436270', 'Conversation Piece (The Sense of Smell)', 'A man offers a pinch of snuff while a seated woman and another man look on.\nJan Ekels the Younger painted refined Amsterdam interiors with smooth finish. The scene stands for the sense of smell, and the patterned carpet and green tablecloth are rendered with care. Small gestures and glances link the three people in a quiet story.', [
    sp(0.253, 0.49, 0.05, 'Snuff', 'He raises his fingers to his nose with a flourish.'),
    sp(0.379, 0.563, 0.06, 'Seated woman', 'Her white dress is the brightest shape in the room.'),
    sp(0.437, 0.897, 0.08, 'Patterned carpet', 'Bold circles of colour spread across the floor. It adds warmth and pattern.'),
], ['Metropolitan Museum of Art: Conversation Piece (The Sense of Smell)', 'https://www.metmuseum.org/art/collection/search/436270'])
A('MET436290', 'Flowers by a Stone Vase', "Tulips, roses and other blooms spill from a ledge beside a carved urn.\nPeter Faes, a Flemish specialist in flowers, followed the polished manner of the great Dutch still-life painters. Insects and a bird's nest reward close looking. The dark background makes every single petal and leaf stand out vividly.", [
    sp(0.603, 0.376, 0.07, 'Striped tulip', 'Its flamed petals curl open in front of the vase.'),
    sp(0.841, 0.751, 0.06, "Bird's nest", 'Small eggs rest in a woven nest on the ledge.'),
    sp(0.603, 0.908, 0.04, 'Butterfly', 'A pale butterfly settles at the edge of the stone.'),
], ['Metropolitan Museum of Art: Flowers by a Stone Vase', 'https://www.metmuseum.org/art/collection/search/436290'])
A('MET436329', 'Gathering Olives at Tivoli', 'People harvest olives from a leaning tree above a valley with a waterfall.\nFrançois-Louis Français painted this view near Rome in warm evening light. A figure with a long pole knocks down fruit while others collect it on the slope below. The tall tree fills the sky and gives the composition its shape.', [
    sp(0.774, 0.585, 0.05, 'Beating the branches', 'A long pole reaches up to shake the fruit loose.'),
    sp(0.277, 0.810, 0.06, 'Gatherers', 'Figures stoop to collect olives from the grass. Baskets wait nearby.'),
    sp(0.620, 0.660, 0.06, 'Waterfall', 'Falling water gleams in the distant gorge. It suggests a cool spray.'),
], ['Metropolitan Museum of Art: Gathering Olives at Tivoli', 'https://www.metmuseum.org/art/collection/search/436329'])
A('MET436418', 'Jerusalem from the Mount of Olives', 'Travellers and camels rest in the foreground while the walled city spreads across the far hill.\nCharles-Théodore Frère made his name with scenes of North Africa and the Near East. Clear light and a vast blue sky give the panorama its calm breadth. Camels, tents and resting figures give life to the dry foreground.', [
    sp(0.282, 0.432, 0.05, 'Domed shrine', 'The dome stands out above the line of walls. It marks the holy city.'),
    sp(0.344, 0.793, 0.06, 'Standing travellers', 'Figures in long robes pause in conversation. Camels wait behind.'),
    sp(0.897, 0.658, 0.06, 'White tent', 'The peaked tent offers shade beside an olive tree. Dark awnings stretch beside it.'),
], ['Metropolitan Museum of Art: Jerusalem from the Mount of Olives', 'https://www.metmuseum.org/art/collection/search/436418'])
A('MET436569', 'The Choir of the Capuchin Church in Rome', 'Friars stand in wooden stalls as light from a single window fills a vaulted choir.\nFrançois Marius Granet painted this subject repeatedly after it won him wide fame. The strong contrast between the glowing window and the shadowed figures creates a solemn hush. Paintings on the walls rise toward the tall, shadowed vault.', [
    sp(0.501, 0.596, 0.06, 'Window', 'Its pale light is the source of the whole mood.'),
    sp(0.193, 0.817, 0.07, 'Friars', 'Rows of dark habits line the choir stalls. They stand in silent prayer.'),
    sp(0.726, 0.870, 0.05, 'Kneeling friar', 'One figure bows low near the right. The gesture suggests deep devotion.'),
], ['Metropolitan Museum of Art: The Choir of the Capuchin Church in Rome', 'https://www.metmuseum.org/art/collection/search/436569'])
A('MET436632', 'Moonrise', 'A low orange moon rises behind bare branches and reflects in a still pool.\nHenri-Joseph Harpignies, a follower of the Barbizon painters, was admired for his strong drawing of trees. Here the dusk reduces the land to deep, quiet silhouettes. Very little moves, and the picture invites patient, silent looking.', [
    sp(0.458, 0.453, 0.04, 'Rising moon', 'A small warm disc glows through the gloom. It is mirrored in the water.'),
    sp(0.549, 0.226, 0.07, 'Bare tree', 'Its dark branches spread against the dim sky. It seems almost black.'),
], ['Metropolitan Museum of Art: Moonrise', 'https://www.metmuseum.org/art/collection/search/436632'])
A('MET436641', 'Portrait of a Man', "A heavyset man with dark hair, a moustache and a wide white collar turns to face us.\nBartholomeus van der Helst became Amsterdam's most sought-after portrait painter. Within a painted oval, he models the face with frank, solid detail against plain darkness. The sober black costume was typical of prosperous Dutch citizens.", [
    sp(0.484, 0.323, 0.07, 'Direct face', 'Heavy lids and a firm mouth give a candid likeness.'),
    sp(0.408, 0.543, 0.08, 'White collar', 'The broad linen sets off the head against black. Its crisp edges frame the chin.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/436641'])
A('MET436724', 'Expectation', 'A young woman in a white cap sews a tiny garment by soft light.\nJozef Israëls, a leading painter of the Hague school, showed humble Dutch lives with tender sympathy. The title suggests that she is preparing clothes for a child yet to be born. The dark room around her makes the small task feel precious.', [
    sp(0.407, 0.207, 0.06, 'White cap', 'The pale cap frames her bent and thoughtful face. It glows against the gloom.'),
    sp(0.463, 0.47, 0.05, 'Needlework', 'Her hands work on a small piece of cloth. The task needs close care.'),
    sp(0.903, 0.344, 0.04, 'Potted plant', 'A slender plant stands on the little table. Its leaves reach upward.'),
], ['Metropolitan Museum of Art: Expectation', 'https://www.metmuseum.org/art/collection/search/436724'])
A('MET839044', 'Gudvangen', 'Thin waterfalls streak down steep brown cliffs beneath a bright cloudy sky.\nThomas Fearnley, a Norwegian pupil of Johan Christian Dahl, sketched this scene in western Norway. Painted on paper, it has the freshness and speed of work made outdoors. The rough rock is described with loose, energetic strokes of paint.', [
    sp(0.285, 0.236, 0.06, 'Tall waterfall', 'A white ribbon drops down the face of the cliff.'),
    sp(0.548, 0.686, 0.05, 'Second fall', 'Another slim cascade spills into the dark gorge. Its spray blurs the rocks.'),
], ['Metropolitan Museum of Art: Gudvangen', 'https://www.metmuseum.org/art/collection/search/839044'])
A('MET839045', 'The Net Mender', "A man smoking a pipe mends a net while an older woman works behind him.\nChristian Krohg was a leading Norwegian realist and painted this at the artists' colony of Skagen in Denmark. The clock, pictures and blue curtain give the small room a lived-in warmth. Both figures are absorbed, and the scene feels honest and unposed.", [
    sp(0.575, 0.316, 0.06, 'Pipe and fur cap', 'He bends over his task with the pipe in his mouth.'),
    sp(0.475, 0.511, 0.05, 'Working hands', 'Careful fingers knot the twine. The net spills across his lap in orange loops.'),
    sp(0.115, 0.057, 0.05, 'Wall clock', 'The clock marks the slow hours of the chore. It hangs beside a ship picture.'),
], ['Metropolitan Museum of Art: The Net Mender', 'https://www.metmuseum.org/art/collection/search/839045'])
A('MET436782', "Capriccio with St. Paul's and Old London Bridge", "Tall arches and columns frame a distant view of London across the Thames.\nAntonio Joli, an Italian painter of stage scenery and views, worked in England in the 1740s. He set the real dome of St. Paul's within an invented classical loggia. The pale river and sky contrast with the warm stone in front.", [
    sp(0.397, 0.649, 0.05, "St. Paul's", 'The great dome rises above the roofs of the city.'),
    sp(0.519, 0.854, 0.06, 'Strollers', 'Small figures chat by the balustrade. Some walk with little dogs.'),
    sp(0.275, 0.25, 0.07, 'Framing columns', 'Paired columns turn the view into a theatrical stage. They support high round arches.'),
], ["Metropolitan Museum of Art: Capriccio with St. Paul's and Old London Bridge", 'https://www.metmuseum.org/art/collection/search/436782'])
A('MET436784', 'Scene in a Courtyard', 'A woman and child stand with a greyhound while a maid scrubs beside an open door.\nLudolf de Jongh of Rotterdam painted sunny domestic courtyards close in spirit to Pieter de Hooch. Tiled paving, brickwork and blue sky are observed with cheerful clarity. A man leaning from a window adds a touch of curiosity.', [
    sp(0.263, 0.643, 0.08, 'Mistress and child', 'They pause together in the middle of the yard. The hound stands close beside.'),
    sp(0.530, 0.718, 0.06, 'Maid at work', 'Her red bodice stands out against the pale wall. A pot and dish sit near.'),
    sp(0.724, 0.307, 0.06, 'Climbing vine', 'A slender vine trails across the brick front. It reaches toward the windows.'),
], ['Metropolitan Museum of Art: Scene in a Courtyard', 'https://www.metmuseum.org/art/collection/search/436784'])
A('MET436816', 'The Lacemaker', 'A girl sits on the floor winding thread while a cat watches from beside her lace pillow.\nBernhard Keil, born in Denmark, studied with Rembrandt before settling in Italy. His broad handling and warm colour give this scene of humble work an intimate charm. The warm browns and blues pull the eye around the composition.', [
    sp(0.176, 0.246, 0.07, 'Absorbed face', 'Lowered eyes show how closely she attends to the thread.'),
    sp(0.654, 0.347, 0.08, 'Lace pillow', 'Rows of bobbins hang from the cushion on the chair.'),
    sp(0.888, 0.534, 0.06, 'Cat', 'The striped cat sits upright and waits. It seems to follow her work.'),
], ['Metropolitan Museum of Art: The Lacemaker', 'https://www.metmuseum.org/art/collection/search/436816'])
A('MET436827', 'Sunset on the Rhine', 'A rosy evening sky spreads over a castle, a river valley and tall trees.\nBarend Cornelis Koekkoek was the most celebrated Dutch Romantic landscape painter and settled in Cleves. Fine detail in bark and leaves meets a glowing, idealised distance. Flocks of birds add movement to the great, peaceful sky.', [
    sp(0.407, 0.692, 0.07, 'Castle', 'The old towers catch the last warm light. It rises above the trees.'),
    sp(0.407, 0.891, 0.05, 'Riders', 'Travellers and horses move along the path. They give scale to the land.'),
    sp(0.153, 0.333, 0.09, 'Great tree', 'Its dense crown frames the view on the left. It stands against the glowing sky.'),
], ['Metropolitan Museum of Art: Sunset on the Rhine', 'https://www.metmuseum.org/art/collection/search/436827'])
A('MET436830', 'A Panoramic Landscape with a Country Estate', 'A flat countryside stretches to a far horizon beneath towering white clouds.\nPhilips Koninck, who studied in Rotterdam and worked in Amsterdam, made such sweeping views his speciality. A winding sandy road and bands of sun and shadow lead the eye across the land. Tiny buildings and trees show just how vast the view is.', [
    sp(0.533, 0.805, 0.05, 'Winding road', 'The pale track curves from the foreground into the fields. It guides the eye far away.'),
    sp(0.373, 0.652, 0.04, 'River and estate', 'Water and buildings glint in the middle distance. Trees line its banks.'),
    sp(0.301, 0.267, 0.06, 'Towering clouds', 'Massed white forms take up much of the picture. Their shadows drift across the land.'),
], ['Metropolitan Museum of Art: A Panoramic Landscape with a Country Estate', 'https://www.metmuseum.org/art/collection/search/436830'])
A('MET436867', 'Peasant Girl with a White Headcloth', 'A young woman in a white headcloth and dark dress lowers her eyes.\nWilhelm Leibl, the leading German realist, lived among country people in Bavaria. He painted them without sentiment, building the face from direct, patient touches of colour. The close viewpoint makes the modest subject feel solemn and present.', [
    sp(0.344, 0.230, 0.09, 'White cloth', 'The bright kerchief is painted with broad, confident strokes. It takes up much of the canvas.'),
    sp(0.575, 0.418, 0.07, 'Lowered eyes', 'Her downward look gives the study a quiet inwardness. Her thoughts remain private.'),
], ['Metropolitan Museum of Art: Peasant Girl with a White Headcloth', 'https://www.metmuseum.org/art/collection/search/436867'])
A('MET436879', 'Auction Sale in Clinton Hall, New York, 1876', 'A crowd in coats and bonnets fills a saleroom hung with chandeliers.\nIgnacio de León y Escosura, a Spanish painter based in Paris, records a New York art and book auction with lively detail. Raised hands, a staircase and pillars organise the bustle. Faces turn in many directions, each with its own reaction.', [
    sp(0.380, 0.544, 0.05, 'Auctioneer', 'The sale is led from the desk before the curtains.'),
    sp(0.693, 0.677, 0.05, 'Woman in blue', 'Her pale blue dress draws the eye through the crowd.'),
    sp(0.884, 0.633, 0.09, 'Staircase', 'The wooden stairs climb away on the right. Some onlookers gather below it.'),
], ['Metropolitan Museum of Art: Auction Sale in Clinton Hall, New York, 1876', 'https://www.metmuseum.org/art/collection/search/436879'])
A('MET436880', 'The Organ Rehearsal', 'A woman in black sings from a church gallery while an organist plays behind her.\nHenry Lerolle gathered friends and family for this large scene; the composer Ernest Chausson is often identified among them. Pale light floods the nave and silhouettes the singer. The strong contrast of light and dark gives the moment great stillness.', [
    sp(0.508, 0.341, 0.06, 'Singer', 'She stands alone and upright against the bright church. Her score is held open.'),
    sp(0.244, 0.243, 0.06, 'Organist', 'He bends to the keyboard in the shadowed loft. His dark coat merges with shadow.'),
    sp(0.397, 0.881, 0.05, 'Scores', 'Sheets and books of music lie scattered on the floor.'),
], ['Metropolitan Museum of Art: The Organ Rehearsal', 'https://www.metmuseum.org/art/collection/search/436880'])
A('MET437460', 'A Canal in Venice', 'Sunlit palaces and a leafy garden line a quiet canal under a clear blue sky.\nMartín Rico, a Spanish painter, returned to Venice many times. Small, bright touches describe windows, gondolas and rippling reflections with sparkling precision. Laundry, shutters and several small figures suggest the daily life beside the water.', [
    sp(0.632, 0.380, 0.09, 'Palace front', 'Arched windows catch the strong southern light. Balconies project over the water.'),
    sp(0.632, 0.752, 0.05, 'Gondola', 'A dark boat glides across the water. Passengers sit beneath the sun.'),
    sp(0.201, 0.160, 0.09, 'Garden trees', 'Fresh leaves spill over the wall on the left. They soften the stone buildings.'),
], ['Metropolitan Museum of Art: A Canal in Venice', 'https://www.metmuseum.org/art/collection/search/437460'])

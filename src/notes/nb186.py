# Batch 186: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET435750', 'Beaulieu: The Bay of Fourmis', 'A sweep of blue water meets a wooded shore dotted with red-roofed villas below grey hills.\nBoudin, known for the cool skies of the Channel coast, travelled south late in life. The strong Mediterranean light brings brighter blues and greens to his palette, while quick small touches keep the scene fresh and airy.', [
    sp(0.302, 0.643, 0.08, 'Villas', 'White walls and red roofs gleam among the trees along the shore.'),
    sp(0.721, 0.840, 0.12, 'The bay', 'Deep blue water, broken by short strokes, fills the lower right.'),
], ['Metropolitan Museum of Art: Beaulieu: The Bay of Fourmis', 'https://www.metmuseum.org/art/collection/search/435750'])
A('MET435751', 'Village by a River', 'A row of houses and moored boats lines a still river beneath a sky heaped with grey clouds.\nBoudin was a master of changeable northern weather and an early mentor to Monet. The calm water mirrors walls, sails and trees, while the clouds take up most of the panel and set its mood.', [
    sp(0.089, 0.636, 0.07, 'Red sails', 'The rust-coloured sails of a moored boat stand out at the left.'),
    sp(0.495, 0.777, 0.1, 'Reflections', 'The houses reappear in broken strokes on the quiet surface of the river.'),
], ['Metropolitan Museum of Art: Village by a River', 'https://www.metmuseum.org/art/collection/search/435751'])
A('MET435837', 'Man in Prayer', 'An older man with thinning grey hair joins his hands in prayer against a black ground.\nThe panel is associated with the workshop of Rogier van der Weyden, the leading painter of Brussels. Precise modelling of the face and fingers makes the sitter strikingly present, and his gaze was probably directed toward a holy image.', [
    sp(0.456, 0.365, 0.09, 'Face', 'Lined skin, firm lips and clear eyes are painted with great exactness.'),
    sp(0.214, 0.877, 0.09, 'Praying hands', 'The long fingers meet in a calm gesture of devotion.'),
], ['Metropolitan Museum of Art: Man in Prayer', 'https://www.metmuseum.org/art/collection/search/435837'])
A('MET435880', 'Rocks at Fontainebleau', 'Great rounded boulders lie beneath a screen of thin pine trunks and dark foliage.\nCézanne painted the forest of Fontainebleau in the 1890s. Rocks and branches are built from interlocking patches of violet, grey and green, giving the enclosed scene a dense and somewhat brooding strength. The effect is close and intense.', [
    sp(0.604, 0.730, 0.12, 'Boulders', 'Heavy violet and grey stones crowd the lower part of the canvas.'),
    sp(0.362, 0.215, 0.1, 'Pine trunks', 'Slender trunks cross the foliage and let glimpses of sky through.'),
], ['Metropolitan Museum of Art: Rocks at Fontainebleau', 'https://www.metmuseum.org/art/collection/search/435880'])
A('MET435907', 'Sunrise', 'Herdsmen cross a shallow river at daybreak beneath tall trees and a glowing sky.\nClaude Lorrain worked in Rome and became the most celebrated painter of ideal landscape. Soft warm light spreads from the horizon over the valley, a distant hill town and the small figures, creating a sense of timeless calm.', [
    sp(0.495, 0.795, 0.08, 'Herdsmen', 'Small figures lead their animals through the water in the foreground.'),
    sp(0.622, 0.477, 0.07, 'Hill town', 'Pale buildings rise on a distant slope touched by the early light.'),
], ['Metropolitan Museum of Art: Sunrise', 'https://www.metmuseum.org/art/collection/search/435907'])
A('MET435975', 'A Lane through the Trees', 'A shady track runs under tall leaning trees toward a bright patch of water.\nCorot painted this late in life. A woman leading a child and another figure farther off give scale to the tunnel of foliage, while silvery greens and flickering leaves create a gentle, poetic mood. The evening hush is almost audible.', [
    sp(0.262, 0.866, 0.07, 'Woman and child', 'They walk hand in hand along the dark path in the foreground.'),
    sp(0.4, 0.72, 0.07, 'Bright opening', 'Pale water and sky glow at the end of the avenue of trunks.'),
], ['Metropolitan Museum of Art: A Lane through the Trees', 'https://www.metmuseum.org/art/collection/search/435975'])
A('MET435989', 'The Banks of the Seine at Conflans', 'Men work and rest in the deep shade of tall trees beside a red brick house near the river.\nCorot sets dark foliage against a pale glimpse of water and sky. The strong contrast, sandy path and small figures make an ordinary corner of the riverside feel quiet and inviting on a warm day.', [
    sp(0.316, 0.733, 0.08, 'Workers', 'Figures in white shirts sit and bend beside a fallen log.'),
    sp(0.921, 0.221, 0.09, 'Brick house', 'The warm red wall with its shutters closes the scene at the right.'),
], ['Metropolitan Museum of Art: The Banks of the Seine at Conflans', 'https://www.metmuseum.org/art/collection/search/435989'])
A('MET436008', 'Alphonse Promayet (1822–1872)', 'A bearded man in a grey coat stands half turned, with a violin held low at his side.\nPromayet was a musician and a childhood friend of Courbet, who painted him several times. The deep shadows and strong side light give the unassuming sitter a thoughtful, romantic air. It is an intimate portrait.', [
    sp(0.306, 0.186, 0.08, 'Face', 'Dark hair and a long reddish beard frame a watchful, sidelong glance.'),
    sp(0.306, 0.838, 0.08, 'Violin', 'The instrument at the bottom of the picture identifies his calling.'),
], ['Metropolitan Museum of Art: Alphonse Promayet (1822–1872)', 'https://www.metmuseum.org/art/collection/search/436008'])
A('MET436019', 'Portrait of a Man', 'A balding man with a dark beard and open white collar looks sharply over his shoulder.\nCourbet painted friends and acquaintances with vigorous realism. The head is lit strongly against a dark ground, and the signature in red at the lower left adds a small accent of colour. The effect is direct and alert.', [
    sp(0.506, 0.414, 0.1, 'Face', 'Bright light falls on the forehead and nose, leaving one side in shadow.'),
    sp(0.340, 0.822, 0.07, 'White collar', 'The broad turned-down collar forms a crisp shape against the dark coat.'),
], ['Metropolitan Museum of Art: Portrait of a Man', 'https://www.metmuseum.org/art/collection/search/436019'])
A('MET436020', 'River and Rocks', 'Sheer limestone cliffs rise above a dark pool in a narrow wooded gorge.\nCourbet knew such scenery from his native Franche-Comté and continued to paint it in his years of exile. He used thick paint and a knife to give the rock faces a rough, solid texture. The place feels remote and silent.', [
    sp(0.458, 0.274, 0.12, 'Cliffs', 'Pale ridged stone towers over the trees at the centre of the view.'),
    sp(0.254, 0.834, 0.1, 'Still pool', 'The smooth dark water reflects the rocks and overhanging leaves.'),
], ['Metropolitan Museum of Art: River and Rocks', 'https://www.metmuseum.org/art/collection/search/436020'])
A('MET436021', 'The Sea', 'Lines of breaking waves roll toward a rocky shore under an immense bank of dark cloud.\nCourbet painted many seascapes on the Normandy coast. By dividing the canvas into shore, water and sky, with no figures at all, he conveys the weight and force of the weather. The mood is stark and powerful.', [
    sp(0.509, 0.212, 0.14, 'Storm clouds', 'Heavy grey masses press down beneath a strip of clear blue.'),
    sp(0.489, 0.868, 0.09, 'Rocks and surf', 'Dark stones break the white foam along the edge of the beach.'),
], ['Metropolitan Museum of Art: The Sea', 'https://www.metmuseum.org/art/collection/search/436021'])
A('MET436081', 'Landscape on a River', 'A wide bend of river runs past green banks and distant trees under a sky of small clouds.\nDaubigny studied rivers closely, often from his floating studio. The long horizontal format and calm water give the view a feeling of space, painted with a direct freshness that Impressionists admired. It is a quiet view.', [
    sp(0.193, 0.562, 0.09, 'Poplars', 'A dark clump of trees marks the far bank at the left.'),
    sp(0.278, 0.825, 0.09, 'River bend', 'The pale water curves gently away into the distance.It widens nearby.'),
], ['Metropolitan Museum of Art: Landscape on a River', 'https://www.metmuseum.org/art/collection/search/436081'])
A('MET436084', 'Boats on the Seacoast at Etaples', 'Fishing boats lie stranded on pale sand at low tide beneath a broad blue sky.\nDaubigny painted this on the northern French coast. Dark hulls and slanting masts stand out crisply against the light, while baskets on the beach hint at the daily work of the fishing people. The air seems bright and clear.', [
    sp(0.651, 0.572, 0.1, 'Beached boat', 'The largest vessel leans on the sand with its masts and rigging raised.'),
    sp(0.132, 0.884, 0.05, 'Baskets', 'Two round baskets sit on the sand near the lower left corner.'),
], ['Metropolitan Museum of Art: Boats on the Seacoast at Etaples', 'https://www.metmuseum.org/art/collection/search/436084'])
A('MET436086', 'The Seine: Morning', 'Mist and rosy light spread over a broad river, with a village church on the far hill.\nDaubigny loved the changing light of early day. Young trees on the left, water birds and grazing cattle are touched in lightly, so that the calm glow of sky and water fills the whole picture.', [
    sp(0.426, 0.513, 0.06, 'Church', 'A small tower and roofs rise on the wooded hill in the distance.'),
    sp(0.144, 0.310, 0.1, 'Young trees', "Slender trees with light foliage stand at the water's edge."),
], ['Metropolitan Museum of Art: The Seine: Morning', 'https://www.metmuseum.org/art/collection/search/436086'])
A('MET436089', 'The Hamlet of Optevoz', 'Stone cottages and dark trees stand beside a still stream under a pale evening sky.\nDaubigny often visited Optevoz, a village in eastern France favoured by painters. The strong shapes of roofs and foliage, repeated in the water, give this humble place a quiet gravity. The evening feels very still and quiet.', [
    sp(0.376, 0.541, 0.09, 'Cottage', 'A pale gabled house with a chimney forms the centre of the hamlet.'),
    sp(0.732, 0.902, 0.09, 'Stream', 'The glassy water carries reflections of sky and buildings toward the viewer.'),
], ['Metropolitan Museum of Art: The Hamlet of Optevoz', 'https://www.metmuseum.org/art/collection/search/436089'])
A('MET436090', 'Landscape with a Sunlit Stream', 'Tall slender trees rise around a small stream, with a cottage glimpsed through the leaves.\nDaubigny uses fine, broken touches to suggest sunlight filtering through foliage. The upright format leads the eye from the reflecting water, past a path, to the house and a small figure. The whole scene feels sheltered and green.', [
    sp(0.628, 0.654, 0.06, 'Figure by the house', 'A person in dark clothing stands near the cottage beyond the trees.'),
    sp(0.598, 0.935, 0.08, 'Stream', 'The water catches pieces of sky among the reeds and grasses.'),
], ['Metropolitan Museum of Art: Landscape with a Sunlit Stream', 'https://www.metmuseum.org/art/collection/search/436090'])
A('MET436149', 'Madame Théodore Gobillard (Yves Morisot, 1838–1893)', 'A woman in a black dress sits sideways on a pale sofa, gazing toward the left of the room.\nYves Gobillard was a sister of the painter Berthe Morisot. Degas left the canvas partly unfinished, with drawing visible through thin paint, while a doorway and framed picture structure the background.', [
    sp(0.481, 0.297, 0.08, 'Profile', 'Her fair hair and quiet profile are the most carefully worked part.'),
    sp(0.319, 0.164, 0.08, 'Doorway', 'An open door gives a bright glimpse of green beyond the room.'),
], ['Metropolitan Museum of Art: Madame Théodore Gobillard (Yves Morisot, 1838–1893)', 'https://www.metmuseum.org/art/collection/search/436149'])
A('MET436152', 'Portrait of a Woman in Gray', 'A young woman in a pale grey dress and black scarf leans forward with a slight smile.\nThe sitter has not been identified. Degas captures a casual, momentary pose, setting the cool dress and sweeping black ribbons against a warm, speckled wall and red upholstery. The result feels fresh and surprisingly modern.', [
    sp(0.584, 0.25, 0.08, 'Smile', 'A lively glance and curving lips give the portrait its immediacy.'),
    sp(0.671, 0.543, 0.1, 'Black scarf', 'The long dark ribbon cuts boldly across the pale bodice.'),
], ['Metropolitan Museum of Art: Portrait of a Woman in Gray', 'https://www.metmuseum.org/art/collection/search/436152'])
A('MET436168', 'Two Men', 'Two bearded men in dark clothes stand side by side in a room with a framed picture behind.\nDegas sketched this freely in thinned paint. The men, whose identities are uncertain, seem deep in their own thoughts, and the unfinished surface lets the warm support show through. The mood is quiet and serious.', [
    sp(0.219, 0.153, 0.08, 'Left figure', 'His tilted head and beard are picked out with a few quick strokes.'),
    sp(0.734, 0.175, 0.08, 'Right figure', 'He stands before the pale frame, which sets off his head.'),
], ['Metropolitan Museum of Art: Two Men', 'https://www.metmuseum.org/art/collection/search/436168'])
A('MET436192', 'Autumn: The Woodland Pond', 'Young trees with rusty leaves stand around a sandy clearing and pond under a clouded sky.\nDiaz was one of the painters of the Barbizon group who worked in the forest of Fontainebleau. A tiny figure on the path gives scale to the glowing colours of the season. The air feels cool.', [
    sp(0.484, 0.72, 0.06, 'Lone figure', 'A small person walks along the pale path through the clearing.'),
    sp(0.58, 0.493, 0.1, 'Autumn crowns', 'Orange and gold foliage rises against the grey and blue sky.'),
], ['Metropolitan Museum of Art: Autumn: The Woodland Pond', 'https://www.metmuseum.org/art/collection/search/436192'])
A('MET436193', 'The Edge of the Woods', 'A bare dead tree stands beside dense autumn woods and a rocky heath beneath stormy clouds.\nDiaz de la Peña loved the wild corners of Fontainebleau. Thick, rich paint builds up leaves, stones and grasses, and patches of light break through the dark sky onto the ground. A storm seems close at hand.', [
    sp(0.342, 0.374, 0.09, 'Dead tree', 'Its pale trunk and broken limbs rise sharply against the clouds.'),
    sp(0.280, 0.801, 0.1, 'Rocky ground', 'Scattered grey boulders lie among heather and dry grass.They catch the light.'),
], ['Metropolitan Museum of Art: The Edge of the Woods', 'https://www.metmuseum.org/art/collection/search/436193'])
A('MET436195', 'A Vista through Trees: Fontainebleau', 'A great oak frames a path that leads into a sunlit opening of the forest.\nDiaz painted the woods of Fontainebleau for decades. Flecks of bright colour sparkle among deep greens and browns, drawing the eye from the shadowed foreground into the distance. The forest seems to invite a long and leisurely walk.', [
    sp(0.305, 0.387, 0.12, 'Great oak', 'The dark twisting tree spreads its branches across the left side.'),
    sp(0.549, 0.608, 0.08, 'Sunlit path', 'A pale track opens a view far back between the trunks.'),
], ['Metropolitan Museum of Art: A Vista through Trees: Fontainebleau', 'https://www.metmuseum.org/art/collection/search/436195'])
A('MET436196', 'The Forest of Fontainebleau', 'A shadowy forest glade with a pool opens beneath a patch of blue sky.\nDiaz painted this near the end of his career. A small figure sits among the undergrowth, almost hidden, while light catches the pale trunks of birches beyond the water. The deep silence of the wood can almost be felt.', [
    sp(0.386, 0.679, 0.06, 'Seated figure', 'A small dark shape rests beside the trees near the pool.'),
    sp(0.549, 0.282, 0.09, 'Patch of sky', 'A bright blue opening lightens the dense canopy of leaves.'),
], ['Metropolitan Museum of Art: The Forest of Fontainebleau', 'https://www.metmuseum.org/art/collection/search/436196'])
A('MET436255', 'Portrait of a Woman, Called the Marchesa Durazzo', 'A woman in black with a lace ruff sits before a sweeping red curtain.\nVan Dyck made a series of grand portraits of the noble families of Genoa. The long figure, delicate hands and rich curtain lend the sitter great dignity, though her identity is not certain. The effect is very stately.', [
    sp(0.466, 0.260, 0.08, 'Face', 'Her calm expression and pale skin stand out against the red cloth.'),
    sp(0.539, 0.783, 0.08, 'Hand', 'Long slender fingers rest lightly over the arm of the chair.'),
], ['Metropolitan Museum of Art: Portrait of a Woman, Called the Marchesa Durazzo', 'https://www.metmuseum.org/art/collection/search/436255'])
A('MET436263', 'A Man Mounting a Horse', 'A man swings up beside a prancing horse, sketched in brown tones on a bare panel.\nThis oil sketch is attributed to Van Dyck. Quick fluid lines and touches of white capture the movement of rider and animal, the kind of study that could serve for a larger composition. It has great energy.', [
    sp(0.313, 0.177, 0.09, "Horse's head", 'The flowing mane and arched neck are drawn with lively strokes.'),
    sp(0.735, 0.323, 0.08, 'Rider', 'His raised foot and turned body show the effort of mounting.'),
], ['Metropolitan Museum of Art: A Man Mounting a Horse', 'https://www.metmuseum.org/art/collection/search/436263'])
A('MET436293', 'Still Life with Flowers and Fruit', "A basket of fruit, a vase of lilac and white blossom and a cut pear rest on a wooden table.\nFantin-Latour arranges each object with great clarity against a cool grey wall. The knife laid across the edge brings the composition toward the viewer's own space. The effect is calm and exact.", [
    sp(0.615, 0.207, 0.1, 'Blossoms', 'Sprays of white and mauve flowers rise from a dark glass vase.'),
    sp(0.175, 0.728, 0.05, 'Knife', 'Its handle juts beyond the edge of the polished table.'),
], ['Metropolitan Museum of Art: Still Life with Flowers and Fruit', 'https://www.metmuseum.org/art/collection/search/436293'])
A('MET436294', 'Still Life with Pansies', 'Pots and a basket of pansies sit on a wooden ledge beside a few apples.\nFantin-Latour often painted flowers growing in their pots. The velvety purple, yellow and white faces of the blooms stand out brightly against a plain dark background. The result is cheerful, direct and full of life and colour.', [
    sp(0.559, 0.464, 0.09, 'Pansies', 'Each flower is given its own markings and a soft, velvety surface.'),
    sp(0.854, 0.758, 0.07, 'Apples', 'A small cluster of yellow and red fruit balances the pots.'),
], ['Metropolitan Museum of Art: Still Life with Pansies', 'https://www.metmuseum.org/art/collection/search/436294'])
A('MET436434', 'Lieutenant Colonel Paul Pechell (1724–1800)', "An officer in a scarlet coat with gold epaulettes tucks one hand into his waistcoat.\nGainsborough painted many soldiers and gentlemen. The bright uniform and powdered hair stand out from a plain dark ground, and an inscription at the top later recorded the sitter's name. The portrait is frank and dignified.", [
    sp(0.485, 0.355, 0.08, 'Face', 'A shrewd, steady look and ruddy cheeks give him a vivid presence.'),
    sp(0.722, 0.626, 0.07, 'Epaulette', 'Gold fringe on the shoulder marks his military rank.It gleams brightly.'),
], ['Metropolitan Museum of Art: Lieutenant Colonel Paul Pechell (1724–1800)', 'https://www.metmuseum.org/art/collection/search/436434'])
A('MET436439', 'Portrait of a Young Woman, Called Miss Sparrow', "A young woman with high powdered hair and an ermine-trimmed gown looks aside within a painted oval.\nGainsborough's light, delicate brushwork gives silk, fur and pearls a soft shimmer. The sitter's name is traditional, and her composed air is typical of fashionable portraits of the 1770s. The portrait is graceful and calm.", [
    sp(0.478, 0.323, 0.09, 'Face', 'Her sidelong gaze and faint smile suggest quiet self-possession.Her skin is pale.'),
    sp(0.591, 0.741, 0.06, 'Brooch', 'A jewelled ornament with a red stone is pinned to her bodice.'),
], ['Metropolitan Museum of Art: Portrait of a Young Woman, Called Miss Sparrow', 'https://www.metmuseum.org/art/collection/search/436439'])
A('MET436451', 'Tahitian Landscape', 'Two figures walk past a grazing horse beneath blue mountains and a swirling sky.\nGauguin painted this during his first stay in Tahiti. Bands of red, green and violet flatten the land into bold shapes, presenting the island as a calm and richly coloured world. The mood is peaceful and dreamlike.', [
    sp(0.282, 0.647, 0.08, 'Walkers', 'Two people in long garments pause side by side on the path.'),
    sp(0.614, 0.678, 0.07, 'Grazing horse', 'A brown horse lowers its head on the bright green grass.'),
], ['Metropolitan Museum of Art: Tahitian Landscape', 'https://www.metmuseum.org/art/collection/search/436451'])
A('MET436543', 'Josefa de Castilla Portugal y van Asbrock de Garcini (1775–about 1850)', 'A woman with very long fair hair sits in a white high-waisted gown against a black ground.\nGoya painted her and her husband as a pair in 1804. The loose hair, soft white muslin and closed fan are rendered with free strokes, and the direct light makes her glow in the dark.', [
    sp(0.501, 0.318, 0.08, 'Face', 'Flushed cheeks and a calm gaze are framed by golden hair.'),
    sp(0.431, 0.689, 0.07, 'Fan', 'She holds the small gilded fan lightly in both hands.'),
], ['Metropolitan Museum of Art: Josefa de Castilla Portugal y van Asbrock de Garcini (1775–about 1850)', 'https://www.metmuseum.org/art/collection/search/436543'])
A('MET436577', 'Saint Andrew', 'The apostle, wrapped in a green cloak, stands beside the tall X-shaped cross of his martyrdom.\nProduced in the workshop of El Greco, the picture shows his elongated figures and flickering light. A turbulent blue sky heightens the sense of spiritual intensity around the saint. The mood is solemn and intense.', [
    sp(0.400, 0.144, 0.07, 'Face', 'The white-bearded saint turns his head toward the cross.His look is grave.'),
    sp(0.671, 0.491, 0.07, 'The cross', 'His hand grasps the wooden beams on which he was to die.'),
], ['Metropolitan Museum of Art: Saint Andrew', 'https://www.metmuseum.org/art/collection/search/436577'])
A('MET436597', 'Piazza San Marco', 'The great square of Venice stretches toward the basilica and its tall bell tower.\nGuardi fills the pavement with small, flickering figures in cloaks and bright coats. Long arcades on either side lead the eye inward, under a wide sky that makes the space feel airy. The square seems full of chatter.', [
    sp(0.478, 0.561, 0.08, 'Bell tower', 'The slender brick campanile rises high above the surrounding roofs.'),
    sp(0.35, 0.726, 0.07, 'Basilica', "The domes and arches of Saint Mark's close the far end of the square."),
], ['Metropolitan Museum of Art: Piazza San Marco', 'https://www.metmuseum.org/art/collection/search/436597'])
A('MET436599', 'The Grand Canal above the Rialto', 'Palaces and market buildings line the canal as it curves toward the arch of the Rialto Bridge.\nGuardi frames the view with a tall house at the left. Delicate touches and pale, moist light give his Venice a more atmospheric and fleeting character than earlier view painters. The scene is busy yet calm.', [
    sp(0.386, 0.74, 0.08, 'Rialto Bridge', 'The single stone arch spans the water in the middle distance.'),
    sp(0.081, 0.354, 0.09, 'Shuttered house', 'A tall pink building with open shutters fills the left edge.'),
], ['Metropolitan Museum of Art: The Grand Canal above the Rialto', 'https://www.metmuseum.org/art/collection/search/436599'])
A('MET436600', 'Venice: The Dogana and Santa Maria della Salute', 'Gondolas glide across the water before the customs house and the domed church of the Salute.\nThis view comes from the workshop of Guardi. Warm golden tones and lively dabs of paint suggest sparkling light on the lagoon, a popular subject with visitors to Venice. The view has a festive, glowing air.', [
    sp(0.702, 0.417, 0.08, 'Great dome', 'The church of the Salute rises above the neighbouring roofs.'),
    sp(0.285, 0.562, 0.08, 'Customs house', 'A low building with a small tower marks the point of the canal.'),
], ['Metropolitan Museum of Art: Venice: The Dogana and Santa Maria della Salute', 'https://www.metmuseum.org/art/collection/search/436600'])
A('MET436601', 'Venice: The Rialto', 'The Rialto Bridge arches over a crowded canal between tall, weathered houses.\nMade in the workshop of Guardi, this view is painted with quick, nervous strokes. Boats, sails and tiny figures make the waterway busy, while soft warm light binds the whole scene together. The city seems alive with movement and noise.', [
    sp(0.478, 0.595, 0.08, 'The bridge', 'Its broad arch carries a double row of shops across the canal.'),
    sp(0.091, 0.757, 0.08, 'Moored boats', 'Sails and masts cluster along the quay at the left.'),
], ['Metropolitan Museum of Art: Venice: The Rialto', 'https://www.metmuseum.org/art/collection/search/436601'])
A('MET436636', 'Still Life with a Glass and Oysters', 'A large green glass wound with lemon peel stands among oysters and grapes on a velvet cloth.\nDe Heem was a master of still life in the Netherlands. The reflections on glass, the wet shellfish and the dewy fruit show remarkable skill in imitating different textures. It is a small feast for the eyes.', [
    sp(0.492, 0.219, 0.09, 'Lemon peel', 'The curling yellow spiral hangs over the rim of the glass.'),
    sp(0.26, 0.616, 0.09, 'Oysters', 'Opened shells glisten on the table at the lower left.'),
], ['Metropolitan Museum of Art: Still Life with a Glass and Oysters', 'https://www.metmuseum.org/art/collection/search/436636'])
A('MET436668', 'Portrait of a Man (Sir Ralph Sadler?)', 'A bearded man in a black cap is shown in a round panel against deep green.\nPainted in the workshop of Holbein, it bears the date 1535 in gold letters. The sitter may be the royal servant Ralph Sadler, and his steady gaze and dark coat convey quiet authority. It is a handsome likeness.', [
    sp(0.5, 0.261, 0.08, 'Face', 'A neat reddish beard frames his direct and serious look.'),
    sp(0.316, 0.835, 0.07, 'Gloves', 'His hand holds a pair of gloves near the lower edge.'),
], ['Metropolitan Museum of Art: Portrait of a Man (Sir Ralph Sadler?)', 'https://www.metmuseum.org/art/collection/search/436668'])
A('MET436670', 'Edward VI (1537–1553), When Duke of Cornwall', 'A young prince is shown in profile in a plumed cap and ermine against brilliant blue.\nFrom the workshop of Holbein, this round portrait shows the son of Henry VIII at about six. The gold lettering notes his age, and the profile recalls coins and medals. The effect is formal and precious.', [
    sp(0.616, 0.157, 0.09, 'White plume', 'The soft ostrich feather curls over the jewelled black cap.'),
    sp(0.616, 0.71, 0.08, 'Ermine', 'The spotted white fur is a sign of royal rank.'),
], ['Metropolitan Museum of Art: Edward VI (1537–1553), When Duke of Cornwall', 'https://www.metmuseum.org/art/collection/search/436670'])
A('MET436785', 'Honfleur', 'Sailing ships rest on the shining water of a Normandy harbour beneath a pale evening sky.\nJongkind painted Honfleur in the 1860s, working alongside younger artists including Monet. His broken strokes catch the flicker of light on water and influenced the early development of Impressionism. The harbour feels peaceful and wide open.', [
    sp(0.233, 0.376, 0.09, 'Tall ship', 'The masts and rigging of a moored vessel dominate the left side.'),
    sp(0.559, 0.712, 0.1, 'Shimmering water', 'Short strokes of cream and grey reflect the sky.The harbour is calm.'),
], ['Metropolitan Museum of Art: Honfleur', 'https://www.metmuseum.org/art/collection/search/436785'])
A('MET436873', 'Sir Henry Capel (1638–1696)', 'A young man in shining grey silk rests his hand on a marble bust.\nLely was the leading portrait painter at the English court after the Restoration. The flowing hair, loose drapery and classical sculpture present the sitter as a man of taste and learning. The portrait is polished and stylish.', [
    sp(0.564, 0.283, 0.08, 'Face', 'Long curls frame a confident sidelong look.His lips are slightly parted and full.'),
    sp(0.171, 0.551, 0.08, 'Marble bust', 'The carved head of a woman sits beneath his outstretched fingers.'),
], ['Metropolitan Museum of Art: Sir Henry Capel (1638–1696)', 'https://www.metmuseum.org/art/collection/search/436873'])
A('MET436874', 'Barbara Villiers (1640–1709), Duchess of Cleveland', "A lady in gleaming satin and a sweeping blue cloak sits enthroned before a red curtain.\nThe sitter was a famous favourite of Charles II. This full-length from Lely's workshop uses rich fabric and a raised seat to give her an air of near royal magnificence. The effect is rich and theatrical.", [
    sp(0.564, 0.157, 0.07, 'Face', 'Dark curls and heavy-lidded eyes follow the fashion of the court.'),
    sp(0.735, 0.48, 0.09, 'Blue drapery', 'Broad folds of silk spill from her shoulder across the seat.'),
], ['Metropolitan Museum of Art: Barbara Villiers (1640–1709), Duchess of Cleveland', 'https://www.metmuseum.org/art/collection/search/436874'])
A('MET436930', 'Ingena Rotterdam (died 1704), Betrothed of Admiral Jacob Binkes', "A young woman in white with a purple wrap looks out from a painted oval.\nMaes became a fashionable portraitist in Amsterdam. This picture was made as a companion to that of the sitter's betrothed, and her pearls, curls and graceful hand show the elegant style then in favour. It is graceful.", [
    sp(0.526, 0.305, 0.06, 'Face', 'Fair curls frame a pale face with a composed expression.'),
    sp(0.448, 0.743, 0.06, 'Hand', 'She lays her fingers gently across the folds of the wrap.'),
], ['Metropolitan Museum of Art: Ingena Rotterdam (died 1704), Betrothed of Admiral Jacob Binkes', 'https://www.metmuseum.org/art/collection/search/436930'])
A('MET436931', 'Admiral Jacob Binkes (born about 1640, died 1677)', 'A young naval commander in armour, with long curling hair, rests a hand on his baton.\nBinkes was a Dutch officer who fought in the wars of his time. Maes sets the polished steel and pale face against darkness, presenting him with calm confidence and dignity. The portrait is proud and formal.', [
    sp(0.519, 0.311, 0.07, 'Face', 'His direct look and flowing hair follow the fashion of the age.'),
    sp(0.489, 0.855, 0.08, 'Armour', 'Highlights flash from the dark breastplate and arm pieces.They look hard and cold.'),
], ['Metropolitan Museum of Art: Admiral Jacob Binkes (born about 1640, died 1677)', 'https://www.metmuseum.org/art/collection/search/436931'])
A('MET436946', 'The Brioche', 'A golden brioche crowned with a white rose sits among peaches and plums on a white napkin.\nManet admired the still lifes of Chardin, who painted a similar subject. Bold strokes and strong contrasts against a black background make the bread, fruit and linen vivid. The result is rich and appetising.', [
    sp(0.508, 0.514, 0.08, 'Brioche', 'The glossy crust is built up with warm, thick paint.'),
    sp(0.588, 0.244, 0.06, 'White rose', 'A single bloom stands in the top of the loaf.'),
], ['Metropolitan Museum of Art: The Brioche', 'https://www.metmuseum.org/art/collection/search/436946'])
A('MET436954', 'George Moore (1852–1933) at the Café', 'A man in a round hat rests his head on his hand at a café table, sketched in a few dark lines.\nMoore was a young Irish writer living in Paris. Manet caught his dreamy pose with rapid strokes on a largely bare canvas, giving the unfinished image great spontaneity.', [
    sp(0.341, 0.282, 0.09, 'Head and hat', 'A few blue and ochre strokes suggest the hat, beard and distant gaze.'),
    sp(0.824, 0.610, 0.07, 'Glass', 'A tall glass is noted with only a handful of lines.'),
], ['Metropolitan Museum of Art: George Moore (1852–1933) at the Café', 'https://www.metmuseum.org/art/collection/search/436954'])
A('MET436961', 'Peonies', 'Full pink and white peonies spill from a pale vase, with one bloom lying on the table below.\nManet was fond of peonies and grew them. Broad, confident brushwork conveys the weight of the heavy flower heads against a grey wall and dark wood. Their soft beauty will soon fade.', [
    sp(0.544, 0.274, 0.1, 'Blooms', 'Loose strokes of rose and white form the crowded heads.'),
    sp(0.451, 0.855, 0.06, 'Fallen flower', 'A white peony rests on the table beside the vase.'),
], ['Metropolitan Museum of Art: Peonies', 'https://www.metmuseum.org/art/collection/search/436961'])
A('MET437055', 'Portrait of an Old Man', 'An elderly man with cropped grey hair rests his hand at the edge of a small panel.\nMemling was the foremost painter of Bruges. He records the creases, mouth and clear eyes with gentle precision, setting the head against a dark ground so that it seems close and alive. His gaze is calm.', [
    sp(0.539, 0.344, 0.1, 'Face', 'Deep lines and a firm mouth are described with quiet honesty.'),
    sp(0.624, 0.929, 0.07, 'Hand', 'His fingers appear to rest on the frame at the bottom edge.'),
], ['Metropolitan Museum of Art: Portrait of an Old Man', 'https://www.metmuseum.org/art/collection/search/437055'])
A('MET437094', 'Autumn Landscape with a Flock of Turkeys', 'A cloaked keeper watches turkeys on a ridge beside a bare tree and a cart piled with brushwood.\nMillet painted the plain near Barbizon in the changing seasons. The wide cloudy sky and dark silhouettes give a humble farm task a calm and lasting dignity. The day seems cold and very quiet.', [
    sp(0.187, 0.474, 0.08, 'Turkey keeper', 'A figure in a long hooded cloak stands with a staff.'),
    sp(0.565, 0.274, 0.12, 'Bare tree', 'Its spreading twigs form a delicate pattern against the clouds.'),
], ['Metropolitan Museum of Art: Autumn Landscape with a Flock of Turkeys', 'https://www.metmuseum.org/art/collection/search/437094'])
A('MET437096', 'Garden Scene', 'A man kneels at work in a cottage garden while a woman and child tend the beds behind.\nMillet painted this small view while visiting his native Normandy, where the sea can be glimpsed beyond the roofs. Earthy colour and quiet postures convey the rhythm of family labour. The mood is calm and busy.', [
    sp(0.719, 0.567, 0.09, 'Kneeling man', 'He bends in a blue jacket and dark hat over the soil.'),
    sp(0.357, 0.570, 0.07, 'Woman', 'She works among the plants in a white cap and apron.'),
], ['Metropolitan Museum of Art: Garden Scene', 'https://www.metmuseum.org/art/collection/search/437096'])
A('MET437173', 'Don Andrés de Andrade y la Cal', 'A man in black stands full length with one hand on the head of a large dog.\nMurillo, the leading painter of Seville, gives this portrait a simple grandeur. The dark costume, pale stone pillar with its coat of arms and loyal animal speak of status and character. The effect is grand.', [
    sp(0.547, 0.150, 0.07, 'Face', 'Long dark hair frames a serious, direct expression.He meets the eye calmly.'),
    sp(0.236, 0.569, 0.08, 'Dog', "The white and brown dog looks up beneath its master's hand."),
], ['Metropolitan Museum of Art: Don Andrés de Andrade y la Cal', 'https://www.metmuseum.org/art/collection/search/437173'])
A('MET437174', 'A Knight of Alcántara or Calatrava', "A long-haired man in black stands full length, holding a hat and gloves against a plain wall.\nThe cross on his clothing suggests membership of a Spanish military order. Murillo's restraint, with touches of white at sleeves and collar, gives the figure an austere elegance. The effect is grave and very dignified.", [
    sp(0.501, 0.140, 0.06, 'Face', 'A thin moustache and level gaze convey reserve and pride.'),
    sp(0.651, 0.550, 0.06, 'Gloves and paper', 'Pale accents in his hand break the expanse of black.'),
], ['Metropolitan Museum of Art: A Knight of Alcántara or Calatrava', 'https://www.metmuseum.org/art/collection/search/437174'])
A('MET437185', 'Marie Françoise de La Cropte de St. Abre, Marquise d’Argence (born 1714)', "A lady in silver satin with a huge grey bow looks out, flowers pinned in her powdered hair.\nNattier was a favourite portrait painter at the French court. His smooth finish and cool harmonies of grey and blue show off both the costly fabric and the sitter's fresh complexion. The effect is refined.", [
    sp(0.497, 0.282, 0.09, 'Face', 'Rosy cheeks and a slight smile are painted with porcelain smoothness.'),
    sp(0.476, 0.637, 0.11, 'Satin bow', 'The broad knotted ribbon dominates the lower half of the portrait.'),
], ['Metropolitan Museum of Art: Marie Françoise de La Cropte de St. Abre, Marquise d’Argence (born 1714)', 'https://www.metmuseum.org/art/collection/search/437185'])
A('MET437304', 'Two Young Peasant Women', 'Two young women pause to talk in a sunlit field, one seated and one leaning on a stick.\nPissarro painted rural workers at rest in his later years. Small touches of pure colour, learned from his experiments with Pointillism, make the air shimmer around the calm figures. Their talk seems unhurried.', [
    sp(0.648, 0.296, 0.09, 'Red headscarf', 'The bright kerchief frames the thoughtful face of the standing woman.'),
    sp(0.151, 0.656, 0.09, 'Seated woman', 'She rests her chin on her hand as she listens.'),
], ['Metropolitan Museum of Art: Two Young Peasant Women', 'https://www.metmuseum.org/art/collection/search/437304'])
A('MET437305', 'A Washerwoman at Eragny', 'A woman washes linen in a wooden tub in a garden bright with flowers.\nPissarro lived at Eragny from 1884 and often painted the work of the household. Dense dabs of pink, green and lilac weave the figure into the sunlit growth around her. The air is full of colour and summer light.', [
    sp(0.423, 0.309, 0.07, 'Washerwoman', 'She bends over her task in a pink headscarf and apron.'),
    sp(0.321, 0.625, 0.08, 'Washtub', 'The wooden tub stands on a bench with cloth spilling over.'),
], ['Metropolitan Museum of Art: A Washerwoman at Eragny', 'https://www.metmuseum.org/art/collection/search/437305'])
A('MET437307', 'Poplars, Eragny', 'Tall poplars rise above a fenced meadow under a light blue sky.\nPissarro painted this view near his house at Eragny. The upright trunks and crowns give structure, while countless small strokes of green and yellow convey warm summer light. The meadow seems warm, quiet and alive with the hum of a summer afternoon.', [
    sp(0.539, 0.186, 0.11, 'Tallest poplar', 'Its narrow crown reaches far up into the clouds.It leads the eye upward.'),
    sp(0.348, 0.721, 0.04, 'Small figure', 'A person stands by the fence, barely visible among the greens.'),
], ['Metropolitan Museum of Art: Poplars, Eragny', 'https://www.metmuseum.org/art/collection/search/437307'])
A('MET437317', 'Still Life with Apples and Pitcher', 'A painted blue pitcher, a plate of apples, a knife and a glass of wine stand on a white cloth.\nPissarro was chiefly a landscape painter, so his still lifes are fairly rare. The solid forms and patterned wallpaper show a quiet care that influenced Cézanne. The effect is homely and calm.', [
    sp(0.406, 0.363, 0.09, 'Pitcher', 'The flowered ceramic jug is the tallest object in the group.'),
    sp(0.550, 0.773, 0.09, 'Apples', 'Red and yellow fruit are heaped on a shallow plate.'),
], ['Metropolitan Museum of Art: Still Life with Apples and Pitcher', 'https://www.metmuseum.org/art/collection/search/437317'])
A('MET437358', 'Janet Law', 'A woman with grey curls and a simple white dress sits against an evening landscape.\nRaeburn painted directly and boldly, without preliminary drawing. Broad strokes describe the soft muslin, while warm light on the face makes the sitter seem cheerful and approachable. The effect is fresh, warm and very natural, as though she had just sat down.', [
    sp(0.454, 0.313, 0.09, 'Face', 'Bright eyes and pink cheeks give her a lively expression.'),
    sp(0.527, 0.689, 0.1, 'White dress', 'Free, sweeping paint suggests the folds of light fabric.A sash marks the waist.'),
], ['Metropolitan Museum of Art: Janet Law', 'https://www.metmuseum.org/art/collection/search/437358'])
A('MET437359', 'John Gray (1731–1811) of Newholm', 'An elderly gentleman in a brown coat and pale waistcoat sits squarely facing the viewer.\nRaeburn portrayed many members of Scottish society. The strong lighting and broad handling give the sitter a weighty physical presence and a frank, good-humoured air. He seems a solid and contented man, at ease with himself and with the world.', [
    sp(0.608, 0.23, 0.08, 'Face', 'White hair and ruddy features are modelled with vigorous strokes.'),
    sp(0.672, 0.72, 0.07, 'Snuffbox', 'His hand holds a small object in his lap.It is small and dark.'),
], ['Metropolitan Museum of Art: John Gray (1731–1811) of Newholm', 'https://www.metmuseum.org/art/collection/search/437359'])
A('MET437360', 'Lady Maitland (Catherine Connor, died 1865)', 'A young woman in white with a brown shawl sits beneath a tree with her hands clasped.\nRaeburn combines a fashionable high-waisted gown with a moody Scottish landscape. The light falls on face and dress, so that she stands out brightly against the shadows. The effect is elegant, calm and a little romantic.', [
    sp(0.55, 0.282, 0.08, 'Face', 'Dark curls frame a composed and direct gaze.Her look is calm.'),
    sp(0.419, 0.647, 0.08, 'Clasped hands', 'Her hands rest together where the shawl meets the gown.'),
], ['Metropolitan Museum of Art: Lady Maitland (Catherine Connor, died 1865)', 'https://www.metmuseum.org/art/collection/search/437360'])
A('MET437381', 'Etruscan Vase with Flowers', 'Imaginary blooms and leaves in gold, brown and violet rise from a vase painted with dark figures.\nRedon drew on ancient pottery but invented freely. The flat shapes and speckled ground make the work closer to decoration and dream than to a study from nature. The effect is rich and strange.', [
    sp(0.507, 0.783, 0.09, 'Ancient vase', 'Its striped neck and black figures recall classical ceramics.It looks very old.'),
    sp(0.607, 0.448, 0.09, 'Great flower', 'A large round bloom with a dark centre dominates the bouquet.'),
], ['Metropolitan Museum of Art: Etruscan Vase with Flowers', 'https://www.metmuseum.org/art/collection/search/437381'])
A('MET437382', 'Vase of Flowers (Pink Background)', 'Wildflowers in red, blue, yellow and white spring from a white vase against soft pink.\nRedon turned to flower pictures in his later years. The delicate stems seem to float in a hazy space, combining close observation with a luminous, dreamlike quality. The soft colours seem to breathe and shimmer like morning light.', [
    sp(0.462, 0.814, 0.09, 'White vase', 'The plain rounded vessel anchors the airy bouquet.It is faintly marked.'),
    sp(0.49, 0.104, 0.07, 'Cornflower', 'A small blue head stands alone near the top of the spray.'),
], ['Metropolitan Museum of Art: Vase of Flowers (Pink Background)', 'https://www.metmuseum.org/art/collection/search/437382'])
A('MET437424', 'Madame Édouard Bernier (Marie-Octavie-Stéphanie Laurens, 1838–1920)', 'A woman in a dark fur-trimmed coat sits in a chair with her hands folded.\nRenoir painted this before the first Impressionist exhibition, when his manner was still fairly solid and traditional. The deep blacks show his admiration for Manet and Courbet. The portrait is sober, direct and quietly impressive in its effect.', [
    sp(0.490, 0.229, 0.08, 'Face', 'Dark eyes and long earrings frame a calm expression.Her hair is piled high.'),
    sp(0.595, 0.837, 0.08, 'Hands', 'Her rings catch the light where her hands meet.They rest quietly together.'),
], ['Metropolitan Museum of Art: Madame Édouard Bernier (Marie-Octavie-Stéphanie Laurens, 1838–1920)', 'https://www.metmuseum.org/art/collection/search/437424'])
A('MET437427', 'The Bay of Naples', 'Boats and a busy waterfront curve around the bay, with Vesuvius rising in the haze.\nRenoir visited Italy in 1881. Pale blues, pinks and yellows in feathery strokes dissolve sea, mountain and sky into warm light, with tiny carriages and walkers below. The whole view seems to shimmer in the heat of the day.', [
    sp(0.533, 0.391, 0.09, 'Vesuvius', "The volcano's soft blue cone releases a plume of smoke."),
    sp(0.305, 0.865, 0.1, 'Waterfront', 'Flecks of colour suggest people and carts along the road.'),
], ['Metropolitan Museum of Art: The Bay of Naples', 'https://www.metmuseum.org/art/collection/search/437427'])
A('MET437428', 'Still Life with Peaches and Grapes', 'Ripe peaches are piled in a blue and white dish beside bunches of grapes.\nRenoir painted this in 1881 with fresh, bright colour. The white tablecloth is alive with blue shadows, and the warm fruit glows against the cool turquoise wall. The whole table seems full of summer light and ripe abundance.', [
    sp(0.380, 0.356, 0.1, 'Peaches', 'Soft strokes of rose and yellow suggest their velvety skins.'),
    sp(0.668, 0.702, 0.08, 'Grapes', 'Purple and green clusters spill across the cloth at the right.'),
], ['Metropolitan Museum of Art: Still Life with Peaches and Grapes', 'https://www.metmuseum.org/art/collection/search/437428'])
A('MET437434', 'In the Meadow', 'Two young companions sit on the grass with their backs turned, holding a few wildflowers.\nRenoir returned to this gentle theme around 1890. Soft, flowing strokes blend the pink and white dresses with the leaves and fields, creating a mood of summer ease. The moment seems private, gentle and quiet.', [
    sp(0.284, 0.727, 0.06, 'Pink dress', 'The figure in front leans on one arm among the grasses.'),
    sp(0.534, 0.530, 0.07, 'Flowers', 'Her companion in white holds the small gathered blooms.The petals are pale.'),
], ['Metropolitan Museum of Art: In the Meadow', 'https://www.metmuseum.org/art/collection/search/437434'])
A('MET437438', 'Young Girl in a Pink-and-Black Hat', 'A fair-haired sitter is seen in profile wearing a large dark hat trimmed with pink.\nRenoir enjoyed painting the elaborate hats of the day. The soft modelling of the face and the loose strokes of dress and background make the flamboyant headgear stand out. The effect is soft, charming and very decorative.', [
    sp(0.508, 0.191, 0.1, 'Feathered hat', 'Black plumes and pink ribbons crowd the broad brim.Her hair is fair.'),
    sp(0.371, 0.524, 0.08, 'Profile', 'A small nose, red lips and rosy cheek are softly painted.'),
], ['Metropolitan Museum of Art: Young Girl in a Pink-and-Black Hat', 'https://www.metmuseum.org/art/collection/search/437438'])

# Batch 221: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA117893', 'Study of the Head of an Old Man', 'An old man with a long grey beard looks out from a deep brown ground, his weathered face lit from one side.\nVladimir Makovsky painted this study in 1883. The loose handling of the coat contrasts with the close attention given to the eyes, the ruddy skin and the tangle of the beard.', [
    sp(0.541, 0.282, 0.08, 'Eyes', 'A steady, slightly narrowed gaze gives the sitter a wary and thoughtful presence.'),
    sp(0.525, 0.501, 0.1, 'Beard', 'Strokes of grey and white build up the long, uneven beard against the dark coat.'),
    sp(0.607, 0.689, 0.07, 'White touch', 'One bright patch at the chest breaks the warm browns and leads the eye upward.'),
], ['Cleveland Museum of Art: Study of the Head of an Old Man', 'https://clevelandart.org/art/1938.49'])
A('CMA157105', 'Portrait of a Man', 'A man in a full powdered wig and a mustard velvet coat turns toward the viewer inside a painted oval.\nThe unnamed English painter worked around 1730, when such wigs marked a gentleman of standing. The soft pile of the velvet and the crisp white neckcloth are rendered with particular care.', [
    sp(0.474, 0.167, 0.09, 'Powdered wig', 'Tight rows of pale curls rise high above the forehead and fall to the shoulders.'),
    sp(0.536, 0.605, 0.1, 'Velvet coat', 'Warm mustard velvet with a long line of buttons catches the light in soft folds.'),
    sp(0.561, 0.751, 0.07, 'Neckcloth', 'The long white linen ends hang straight down and divide the coat.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/1993.237'])
A('CMA97137', 'Old Woman Asleep', 'An old woman in a pale headcloth has dozed off in her chair beside a table with a large open book.\nThe painter is not known, and the work dates from the middle of the nineteenth century. The quiet room, the worn walls and the stick at her side suggest age, patience and an evening of reading that has ended in sleep.', [
    sp(0.224, 0.462, 0.08, 'Open book', 'The broad pages lie flat on the table, still waiting where the reader left them.'),
    sp(0.702, 0.367, 0.09, 'Headcloth', 'A heavy pale cloth falls around the bowed face and catches most of the light.'),
    sp(0.427, 0.733, 0.07, 'Folded hands', 'The hands rest together in the lap, a sign of complete stillness.'),
], ['Cleveland Museum of Art: Old Woman Asleep', 'https://clevelandart.org/art/1916.777'])
A('CMA159229', 'Henry Francis Playter', "A young man with reddish curls and side whiskers faces us in a high black collar and dark coat.\nPieter Christoffel Wonder painted this small portrait around 1837. A plain olive background and a strong side light keep all the attention on the sitter's clear eyes and fresh complexion.", [
    sp(0.521, 0.198, 0.09, 'Curls', 'Brushed reddish curls sweep forward across the top of the head.'),
    sp(0.482, 0.344, 0.08, 'Face', 'Pink cheeks and bright eyes are modelled smoothly, with a faint sense of confidence.'),
    sp(0.456, 0.517, 0.09, 'High collar', 'A thin white edge of shirt shows above the tall black neck cloth and coat.'),
], ['Cleveland Museum of Art: Henry Francis Playter', 'https://clevelandart.org/art/1995.45'])
A('CMA128368', 'Autumn', 'Thick paint builds a bank of trees and rough ground under a broken blue and cream sky.\nAdolphe Monticelli made this landscape in the late 1860s. Dabs and ridges of pigment matter as much as the scene itself, and two small figures can just be picked out in the undergrowth.', [
    sp(0.244, 0.277, 0.1, 'Foliage', 'Dense touches of green and ochre pile up into a heavy crown of leaves.'),
    sp(0.539, 0.585, 0.07, 'Figures', 'Flecks of white and blue suggest people at work among the bushes.'),
    sp(0.732, 0.169, 0.1, 'Sky', 'Patches of turquoise show between clouds laid on with quick, broad strokes.'),
], ['Cleveland Museum of Art: Autumn', 'https://clevelandart.org/art/1951.328'])
A('CMA98442', 'Evening', 'The last orange light glows behind thin trees while a still pool gathers it in the darkening meadow.\nHugh Huntington Howard painted this view before 1919. Forms soften into one another and the colour is kept within russet, violet and dusk brown, so the mood matters more than detail.', [
    sp(0.478, 0.372, 0.07, 'Setting sun', 'A small patch of yellow on the horizon is the brightest note in the picture.'),
    sp(0.336, 0.221, 0.09, 'Lone tree', 'A slender trunk rises alone and divides the glowing sky.'),
    sp(0.346, 0.8, 0.09, 'Pool', 'Quiet water repeats the orange of the sky among the dark grasses.'),
], ['Cleveland Museum of Art: Evening', 'https://clevelandart.org/art/1918.175'])
A('CMA97298', 'Edge of the Woods', 'Slanting trunks line a dry, winding gully where the forest opens toward a bright clearing.\nJohn Semon painted this woodland scene in the 1890s. Broken touches of pink, green and gold give the leaves a shimmering quality and lead the eye from the shade into the light beyond.', [
    sp(0.722, 0.624, 0.09, 'Great trunk', 'The thick grey trunk at right leans across the view and anchors the composition.'),
    sp(0.305, 0.851, 0.1, 'Gully', 'A sandy bed with smooth stones curves from the foreground into the distance.'),
    sp(0.295, 0.255, 0.09, 'Clearing', 'Pale sky and lighter foliage show through the opening between the trees.'),
], ['Cleveland Museum of Art: Edge of the Woods', 'https://clevelandart.org/art/1916.930'])
A('CMA95063', 'Martin Luther Hurlbut', 'A grey haired man in a black coat and white stock sits against a deep red drape, framed in a painted oval.\nJohn Neagle, a Philadelphia portrait painter, finished it in 1840. The lively brushwork in the hair and linen and the sidelong glance give the sitter an alert, reflective air.', [
    sp(0.458, 0.334, 0.08, 'Face', 'Light falls across a long face with a sharp nose and an attentive sideways look.'),
    sp(0.572, 0.637, 0.08, 'White stock', 'Layered white linen with a small pin forms the brightest area below the chin.'),
    sp(0.178, 0.292, 0.09, 'Red drape', 'A rich crimson backdrop warms the composition and sets off the grey hair.'),
], ['Cleveland Museum of Art: Martin Luther Hurlbut', 'https://clevelandart.org/art/1915.600'])
A('CMA125301', 'Lieutenant General Duncan Campbell', 'An officer in a scarlet uniform stands against a dark ground, his chin raised and his gaze steady.\nHenry Raeburn, the leading Scottish portraitist of his day, painted it around 1810. Broad, confident strokes describe the red coat, gilt buttons and dark embroidered collar without fussing over detail.', [
    sp(0.520, 0.329, 0.08, 'Face', 'Strong light from above picks out the brow, nose and firm mouth of the sitter.'),
    sp(0.468, 0.601, 0.09, 'Collar', 'The dark collar is embroidered with gold leaves suggested in quick touches.'),
    sp(0.584, 0.797, 0.09, 'Buttons', 'A curving row of bright buttons runs down the front of the scarlet coat.'),
], ['Cleveland Museum of Art: Lieutenant General Duncan Campbell', 'https://clevelandart.org/art/1947.266'])
A('CMA125058', 'The Clove, A Storm Scene in the Catskill Mountains', 'A waterfall plunges through a rocky gorge as lightning flickers over dark mountains and shattered trees.\nJasper Cropsey painted this dramatic view in 1851. The wild weather and broken timber follow the taste for untamed American scenery that made the Catskills a favourite subject for painters.', [
    sp(0.634, 0.125, 0.09, 'Lightning', 'A thin bright fork cuts through the purple clouds above the distant peak.'),
    sp(0.793, 0.793, 0.1, 'Waterfall', 'White water pours over red rock and drops into the shadowed gorge.'),
    sp(0.159, 0.417, 0.09, 'Broken trees', 'Twisted and splintered trunks show the force of earlier storms.'),
], ['Cleveland Museum of Art: The Clove, A Storm Scene in the Catskill Mountains', 'https://clevelandart.org/art/1946.494'])
A('CMA98905', 'Landscape near Painesville', 'A shallow, stony river runs between leafy banks under a bright sky heaped with clouds.\nAllen Smith, Jr., a painter working in Ohio, recorded this spot in the 1880s. Every leaf, ledge and ripple is set down patiently, giving the calm clarity of a summer day near home.', [
    sp(0.161, 0.563, 0.08, 'Slender trees', 'Tall pale trunks and fine foliage rise along the left bank.'),
    sp(0.556, 0.897, 0.1, 'Stony shallows', 'Flat ledges of rock break the slow water into narrow channels.'),
    sp(0.717, 0.209, 0.1, 'Clouds', 'Soft white masses build in the blue sky above the woods.'),
], ['Cleveland Museum of Art: Landscape near Painesville', 'https://clevelandart.org/art/1918.570'])
A('CMA150047', 'Cottage by the River with Washerwomen', 'A broad river reflects willows and a wide sky, while women wash linen on the bank below thatched cottages.\nCamille Flers painted this scene in 1835. A pioneer of open air landscape in France, he gives everyday rural work a small place within a gentle, spacious view.', [
    sp(0.458, 0.531, 0.09, 'Willows', 'A rounded clump of willows stands at the centre and mirrors itself in the water.'),
    sp(0.62, 0.756, 0.07, 'Washerwomen', 'Small figures bend at the edge of the river over their laundry.'),
    sp(0.885, 0.611, 0.09, 'Cottages', 'Thatched roofs and whitewashed walls sit snugly on the right bank.'),
], ['Cleveland Museum of Art: Cottage by the River with Washerwomen', 'https://clevelandart.org/art/1980.259'])
A('CMA143813', 'Rush Gatherers', 'Travellers, animals and workers cross a wooded valley beneath steep rocks and a hazy distant mountain.\nNicolaes Berchem painted it in 1657. Like many Dutch artists of his time he favoured warm southern scenery, filling the shaded foreground with busy small figures and leaving the sky calm and light.', [
    sp(0.417, 0.249, 0.1, 'Tall trees', 'A dark mass of foliage rises against the pale sky and frames the valley.'),
    sp(0.803, 0.829, 0.08, 'Riders', 'A white horse and rider with cattle stand out on the path at right.'),
    sp(0.814, 0.456, 0.08, 'Far mountain', 'A soft blue peak opens the view into the distance.'),
], ['Cleveland Museum of Art: Rush Gatherers', 'https://clevelandart.org/art/1968.239'])
A('CMA173683', 'Hinman B. Hurlbut', 'A white haired man in evening black sits facing us with papers and a small instrument in his hands.\nJohn Harrison Witt painted the portrait in the 1870s. Hurlbut was a Cleveland banker and collector, and the sober pose and direct look suit a public man.', [
    sp(0.488, 0.261, 0.08, 'Face', 'A full moustache and level eyes give a composed and businesslike expression.'),
    sp(0.369, 0.783, 0.09, 'Hands', 'The clasped hands hold folded papers, painted with more light than the dark suit.'),
    sp(0.462, 0.48, 0.07, 'Shirt front', 'The bright white shirt and black tie lead the eye up to the face.'),
], ['Cleveland Museum of Art: Hinman B. Hurlbut', 'https://clevelandart.org/art/1915.696'])
A('CMA119705', 'A Volunteer of 1792', 'A young soldier in a cocked hat and red collared coat lifts his eyes, half lost in shadow.\nThomas Couture made this vivid study in 1848, a year of revolution in France, looking back to the volunteers who rallied to defend the first Republic. The rough, open brushwork leaves the canvas showing.', [
    sp(0.341, 0.25, 0.09, 'Cocked hat', 'The broad dark hat merges with the background and casts the brow into shade.'),
    sp(0.472, 0.501, 0.09, 'Upturned gaze', 'The light catches the nose, moustache and eyes as the young man looks upward.'),
    sp(0.341, 0.72, 0.08, 'Red collar', "Quick strokes of scarlet and white sketch in the soldier's uniform."),
], ['Cleveland Museum of Art: A Volunteer of 1792', 'https://clevelandart.org/art/1940.542'])
A('CMA143141', 'Madame Case', "A woman's smiling face emerges from a haze of brown and cream, as if seen through soft mist.\nEugène Carrière painted it around 1901. His muted, nearly single colour manner lets features appear and dissolve, which gives the portrait a quiet, intimate feeling.", [
    sp(0.479, 0.344, 0.1, 'Face', 'Gentle shading shapes the eyes and faint smile with very little outline.'),
    sp(0.58, 0.803, 0.1, 'White blouse', 'Loose pale strokes dissolve the dress into the surrounding tones.'),
    sp(0.176, 0.918, 0.07, 'Inscription', "The painter's signature and a dedication run across the lower left corner."),
], ['Cleveland Museum of Art: Madame Case', 'https://clevelandart.org/art/1967.126'])
A('CMA147505', 'Portrait of Franklin H. Delano', 'A man with great side whiskers glances over his shoulder, his dark coat melting into the background.\nEastman Johnson painted it around 1881. The textured, sweeping strokes and strong light on the bald head show an unusually free approach for a formal portrait.', [
    sp(0.548, 0.24, 0.09, 'Head', 'Light models the forehead, nose and white whiskers in bold, thick paint.'),
    sp(0.462, 0.668, 0.1, 'Dark coat', 'Scratched and brushed strokes suggest the cloth within the deep shadow.'),
    sp(0.187, 0.783, 0.06, 'Hand', 'A pale touch at the left edge is all that shows of the hand.'),
], ['Cleveland Museum of Art: Portrait of Franklin H. Delano', 'https://clevelandart.org/art/1973.236'])
A('CMA97636', 'Mrs. Goss (The Woman in Fur)', 'A woman with looped dark hair and ringlets turns to face us, wrapped in a heavy brown fur cape.\nCaroline Ransom, who built a career as a portrait painter in Ohio and Washington, made this work in the 1850s. The direct gaze and plain backdrop give the sitter a commanding presence.', [
    sp(0.479, 0.334, 0.08, 'Direct gaze', 'Clear eyes and a firm mouth meet the viewer without any softening.'),
    sp(0.592, 0.428, 0.06, 'Ringlets', 'Tight curls hang beside the cheek below the smoothly parted hair.'),
    sp(0.454, 0.751, 0.1, 'Fur cape', 'Soft brown fur spreads across the lower half and fills it with texture.'),
], ['Cleveland Museum of Art: Mrs. Goss (The Woman in Fur)', 'https://clevelandart.org/art/1917.279'])
A('CMA142018', 'Frederic W. Lincoln, Jr.', 'A bearded man sits at a desk with a pen in hand, lit strongly against a shadowed wall.\nJames Harvey Young painted this portrait, dated 1889, of Frederic Lincoln, a former mayor of Boston. The papers and writing things present him as a man of affairs interrupted at work.', [
    sp(0.52, 0.271, 0.08, 'Face', 'A full dark beard frames a serious face turned slightly to one side.'),
    sp(0.148, 0.814, 0.08, 'Papers', 'Letters and a hand holding a pen sit at the lower left corner.'),
    sp(0.52, 0.668, 0.09, 'Waistcoat', 'A pale buttoned waistcoat shines between the edges of the black coat.'),
], ['Cleveland Museum of Art: Frederic W. Lincoln, Jr.', 'https://clevelandart.org/art/1965.547'])
A('CMA141640', 'Labrador Coast', 'Black storm clouds hang over a bleak pebbled shore where a beached hull lies and small figures walk.\nWilliam Bradford, who made voyages north to sketch Arctic waters, painted this view around 1860. A shaft of light on the clouds and two bright specks of clothing enliven the sombre coast.', [
    sp(0.305, 0.205, 0.1, 'Storm sky', 'A heavy dark bank of cloud presses down on the hills and sea.'),
    sp(0.264, 0.735, 0.08, 'Beached vessel', 'The dark hull rests on the stones at the edge of the water.'),
    sp(0.492, 0.862, 0.06, 'Figures', 'Two tiny people in red and white show the scale of the empty shore.'),
], ['Cleveland Museum of Art: Labrador Coast', 'https://clevelandart.org/art/1965.234'])
A('CMA157244', 'Sarah Eliot Scoville', 'An older woman in a lace cap and broad lace collar sits in a green chair before a red drape.\nAsher B. Durand painted it in the 1830s, before he turned chiefly to landscape. The fine lace and the glossy brown dress are handled with the precision of an artist trained as an engraver.', [
    sp(0.473, 0.198, 0.09, 'Lace cap', 'A sheer frilled cap surrounds the dark curls and calm face.'),
    sp(0.42, 0.501, 0.09, 'Lace collar', 'The wide scalloped collar with its ribbon is picked out thread by thread.'),
    sp(0.643, 0.939, 0.07, 'Resting hand', 'One hand hangs easily over the arm of the chair.'),
], ['Cleveland Museum of Art: Sarah Eliot Scoville', 'https://clevelandart.org/art/1994.119'])
A('CMA95262', 'The Mill', 'Cattle stand and rest in a shady meadow beside old thatched farm buildings under a fresh summer sky.\nÉmile van Marcke, a pupil of the animal painter Constant Troyon, dated this picture 1873. The patched red and white hide of the nearest cow catches the light and commands the scene.', [
    sp(0.661, 0.724, 0.1, 'Red and white cow', 'The nearest animal turns its head toward us, its hide bright against the grass.'),
    sp(0.814, 0.342, 0.09, 'Thatched roofs', 'Weathered old farm buildings stand half hidden among the trees at the right.'),
    sp(0.173, 0.789, 0.08, 'Resting cow', 'A brown cow lies quietly in the shadow at the left.'),
], ['Cleveland Museum of Art: The Mill', 'https://clevelandart.org/art/1916.1035'])
A('CMA124991', 'Julia Hulbert Hubbard', 'A woman in a dark dress and lace collar sits before a teal evening sky, with water and trees behind her.\nThe painter of this American portrait is unknown. The frontal pose, smooth looped hair and sharply drawn features give it a still, almost photographic quality.', [
    sp(0.542, 0.313, 0.08, 'Face', 'The sitter looks straight out, with evenly parted hair falling in ringlets.'),
    sp(0.517, 0.511, 0.07, 'Collar and clasp', 'A white lace collar is fastened with a small rectangular clasp.'),
    sp(0.113, 0.522, 0.08, 'Distant view', 'A glimpse of water and a gravel path opens at the left.'),
], ['Cleveland Museum of Art: Julia Hulbert Hubbard', 'https://clevelandart.org/art/1946.432'])
A('CMA139728', 'The Wood Chopper', 'A tall stand of trees rises from a sunny clearing, with rolling blue hills stretching far beyond.\nGeorge Inness painted this early landscape in 1849. Its careful detail and ordered space differ greatly from the hazy manner of his later years, and the small figures keep the trees impressively large.', [
    sp(0.447, 0.344, 0.11, 'Tree group', 'A dense cluster of crowns forms the heart of the composition.'),
    sp(0.488, 0.782, 0.06, 'Figures', 'Two small people in the clearing give a sense of scale.'),
    sp(0.763, 0.602, 0.08, 'Far hills', 'Blue ridges fade into the distance under a cloudy sky.'),
], ['Cleveland Museum of Art: The Wood Chopper', 'https://clevelandart.org/art/1963.501'])
A('CMA117464', 'Portrait of a Woman (Mrs. Ann Hivlyn)', 'An elderly woman in a frilled white cap and striped grey dress sits in a red chair with a book on her lap.\nThe painter is not known; the portrait dates from about 1815. The delicate muslin and ribbons, and the pause in reading, make a sympathetic picture of old age.', [
    sp(0.48, 0.271, 0.09, 'Face and cap', 'A ruffled white cap frames a lined, gentle face with a steady look.'),
    sp(0.594, 0.887, 0.08, 'Book', 'The open volume rests on the knee, as if just set aside.'),
    sp(0.101, 0.376, 0.08, 'Curtain and view', 'A red hanging parts to show a small cloudy landscape.'),
], ['Cleveland Museum of Art: Portrait of a Woman (Mrs. Ann Hivlyn)', 'https://clevelandart.org/art/1938.129'])
A('CMA119703', 'Banks of the Seine', 'A sandy towpath follows a calm, wide river past moored barges toward a small riverside town.\nThe picture was once linked to Eugène Boudin, but its painter has not been identified. Pale greens and hazy blues record an ordinary working day on the French waterway.', [
    sp(0.142, 0.809, 0.08, 'Towpath', 'The bright track runs from the foreground toward the houses.'),
    sp(0.437, 0.686, 0.07, 'Barges', 'Dark hulls and thin masts crowd the landing along the bank.'),
    sp(0.712, 0.317, 0.1, 'Open sky', 'A broad, soft sky fills the upper half and lights the water.'),
], ['Cleveland Museum of Art: Banks of the Seine', 'https://clevelandart.org/art/1940.540'])
A('CMA150086', 'Portrait of a Young Man', 'A youth with curly hair turns his head to look over his shoulder, with a rust red scarf at his neck.\nThe French painter of this nineteenth century study is unknown. The plain dark ground and strong side light give the fleeting turn of the head an immediate, lifelike effect.', [
    sp(0.387, 0.428, 0.09, 'Sidelong look', 'Wide eyes and flushed cheeks catch the light in a wary glance.'),
    sp(0.516, 0.647, 0.08, 'Red scarf', 'A knotted scarf adds the one strong colour below the face.'),
    sp(0.426, 0.23, 0.1, 'Curls', 'Thick dark curls are massed loosely against the plain, shadowed background.'),
], ['Cleveland Museum of Art: Portrait of a Young Man', 'https://clevelandart.org/art/1980.290'])
A('CMA99662', 'Over the Dunes, Cape Cod, Massachusetts', 'Smooth pale dunes slope away toward a thin band of blue sea under a light, cloudy sky.\nCharles Shackleton painted this view around 1919. With almost nothing but sand, shadow and tufts of grass, the picture relies on delicate shades of white, pink and lavender.', [
    sp(0.325, 0.361, 0.12, 'Dune', 'A great rounded slope of sand fills the centre with subtle shadows.'),
    sp(0.671, 0.208, 0.07, 'Sea', 'One narrow strip of deep blue marks the distant ocean.'),
    sp(0.132, 0.777, 0.09, 'Dune grass', 'Sparse straw coloured tufts grow in the lower left corner.'),
], ['Cleveland Museum of Art: Over the Dunes, Cape Cod, Massachusetts', 'https://clevelandart.org/art/1919.240'])
A('CMA95284', 'Path Near the Pond of Vipers, Fontainebleau Forest', 'A rough track winds across open heath toward a scatter of wind shaped trees under a clouded sky.\nNarcisse Diaz de la Peña, one of the Barbizon painters who worked in Fontainebleau, made this in the 1860s. Sunlight breaks through to touch the path, rocks and russet leaves.', [
    sp(0.753, 0.414, 0.09, 'Pines', 'Tall dark trees stand out sharply against the brightest part of the sky.'),
    sp(0.315, 0.717, 0.06, 'Walker', 'A tiny figure on the path gives scale to the lonely heath.'),
    sp(0.305, 0.179, 0.11, 'Clouds', 'Heavy grey cloud gathers over the plain and hints at rain.'),
], ['Cleveland Museum of Art: Path Near the Pond of Vipers, Fontainebleau Forest', 'https://clevelandart.org/art/1916.1053'])
A('CMA112831', 'Yellow Light', 'Feathery dark trees frame a small gleam of water under a wide sky glowing a muted gold.\nRalph Blakelock painted this work before 1905. He built up and worked over the surface so that the scene feels remembered and dreamlike more than observed.', [
    sp(0.153, 0.589, 0.09, 'Trees', 'Clumps of lacy foliage rise in silhouette at the left.'),
    sp(0.498, 0.739, 0.07, 'Water', 'A pale strip of water glints in the middle distance.'),
    sp(0.488, 0.268, 0.11, 'Golden sky', 'A textured, warm sky fills most of the long canvas.'),
], ['Cleveland Museum of Art: Yellow Light', 'https://clevelandart.org/art/1931.440'])
A('CMA149422', 'The Wheat Field', 'A golden field glows under dark storm clouds while small figures bend to their harvest work.\nGeorge Inness painted it in the mid 1870s. The sharp contrast between the sunlit grain and the brooding hills gives an everyday task a sense of urgency before the rain.', [
    sp(0.437, 0.892, 0.09, 'Harvesters', 'Tiny dark figures work their way through the ripe grain.'),
    sp(0.407, 0.215, 0.11, 'Storm clouds', 'Heavy blue grey clouds roll low over the distant hills.'),
    sp(0.671, 0.6, 0.08, 'Green trees', 'A band of fresh green divides the field from the darker distance.'),
], ['Cleveland Museum of Art: The Wheat Field', 'https://clevelandart.org/art/1978.74'])
A('CMA98440', 'Thomas Abthorpe Cooper', 'A man with dark curls sits in a black coat and ruffled white shirt, one finger pointing across his body.\nJohn Wesley Jarvis painted Cooper, a celebrated English born actor on the American stage, around 1810. The intent look and expressive hands suit a performer.', [
    sp(0.562, 0.292, 0.08, 'Face', 'A strong brow and direct stare give the sitter a dramatic presence.'),
    sp(0.534, 0.553, 0.08, 'Ruffled shirt', 'Frills of white linen cascade down the front of the dark coat.'),
    sp(0.562, 0.803, 0.08, 'Gesture', 'The hand with its extended finger breaks the stillness of the pose.'),
], ['Cleveland Museum of Art: Thomas Abthorpe Cooper', 'https://clevelandart.org/art/1918.173'])

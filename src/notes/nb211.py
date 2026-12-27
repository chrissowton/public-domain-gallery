# Batch 210: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET51773', 'Horses in Landscape with Attendant', "Horses of several colours gather on a grassy slope under tall pines while a groom stands watch.\nThe unidentified Chinese painter gives each animal its own turn of the head and gait. Large red collectors' seals at the corner show that later owners valued the leaf and left their mark upon it.", [
    sp(0.264, 0.69, 0.08, 'Brown horse', 'A dark horse turns its head back over its shoulder on the left.'),
    sp(0.519, 0.596, 0.09, 'Huddled horses', 'Chestnut and white animals crowd together with their heads lowered to graze.'),
    sp(0.905, 0.573, 0.06, 'Groom', 'A man in a long coat waits quietly beside the trees with a staff.'),
], ['Metropolitan Museum of Art: Horses in Landscape with Attendant', 'https://www.metmuseum.org/art/collection/search/51773'])
A('MET37893', 'Radha and Her Confidant', 'Two women sit talking in a red room of an ornate pavilion, seen beside doorways, domes and a leafy garden.\nThe page comes from a Malwa series of about 1680 illustrating the Rasikapriya, a Hindi poem on the moods of love. Flat bands of strong colour arrange the architecture like a stage for the conversation.', [
    sp(0.721, 0.601, 0.09, 'Two women', 'Radha and her companion face one another and speak with raised hands.'),
    sp(0.233, 0.097, 0.08, 'Domed roof', 'Striped canopies and golden finials crown the top of the white pavilion.'),
    sp(0.251, 0.835, 0.08, 'Flowering plants', 'Two neat flowering sprays decorate the white wall below the rooms.'),
], ['Metropolitan Museum of Art: Radha and Her Confidant', 'https://www.metmuseum.org/art/collection/search/37893'])
A('MET39482', 'Mandala of the Wakamiya Shrine at Kasuga', 'A young deity in patterned robes sits on a pink lotus inside a fine golden circle.\nThis Japanese hanging scroll of the early fourteenth century shows the god of the Wakamiya shrine at Kasuga in Nara. The warm ground and the simple ring make the figure seem to float, calm and complete.', [
    sp(0.487, 0.303, 0.06, 'Face', 'A pale, gentle face with dark tied hair gazes slightly to one side.'),
    sp(0.487, 0.835, 0.11, 'Lotus seat', 'Layered pink petals form a broad throne that carries the seated figure.'),
    sp(0.726, 0.616, 0.07, 'Held implement', 'A long slender object rests in the hands against the patterned sleeves.'),
], ['Metropolitan Museum of Art: Mandala of the Wakamiya Shrine at Kasuga', 'https://www.metmuseum.org/art/collection/search/39482'])
A('MET57190', 'Snow Shelter for a Tree, with Sparrow', 'A conical straw shelter wraps a small tree for winter while a sparrow rests near a stream.\nShibata Zeshin was a lacquer master who painted pictures with lacquer itself. In this leaf of 1882 the glossy straw, the bare trunks and the few red leaves capture late autumn with great economy.', [
    sp(0.201, 0.563, 0.1, 'Straw shelter', 'Long golden straws are tied at the top to protect the plant from snow.'),
    sp(0.769, 0.532, 0.05, 'Sparrow', "The tiny bird stands at the water's edge on the right of the composition."),
    sp(0.552, 0.207, 0.07, 'Last leaves', 'A few red and brown leaves still cling to the thin upper branches.'),
], ['Metropolitan Museum of Art: Snow Shelter for a Tree, with Sparrow', 'https://www.metmuseum.org/art/collection/search/57190'])
A('MET54759', 'Three Fishes and a Branch', 'Three slender long-snouted fish cross one another above a knotted branch with round green leaves.\nSeki Shuko painted this album leaf on silk around 1890. Silver blue scales and needle like jaws are drawn with care, and the plain ground lets the crossing shapes read like an elegant pattern. Small touches give it lasting charm.', [
    sp(0.345, 0.382, 0.07, 'Pointed jaws', 'The long thin mouths of the fish reach toward the upper left of the silk.'),
    sp(0.627, 0.699, 0.07, 'Branch', 'A pale twisting stem passes beneath the bodies and holds the group together.'),
    sp(0.87, 0.647, 0.07, "Painter's mark", 'Columns of writing and red seals stand in the open space at the right.'),
], ['Metropolitan Museum of Art: Three Fishes and a Branch', 'https://www.metmuseum.org/art/collection/search/54759'])
A('MET37863', 'Kedar Ragini', 'Under a starry sky and crescent moon, a musician plays for an ascetic beneath a great tree.\nRuknuddin, a leading painter at the Bikaner court, made this page for a series that pictured musical modes as scenes. Night, stillness and devotion express the mood of the melody Kedar. Its quiet design holds the eye.', [
    sp(0.465, 0.292, 0.11, 'Great tree', 'A dense round crown of leaves rises in the centre against the night.'),
    sp(0.625, 0.678, 0.08, 'Musician', 'A seated player raises a wind instrument on a patterned animal skin.'),
    sp(0.262, 0.678, 0.08, 'Ascetic', 'A thin, ash coloured holy man squats and listens with quiet attention.'),
], ['Metropolitan Museum of Art: Kedar Ragini', 'https://www.metmuseum.org/art/collection/search/37863'])
A('MET38027', 'Krishna and Radha in a Bower', "Krishna and Radha sit in a flowering bower while a woman approaches through a moonlit grove.\nSahibdin, the great painter of the Mewar court, made this page of the Gita Govinda around 1665. Every tree has its own pattern of leaves, and the dark stream of lotuses frames the lovers' world.", [
    sp(0.193, 0.558, 0.09, 'Lovers', 'The blue skinned god leans toward Radha beneath hanging garlands of flowers.'),
    sp(0.559, 0.571, 0.07, 'Messenger', 'A woman in orange stands among the plants and looks toward the bower.'),
    sp(0.26, 0.107, 0.05, 'Crescent moon', 'A thin white moon and scattered stars show that night has fallen.'),
], ['Metropolitan Museum of Art: Krishna and Radha in a Bower', 'https://www.metmuseum.org/art/collection/search/38027'])
A('MET55248', 'Khambhavati Ragini', 'A bearded sage with several faces performs a ritual before a small fire while a woman kneels with a vessel.\nThe page from Bikaner, about 1675, belongs to a series giving each musical mode a picture. Pink walls, a purple awning and small trees make a bright and orderly courtyard.', [
    sp(0.610, 0.444, 0.08, 'Many faces', 'The sage turns several bearded faces at once, a sign of divine nature.'),
    sp(0.226, 0.741, 0.08, 'Attendant', 'A woman in green kneels and offers a vessel with both her hands.'),
    sp(0.382, 0.814, 0.05, 'Sacred fire', 'Small golden flames rise from the floor at the centre of the offering.'),
], ['Metropolitan Museum of Art: Khambhavati Ragini', 'https://www.metmuseum.org/art/collection/search/55248'])
A('MET40195', 'Bird on a Loquat Tree', 'A small green bird with a white eye ring peers down at a cluster of ripe golden loquats.\nThis Chinese fan painting, later mounted as an album leaf, is by an unidentified artist. Each fruit, leaf and torn edge is observed closely, a kind of intimate nature study that was greatly admired.', [
    sp(0.508, 0.292, 0.07, 'Bird', 'The little bird leans forward from the twig with its tail raised high.'),
    sp(0.311, 0.616, 0.1, 'Loquats', 'Round yellow fruit hang in a heavy bunch with dark marks at their tips.'),
    sp(0.632, 0.772, 0.09, 'Broad leaves', 'Long green blades with pale veins spread below the fruit and branch.'),
], ['Metropolitan Museum of Art: Bird on a Loquat Tree', 'https://www.metmuseum.org/art/collection/search/40195'])
A('MET45728', 'Crane, Tortoise, Pine and Bamboo under a Rising Sun', 'A crane flies beneath a red sun above water where tortoises rest among young pines and bamboo.\nKano Chikanobu, a painter of the official Kano school, gathered emblems of long life into one scroll. Such pictures were hung at New Year and other happy occasions to wish good fortune. Every detail repays patient looking.', [
    sp(0.638, 0.069, 0.06, 'Red sun', 'A solid scarlet disc rises through bands of mist at the top.'),
    sp(0.449, 0.245, 0.08, 'Crane', 'The white bird stretches its long neck and dark legs in flight.'),
    sp(0.449, 0.847, 0.07, 'Tortoise', 'The tortoise pauses on a rock at the edge of the winding water.'),
], ['Metropolitan Museum of Art: Crane, Tortoise, Pine and Bamboo under a Rising Sun', 'https://www.metmuseum.org/art/collection/search/45728'])
A('MET45729', 'Birds and Flowers of Autumn and Winter', 'Two large rounded windows on a golden screen open onto birds, flowers, rocks and deep blue water.\nKano Chikanobu painted this six panel screen in the early eighteenth century. The shaped frames against silver and gold make the gardens look like two bright fans laid side by side. Small touches give it lasting charm.', [
    sp(0.217, 0.468, 0.09, 'Left garden', 'A flowering branch and a bird lean out over the dark blue pool.'),
    sp(0.655, 0.586, 0.09, 'Open flowers', 'Large pale flowers rise above green mounds in the right hand opening.'),
    sp(0.332, 0.725, 0.05, 'Water birds', 'A small white bird stands at the margin of the water and reeds.'),
], ['Metropolitan Museum of Art: Birds and Flowers of Autumn and Winter', 'https://www.metmuseum.org/art/collection/search/45729'])
A('MET45377', 'Imperial Carts', 'Elegant ox carriages stand empty in a row against a shimmering gold sky.\nThis Japanese screen of the mid seventeenth century shows the carts used by the court nobility. Their painted panels, hanging blinds and great black wheels evoke festivals and outings of an older age, without showing a single passenger.', [
    sp(0.498, 0.528, 0.09, 'Great wheel', 'A large spoked wheel dominates the carriage in the middle of the screen.'),
    sp(0.110, 0.528, 0.08, 'Parked carts', 'Decorated cabins crowd together with their patterned curtains hanging down.'),
    sp(0.921, 0.478, 0.07, "Water's edge", 'A band of blue water with waves lies at the far right side.'),
], ['Metropolitan Museum of Art: Imperial Carts', 'https://www.metmuseum.org/art/collection/search/45377'])
A('MET57189', 'Bird and Willow in Snow', 'A dark bird rests on one leg on a rock beneath a snow laden willow and a full moon.\nShibata Zeshin used lacquer and ink together in this album leaf of 1882. The deep black gloss of the bird stands out sharply from the soft washes that stand for snow and moonlight.', [
    sp(0.375, 0.553, 0.09, 'Resting bird', 'Head tucked down, the bird balances quietly on a dark stone in water.'),
    sp(0.461, 0.173, 0.08, 'Pale moon', 'A faint round disc glows behind the hanging branches of the tree.'),
    sp(0.785, 0.313, 0.06, 'Icy willow', 'Long strands heavy with snow trail downward on the right side.'),
], ['Metropolitan Museum of Art: Bird and Willow in Snow', 'https://www.metmuseum.org/art/collection/search/57189'])
A('MET54631', 'Crow and the Moon', 'A great black crow hunches on a snowy branch above a pale rising moon.\nKawanabe Kyosai was famous for the speed and force of his brush, and crows were among his most celebrated subjects. Around 1887 he built this bird from bold wet strokes of ink against grey silk. Small touches give it lasting charm.', [
    sp(0.49, 0.219, 0.1, 'Crow', 'The heavy bird lowers its head and grips the bark with sharp claws.'),
    sp(0.444, 0.743, 0.09, 'Moon', 'A wide pale circle shows through the branches at the lower left.'),
    sp(0.068, 0.897, 0.05, 'Red seal', "The painter's round red stamp glows beneath the two written characters."),
], ['Metropolitan Museum of Art: Crow and the Moon', 'https://www.metmuseum.org/art/collection/search/54631'])
A('MET54676', 'Pigeons in a Tree', 'Three pigeons huddle together on a sturdy branch beside a pale tree trunk.\nWatanabe Seitei, who had visited Europe, combined Japanese brushwork with close study of light and texture. Soft washes give the plumage a downy feel, while the dark bough anchors the group within the open silk. Its quiet design holds the eye.', [
    sp(0.537, 0.340, 0.06, 'White pigeon', 'The palest bird sits highest and turns its head toward its neighbour.'),
    sp(0.736, 0.438, 0.09, 'Speckled birds', 'Brown and grey feathers are touched in with loose, wet strokes.'),
    sp(0.259, 0.689, 0.08, 'Branch', 'A dark twisting limb with small fruit reaches out to the left.'),
], ['Metropolitan Museum of Art: Pigeons in a Tree', 'https://www.metmuseum.org/art/collection/search/54676'])
A('MET37986', 'Hanuman before Rama and Lakshmana', 'The monkey hero Hanuman kneels before blue skinned Rama and his brother Lakshmana on rocky seats in a green glade.\nThe page comes from a Ramayana series made in the Punjab Hills kingdom of Mankot in the early eighteenth century. A bold red border and simple bands of landscape keep attention on the meeting.', [
    sp(0.631, 0.555, 0.07, 'Hanuman', 'Crowned and respectful, the monkey hero joins his hands in greeting.'),
    sp(0.417, 0.51, 0.08, 'Rama', 'The blue prince sits calmly and raises a hand while he listens.'),
    sp(0.311, 0.555, 0.06, 'Lakshmana', 'The pale younger brother sits close beside Rama dressed in leaves.'),
], ['Metropolitan Museum of Art: Hanuman before Rama and Lakshmana', 'https://www.metmuseum.org/art/collection/search/37986'])
A('MET57217', 'Morning Glory', 'A single white morning glory opens among brown leaves and curling tendrils.\nShibata Zeshin painted this leaf entirely in lacquer, a sticky material that is very hard to brush freely. The warm browns and the outlined blossom show his extraordinary control, with plain paper left to surround the vine. Its quiet design holds the eye.', [
    sp(0.411, 0.543, 0.09, 'Open blossom', 'A broad white trumpet flower is traced with fine brown lines.'),
    sp(0.278, 0.407, 0.07, 'Glossy leaf', 'A heart shaped leaf glows with thick amber and brown lacquer.'),
    sp(0.755, 0.198, 0.06, 'Tendril', 'A tight little coil ends the stem that climbs toward the right.'),
], ['Metropolitan Museum of Art: Morning Glory', 'https://www.metmuseum.org/art/collection/search/57217'])
A('MET54748', "Bird at the Water's Edge", 'A grey water bird stretches its neck toward the surface beside a bank of snowy reeds.\nKawabata Gyokusho painted this album leaf between 1887 and 1892. Delicate ink tones model the round body, and a few flowing lines are enough to suggest moving water under a wide quiet sky. Every detail repays patient looking.', [
    sp(0.527, 0.543, 0.09, 'Bird', 'The alert bird leans down with its beak close to the stream.'),
    sp(0.206, 0.397, 0.08, 'Reeds', 'Thin dry blades and a pale bank rise behind the bird.'),
    sp(0.141, 0.856, 0.05, "Painter's mark", 'Written characters and small red seals sit at the lower left.'),
], ["Metropolitan Museum of Art: Bird at the Water's Edge", 'https://www.metmuseum.org/art/collection/search/54748'])
A('MET54756', 'Fishes', 'Several fish glide through pale water drawn with long rippling washes.\nSeki Shuko painted this leaf on silk around 1890. Fine scales and fins contrast with the soft grey currents, so that the creatures appear suspended in clear depth, seen from above as they drift past. Small touches give it lasting charm.', [
    sp(0.453, 0.501, 0.09, 'Large fish', 'The biggest swimmer crosses the centre with its mouth turned left.'),
    sp(0.44, 0.772, 0.06, 'Small fish', 'A little silver fish noses along near the bottom edge of the silk.'),
    sp(0.777, 0.131, 0.08, 'Ripples', 'Broad curving washes trace the movement of the current across the picture.'),
], ['Metropolitan Museum of Art: Fishes', 'https://www.metmuseum.org/art/collection/search/54756'])
A('MET45214', 'Whose Sleeves?', 'Richly patterned robes are draped over a black lacquer rack against a ground of gold.\nThis Japanese screen of the early seventeenth century belongs to a type called Tagasode, meaning whose sleeves. No one is shown, yet the discarded garments invite the viewer to imagine the person who wore them.', [
    sp(0.285, 0.194, 0.07, 'Folded robe', 'A geometric pattern covers the garment hanging at the left of the rack.'),
    sp(0.539, 0.432, 0.07, 'Hanging silks', 'Dark fabrics with painted landscapes and leaves fall from the lower bar.'),
    sp(0.285, 0.906, 0.06, 'Rack foot', 'A curved black base with gilt fittings holds the stand steady.'),
], ['Metropolitan Museum of Art: Whose Sleeves?', 'https://www.metmuseum.org/art/collection/search/45214'])
A('MET35969', 'Parrot on a Pear Branch', 'A rose coloured parrot with a long tail perches on a crooked branch of pale blossoms.\nJin Zunnian signed this Chinese hanging scroll in 1732. The bird and flowers are painted with precise detail on warm silk, leaving generous space so that the branch seems to reach gently across the air.', [
    sp(0.362, 0.301, 0.07, 'Parrot', 'The bird turns its curved beak and lets its slender tail hang down.'),
    sp(0.157, 0.501, 0.08, 'Pear blossom', 'Clusters of white flowers and small leaves decorate the winding twigs.'),
    sp(0.053, 0.785, 0.05, 'Inscription', 'A short column of characters records the artist and the date.'),
], ['Metropolitan Museum of Art: Parrot on a Pear Branch', 'https://www.metmuseum.org/art/collection/search/35969'])
A('MET45396', 'Painting the Eyes on a Snow Rabbit', 'Two women and a child put the finishing touches to a rabbit made of snow on a veranda.\nIsoda Koryusai, a designer of woodblock prints who also painted, made this scroll around 1780. Snow covered bamboo behind the group contrasts with the bright patterns of their winter clothes. Small touches give it lasting charm.', [
    sp(0.778, 0.526, 0.07, 'Standing woman', 'She watches from above in a long green robe with a red sash.'),
    sp(0.486, 0.719, 0.07, 'Snow rabbit', 'A round white rabbit sits on a tray held by the little child.'),
    sp(0.458, 0.387, 0.08, 'Snowy bamboo', 'Thick white drifts bend the leaves in the garden beyond the veranda.'),
], ['Metropolitan Museum of Art: Painting the Eyes on a Snow Rabbit', 'https://www.metmuseum.org/art/collection/search/45396'])
A('MET51410', 'Flowers and Bees', 'Sprays of daisies and pinks grow across a fan while bees hover in the open air.\nThis eighteenth century Chinese painting, mounted as an album leaf, is by an unidentified artist. Tiny wings and serrated leaves are rendered with patience, inviting the eye to move slowly over the warm silk.', [
    sp(0.51, 0.595, 0.09, 'Open flowers', 'Pink fringed flowers and small white daisies open among the foliage.'),
    sp(0.233, 0.399, 0.05, 'Bee', 'A small insect with spread wings flies toward the flowering stems.'),
    sp(0.799, 0.605, 0.08, 'Leaves and stems', 'Dense dark green leaves arch across the right side of the fan.'),
], ['Metropolitan Museum of Art: Flowers and Bees', 'https://www.metmuseum.org/art/collection/search/51410'])
A('MET44638', 'Viewing Plum Blossoms by Moonlight', "A scholar sits on a rocky ledge and gazes across twisting plum branches toward the moon.\nMa Yuan was a celebrated court painter of the Southern Song. He places the weight of the scene to one side and leaves wide mist, so that the small figure's quiet contemplation seems to fill the evening.", [
    sp(0.203, 0.675, 0.07, 'Scholar', 'A seated man in pale robes looks up while a servant waits behind.'),
    sp(0.549, 0.544, 0.1, 'Plum tree', 'Angular black branches zigzag boldly into the empty grey sky.'),
    sp(0.842, 0.414, 0.05, 'Moon', 'A small warm disc hangs low in the mist at the right.'),
], ['Metropolitan Museum of Art: Viewing Plum Blossoms by Moonlight', 'https://www.metmuseum.org/art/collection/search/44638'])
A('MET51835', 'A Guardian King', 'A guardian king with glaring eyes sits enthroned among billowing golden clouds.\nThe unidentified Chinese painter uses brilliant red, green and blue for the armour and flowing scarves. A small monk appears in a round halo above, and the whole image would have served as a protective presence in a temple.', [
    sp(0.522, 0.360, 0.07, 'Fierce face', 'Wide eyes and a bristling beard give the guardian his stern power.'),
    sp(0.500, 0.147, 0.05, 'Small monk', 'A tiny seated figure floats in a green disc above the king.'),
    sp(0.194, 0.641, 0.08, 'Cloud scrolls', 'Curling tan clouds swirl around the throne on every side.'),
], ['Metropolitan Museum of Art: A Guardian King', 'https://www.metmuseum.org/art/collection/search/51835'])
A('MET51896', 'Flowers and Narrow Leaves', 'Long blades fan out from a bulb, with small white blooms and one orange lily among columns of brushed writing.\nThis leaf from a Chinese album dated 1740 joins painting and poetry. The lively calligraphy is as much a part of the design as the plants, each echoing the rhythm of the other.', [
    sp(0.755, 0.241, 0.07, 'Orange lily', 'A single blossom with long curling petals glows at the top right.'),
    sp(0.508, 0.34, 0.07, 'White blooms', 'Little flowers with yellow centres cluster on their slender stalks.'),
    sp(0.203, 0.277, 0.09, 'Poem', 'Strong black characters run down the left in quick vertical columns.'),
], ['Metropolitan Museum of Art: Flowers and Narrow Leaves', 'https://www.metmuseum.org/art/collection/search/51896'])
A('MET51543', 'Peony Flower and Leaves', 'A full pink peony and two tight buds rise on leafy stems within a rounded frame.\nThe unidentified Chinese painter shades each petal softly and lets the dark silk make the bloom shine. Peonies stood for wealth and honour, and a single branch could carry that good wish. Every detail repays patient looking.', [
    sp(0.273, 0.393, 0.09, 'Full bloom', 'Dozens of pale pink petals open in a dense, heavy head.'),
    sp(0.677, 0.177, 0.06, 'Bud', 'A round closed flower waits at the top of its green stem.'),
    sp(0.597, 0.533, 0.08, 'Green foliage', 'Deep green blades with fine veins spread beneath the flowers.'),
], ['Metropolitan Museum of Art: Peony Flower and Leaves', 'https://www.metmuseum.org/art/collection/search/51543'])
A('MET51858', 'Landscape with Autumn Foliage', "A fisherman's boat drifts on a broad river below rocky banks where red leaves stand out among bare trees.\nThe album leaf is attributed to Shen Zhou, founder of the Wu school of scholar painting. Dry, confident strokes build hills and water, and a few touches of colour announce the season.", [
    sp(0.305, 0.746, 0.06, 'Boat', 'A small covered craft carries a figure across the still pale water.'),
    sp(0.651, 0.591, 0.08, 'Red leaves', 'Bright foliage beside a pavilion gives the quiet scene its autumn warmth.'),
    sp(0.285, 0.187, 0.09, 'Far hills', 'Low mountains roll along the horizon in soft grey washes.'),
], ['Metropolitan Museum of Art: Landscape with Autumn Foliage', 'https://www.metmuseum.org/art/collection/search/51858'])
A('MET54671', 'Birds and Flowers', 'Two small brown birds sit close together on a slim branch beneath trailing blue blossoms and feathery leaves.\nWatanabe Seitei painted this album leaf around 1887. Colour is laid on in wet, transparent touches without hard outlines, giving the plants an airy freshness against the open silk. Its quiet design holds the eye.', [
    sp(0.392, 0.595, 0.08, 'Pair of birds', 'The companions huddle side by side and look in the same direction.'),
    sp(0.247, 0.799, 0.08, 'Blue blossoms', 'Hanging clusters of small flowers cascade down the left edge.'),
    sp(0.503, 0.390, 0.07, 'Feathery leaves', 'Fine leaflets spread along the stems in soft shades of green.'),
], ['Metropolitan Museum of Art: Birds and Flowers', 'https://www.metmuseum.org/art/collection/search/54671'])
A('MET54740', 'Carp Swimming', 'Two large carp circle each other in misty water, while smaller shapes fade into the depths.\nWatanabe Seitei painted this leaf around 1887, using the faintest tones of ink on silk. Scales, fins and whiskers emerge gently, and the carp, a symbol of perseverance, seems to move before the eyes.', [
    sp(0.607, 0.303, 0.1, 'Upper carp', 'The fish bends its broad back and dives toward its companion.'),
    sp(0.345, 0.668, 0.09, 'Lower carp', 'Its partner turns upward with round eye and finely drawn scales.'),
    sp(0.841, 0.743, 0.04, "Painter's mark", 'A short signature and seal are tucked close to the right.'),
], ['Metropolitan Museum of Art: Carp Swimming', 'https://www.metmuseum.org/art/collection/search/54740'])
A('MET51416', 'Women and Children in a Garden', 'Women gather around a table on a raised terrace while others climb the stairs above a lotus pond.\nThis Chinese handscroll by an unidentified painter shows leisure in an elegant garden. Fine ruled lines build the woodwork, and a drooping willow and broad lotus leaves set the summer scene. Small touches give it lasting charm.', [
    sp(0.712, 0.296, 0.09, 'Terrace table', 'A group of women sit and lean over a red topped table.'),
    sp(0.295, 0.643, 0.09, 'On the stairs', 'Figures and a small child make their way up beside the railing.'),
    sp(0.773, 0.852, 0.07, 'Lotus pond', 'Round leaves and pink flowers cover the water below the terrace.'),
], ['Metropolitan Museum of Art: Women and Children in a Garden', 'https://www.metmuseum.org/art/collection/search/51416'])
A('MET45771', 'Standing Beauty', "A woman turns gracefully in a sweeping black robe lined with red and white.\nKondo Katsunobu painted this hanging scroll in eighteenth century Japan, following the fashion for single figures of stylish beauties. The robe's painted panels of writing and the striped sash make clothing the true subject. Its quiet design holds the eye.", [
    sp(0.462, 0.183, 0.06, 'Face', 'A pale face and neatly coiled black hair are seen in profile.'),
    sp(0.372, 0.447, 0.08, 'Striped sash', 'A broad banded obi in soft orange wraps the middle of the figure.'),
    sp(0.529, 0.867, 0.08, 'Trailing hem', 'The long robe pools around the feet, covered in small written panels.'),
], ['Metropolitan Museum of Art: Standing Beauty', 'https://www.metmuseum.org/art/collection/search/45771'])

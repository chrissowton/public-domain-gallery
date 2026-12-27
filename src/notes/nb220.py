# Batch 220: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA149142', 'Moonlit Village beneath Wooded Hills', 'Gnarled trees shelter a cluster of roofs below rounded hills, where a temple crowns the highest ridge.\nKano Chikanobu, a painter of the official Kano school, imagined a Chinese landscape here around 1700. A faint moon, a small boat and soft washes on dark silk give the scene an evening hush.', [
    sp(0.312, 0.215, 0.07, 'Hilltop temple', 'A small pagoda and pines stand out along the crest of the far hill.'),
    sp(0.498, 0.562, 0.09, 'Twisted tree', 'A broad crown of leaves spreads from a bending trunk in the middle.'),
    sp(0.333, 0.922, 0.06, 'Boat', 'A tiny craft rests on the water near the reeds at the shore.'),
], ['Cleveland Museum of Art: Moonlit Village beneath Wooded Hills', 'https://clevelandart.org/art/1977.66'])
A('CMA152456', 'Goose on a Rock among Reeds', 'A goose stands on a rounded rock with its beak open, while tall reed leaves sweep up behind it.\nThis unsigned Japanese painting of the seventeenth century relies on ink alone. Careful barring on the wings contrasts with the quick, wet strokes used for stone, water and plants. The bird fills the scroll with life.', [
    sp(0.389, 0.470, 0.05, 'Calling head', 'The raised head and parted beak suggest a loud call to others.'),
    sp(0.650, 0.702, 0.08, 'Wing', 'Patterned feathers are built from layered dabs of darker ink.'),
    sp(0.679, 0.279, 0.09, 'Reeds', 'Long narrow leaves arc across the upper part of the scroll.'),
], ['Cleveland Museum of Art: Goose on a Rock among Reeds', 'https://clevelandart.org/art/1985.282'])
A('CMA156786', 'Summer Flowers', 'White hydrangea rises above orange lantern fruit and the round leaves of a trailing greenbrier.\nKitagawa Sosetsu worked in the mid seventeenth century. He let colour and ink drip into still wet paint, so that the leaves mottle and pool in a soft, natural way. Each plant marks the warm season in turn.', [
    sp(0.471, 0.193, 0.08, 'Hydrangea', 'Dense heads of small white blossoms crown the tallest stem.'),
    sp(0.715, 0.692, 0.07, 'Lantern fruit', 'Bright orange pods dangle in a loose group at lower right.'),
    sp(0.389, 0.894, 0.06, 'Mottled leaf', 'A broad leaf shows pale and dark tones blended together.'),
], ['Cleveland Museum of Art: Summer Flowers', 'https://clevelandart.org/art/1992.380'])
A('CMA145423', 'Puppies, Sparrows and Chrysanthemums', 'A plump white puppy crouches near flowering chrysanthemums while sparrows flit around bare bamboo stems.\nNagasawa Rosetsu painted this in the early 1790s for a sliding door inside a building. A few light lines are enough to make the puppy, leaving wide paper as open air. The mood is light and playful, caught in a single quick moment.', [
    sp(0.673, 0.766, 0.07, 'Puppy', 'Soft outlines shape a round young dog looking up toward the birds.'),
    sp(0.626, 0.418, 0.08, 'Sparrows', 'Two birds dart and turn in the space above the puppy.'),
    sp(0.223, 0.819, 0.09, 'Chrysanthemums', 'Clusters of small blooms spill in from the lower left edge.'),
], ['Cleveland Museum of Art: Puppies, Sparrows and Chrysanthemums', 'https://clevelandart.org/art/1970.71.3'])
A('CMA79587', 'Su Dongpo Riding a Donkey', 'A man in a broad hat sits on a skittish donkey beneath the faint needles of a pine.\nReietsu painted this around 1600. The subject is the Chinese poet Su Shi, often called Su Dongpo, who was sent into exile. Loose grey washes and sharp dark lines make the animal prance.', [
    sp(0.508, 0.414, 0.06, 'Broad hat', 'A wide brimmed hat shades the bearded face of the rider.'),
    sp(0.714, 0.701, 0.08, 'Donkey', 'The animal ducks its head and lifts a hoof with lively energy.'),
    sp(0.242, 0.244, 0.09, 'Pine needles', 'Delicate strokes suggest branches that almost dissolve into the paper.'),
], ['Cleveland Museum of Art: Su Dongpo Riding a Donkey', 'https://clevelandart.org/art/2015.479'])
A('CMA153229', 'Peafowl and Phoenixes', "Brilliant birds gather beneath paulownia trees and tall bamboo across a shining gold ground.\nThese two folding screens, attributed to Tosa Mitsuyoshi, date from the late sixteenth century. Phoenixes were said to appear under a virtuous ruler and to feed on bamboo, while peafowl enjoy one another's company. Gold leaf makes the whole setting glow.", [
    sp(0.671, 0.292, 0.08, 'Phoenixes', 'Spreading tails and raised wings mark the mythical birds in the upper screen.'),
    sp(0.386, 0.791, 0.07, 'Peacock', 'A great bird opens its wings beside its companion on the lower screen.'),
    sp(0.163, 0.726, 0.08, 'Bamboo', 'Straight green stems divide the gold into tall open spaces.'),
], ['Cleveland Museum of Art: Peafowl and Phoenixes', 'https://clevelandart.org/art/1986.2'])
A('CMA156872', 'Long-Tailed Bird on a Snowy Branch', "A bird with a very long tail rests on a snow covered limb beneath drooping willow twigs.\nKano Tan'yu painted this scroll in 1661 as one of a set of three. Snow is formed by leaving the silk pale against a darker wash, which makes the winter air feel heavy.", [
    sp(0.649, 0.511, 0.05, 'Bird', 'The hooked beak turns to the side above a spotted breast.'),
    sp(0.677, 0.755, 0.06, 'Long tail', 'Fine green grey feathers stream far downward past the snowy branch.'),
    sp(0.401, 0.320, 0.09, 'Willow', 'Thin frosted willow twigs hang in graceful loops from above.'),
], ['Cleveland Museum of Art: Long-Tailed Bird on a Snowy Branch', 'https://clevelandart.org/art/1992.80.3'])
A('CMA151224', 'Banana Plant and Chrysanthemums', 'Tall banana leaves fan out over small chrysanthemums painted in touches of pale blue and brown.\nTsubaki Chinzan made this scroll in the first half of the nineteenth century. Wet grey strokes follow the split edges of each great leaf, giving the plant a breezy, cool presence. A few light touches suffice.', [
    sp(0.591, 0.120, 0.08, 'Great leaves', 'Broad torn blades arch and cross near the top of the scroll.'),
    sp(0.591, 0.702, 0.05, 'Chrysanthemum', 'A spiky brown bloom opens wide beside the slender banana stalks.'),
    sp(0.814, 0.490, 0.05, 'Signature', "Black characters and red seals record the artist's name and season."),
], ['Cleveland Museum of Art: Banana Plant and Chrysanthemums', 'https://clevelandart.org/art/1983.113'])
A('CMA154909', 'Wolf Howling in a Mountain Valley', 'A wolf lifts its head to howl beside a stand of tall cedars fading into mist.\nYoshimura Horyu, born in Osaka, painted this scroll in 1912. Graded ink washes create depth among the trunks, and the finely brushed fur sets the animal apart from the hazy forest behind. The long howl seems to echo through the damp, silent valley.', [
    sp(0.224, 0.660, 0.05, 'Howling head', 'The open jaws point upward as the wolf calls into the valley.'),
    sp(0.589, 0.778, 0.06, 'Body', 'Smooth shading and fine hairs model the lean, alert animal.'),
    sp(0.558, 0.182, 0.08, 'Cedar boughs', 'Dark needles spread across the pale trunks high above the wolf.'),
], ['Cleveland Museum of Art: Wolf Howling in a Mountain Valley', 'https://clevelandart.org/art/1989.474'])
A('CMA86097', 'Kanzan Holding a Scroll', 'A grinning figure with tousled hair holds up an open scroll in front of his face.\nKanzan was a legendary Chinese recluse and poet much loved in Zen circles. Unpo Shuku painted him in the fifteenth century, joining thin pale outlines with a few rich patches of ink. His delight is easy to share.', [
    sp(0.538, 0.449, 0.07, 'Smiling face', 'Wide cheeks and a broad grin peer over the top of the paper.'),
    sp(0.584, 0.491, 0.08, 'Scroll', 'The blank sheet of paper stretches wide between both raised hands.'),
    sp(0.584, 0.695, 0.08, 'Robe', "Dark washes and loose lines suggest worn and ragged monk's clothing."),
], ['Cleveland Museum of Art: Kanzan Holding a Scroll', 'https://clevelandart.org/art/2015.499'])
A('CMA148382', 'Plum Blossoms, Bamboo and Orchid', 'An old plum tree twists above a tall rock, young bamboo and a tuft of orchid leaves.\nYamamoto Baiitsu painted this in 1834, bringing together three of the plants that Chinese tradition calls the Four Gentlemen. Fine ink work covers the silk with countless blossoms. The tall format suits the climbing branches and gives them room.', [
    sp(0.450, 0.246, 0.1, 'Plum branches', 'Crooked limbs loaded with small flowers reach across the sky.'),
    sp(0.361, 0.702, 0.07, 'Rock', 'A weathered upright stone anchors the lower part of the view.'),
    sp(0.585, 0.936, 0.06, 'Orchid', 'Long curving leaves sweep out gracefully near the bottom edge.'),
], ['Cleveland Museum of Art: Plum Blossoms, Bamboo and Orchid', 'https://clevelandart.org/art/1975.93'])
A('CMA152407', 'Hawk on a Loquat Branch', 'A hawk with barred feathers perches on a branch and turns a keen eye to the side.\nFujiwara Masayoshi worked in the middle of the sixteenth century. Crisp detail on the bird stands against soft washes for distant peaks, giving the hunter a commanding presence. The bird seems ready to spring from its perch at any moment.', [
    sp(0.818, 0.659, 0.04, 'Sharp eye', 'A bright eye and hooked beak give the bird an intent look.'),
    sp(0.417, 0.628, 0.07, 'Barred plumage', "Regular dark bands mark the hawk's folded wing and long tail."),
    sp(0.531, 0.098, 0.08, 'Distant peaks', 'Pale mountains crowned with dark pines rise far behind the bird.'),
], ['Cleveland Museum of Art: Hawk on a Loquat Branch', 'https://clevelandart.org/art/1985.245'])
A('CMA151007', 'Portrait of the Monk Seigen', 'A shaven headed monk in a white robe is drawn with frank attention to every mark on his skin.\nThis Japanese study, made after an earlier portrait, records the monk Seigen, who lived from 1162 to 1231. Firm black lines define the robe, and light colour warms the face. His look is direct.', [
    sp(0.457, 0.301, 0.08, 'Face', 'Heavy lids, a small beard and freckled skin make the likeness feel individual.'),
    sp(0.467, 0.755, 0.08, 'Robe', 'Sweeping black outlines describe the crossed collar with great economy.'),
    sp(0.887, 0.351, 0.09, 'Inscription', 'Columns of brushed writing at the right identify the seated monk.'),
], ['Cleveland Museum of Art: Portrait of the Monk Seigen', 'https://clevelandart.org/art/1982.55'])
A('CMA159741', 'View of the Xiao and Xiang Rivers', 'Wind shaped pines lean over a rocky shore while small boats cross a wide, calm water.\nKenkō Shokei painted this in the late fifteenth century on the famous theme of eight views of the Xiao and Xiang rivers in China. Travellers and a gatehouse add quiet life. The scene feels calm and spacious.', [
    sp(0.227, 0.474, 0.07, 'Gatehouse', 'A tiled roof peeps out from the foot of the cliff.'),
    sp(0.738, 0.232, 0.08, 'Boats', 'Slender craft glide in a row across the open water.'),
    sp(0.592, 0.572, 0.09, 'Pines', 'Flat layered crowns lean sideways on the point of land.'),
], ['Cleveland Museum of Art: View of the Xiao and Xiang Rivers', 'https://clevelandart.org/art/1997.113'])
A('CMA159739', 'Snow Landscape', "White peaks rise into a grey sky above trees laden with snow and a sheltered retreat.\nYosa Buson, a poet as well as a painter, made this in the mid 1770s. A warm undertone glows through the cold greys, and small red touches mark the scholar's house. Birds drop toward the trees as evening nears.", [
    sp(0.675, 0.657, 0.06, 'Retreat', 'A roofed house with a hint of red nestles among the trees.'),
    sp(0.416, 0.198, 0.09, 'Peaks', 'Tall snowy summits are left pale against the darkened sky.'),
    sp(0.39, 0.803, 0.1, 'Snowy trees', 'Knotted branches speckled with white crowd the whole lower slope.'),
], ['Cleveland Museum of Art: Snow Landscape', 'https://clevelandart.org/art/1997.111'])
A('CMA90080', 'Mooring a Boat at Evening', 'A small figure ties up a boat beneath weeping willows, with misty pinnacles rising beyond.\nKannan, a little known painter of eastern Japan, worked in the mid sixteenth century. The hushed mood recalls the theme of night rain over the Xiao and Xiang rivers. Mist and bare paper do much of the work, leaving the rest to the imagination.', [
    sp(0.310, 0.907, 0.06, 'Boat', 'A covered craft with a mast lies close to the bank.'),
    sp(0.699, 0.779, 0.09, 'Willow', 'Fine drooping strokes make the foliage seem heavy with damp.'),
    sp(0.273, 0.396, 0.08, 'Pinnacles', 'Ghostly rock towers emerge from the haze on the left.'),
], ['Cleveland Museum of Art: Mooring a Boat at Evening', 'https://clevelandart.org/art/2015.474'])
A('CMA156871', 'A Sage with a Tiger', "An aged holy man leans on a staff while a tiger walks quietly at his side.\nKano Tan'yu painted this figure in 1661. Broad, confident strokes shape the loose robe, while finer lines describe the old face, and the great cat appears as tame as a dog. Such sages were favourite Zen subjects.", [
    sp(0.469, 0.437, 0.06, 'Aged face', 'Long brows and a bowed head convey patience and age.'),
    sp(0.250, 0.703, 0.08, 'Tiger', 'The striped beast lowers its head and keeps close to its master.'),
    sp(0.418, 0.328, 0.07, 'Staff', 'A tall knobbed stick supports the figure and rises above his head.'),
], ['Cleveland Museum of Art: A Sage with a Tiger', 'https://clevelandart.org/art/1992.80.2'])
A('CMA152426', 'Beauty in a Boat on the Sumida River', 'A woman in a blue robe with red trim stands in a boat and shades her face with a fan.\nChobunsai Eishi painted this about 1801 to 1804. The Sumida was a favourite escape from summer heat in Edo, and the gate of a riverside shrine shows in the distance.', [
    sp(0.354, 0.409, 0.05, 'Fan', 'A white folding fan lifts to screen the sun from her eyes.'),
    sp(0.542, 0.608, 0.07, 'Blue robe', 'Long fabric with a red lining ripples in the river breeze.'),
    sp(0.385, 0.822, 0.08, 'Boat', 'The pointed prow of the craft cuts across small curling waves.'),
], ['Cleveland Museum of Art: Beauty in a Boat on the Sumida River', 'https://clevelandart.org/art/1985.254'])
A('CMA79588', 'Scholar Travelling to a Mountain Temple', 'Travellers cross a bridge toward a temple perched among pines on a steep crag above the water.\nKano Hidemasa painted this in the late sixteenth century. A winding stair and a thin waterfall lead the eye upward, with soft peaks fading into the sky behind. The journey up the mountain invites the viewer to take it step by step.', [
    sp(0.394, 0.362, 0.07, 'Temple', 'Tiered roofs rise among the trees near the top of the crag.'),
    sp(0.306, 0.905, 0.06, 'Travellers', 'Two small figures make their way along the path below.'),
    sp(0.628, 0.778, 0.07, 'Waterfall', 'A narrow stream spills down the face of the rock.'),
], ['Cleveland Museum of Art: Scholar Travelling to a Mountain Temple', 'https://clevelandart.org/art/2015.480'])
A('CMA153355', 'Village by the Water in Early Spring', 'Bare and budding trees crowd a shore beside quiet cottages, with a still expanse of water beyond.\nZhai Dakun painted this album leaf in 1775 on silk. The verse at the upper right speaks of homes beside the water, and fine strokes build the tangle of branches. Spring seems just about to begin.', [
    sp(0.278, 0.840, 0.07, 'Cottage gate', 'A small opening among the trees invites a visitor inside.'),
    sp(0.925, 0.840, 0.07, 'Pavilion', 'An open roofed shelter looks out quietly over the broad river.'),
    sp(0.791, 0.152, 0.1, 'Verse', 'A poem and seals are written across the upper right.'),
], ['Cleveland Museum of Art: Village by the Water in Early Spring', 'https://clevelandart.org/art/1986.49.7'])
A('CMA142572', 'Mountain across the Water', 'A broad mountain with a green summit rises beyond mist, with pale boulders and small trees in front.\nThis album leaf by Shitao belongs to a set recalling the Qinhuai River at Nanjing. Wet washes and crisp outlines show the freedom for which he was admired. Much of the paper is left open for water and air.', [
    sp(0.748, 0.305, 0.09, 'Summit', 'A touch of green and ochre colours the distant peak.'),
    sp(0.441, 0.897, 0.1, 'Boulders', 'Rounded rocks are piled in the foreground with firm dark outlines.'),
    sp(0.112, 0.141, 0.06, 'Signature', 'Large characters and red seals stand at the upper left.'),
], ['Cleveland Museum of Art: Mountain across the Water', 'https://clevelandart.org/art/1966.31.1'])
A('CMA173718', 'Pavilion beneath Spreading Trees', 'An elaborate pavilion stands on a rocky terrace under the boughs of an old, twisting tree.\nThis Chinese painting dates from the Song dynasty. Ruled lines describe the tiled roof and railings with great exactness, in contrast to the free, leafy mass above and the faint cliffs behind. The building seems a place made for quiet looking.', [
    sp(0.498, 0.59, 0.09, 'Roof', 'A tiled roof with upturned eaves and a finial crowns the building.'),
    sp(0.193, 0.333, 0.1, 'Old tree', 'A rugged trunk and dense leaves frame the left side.'),
    sp(0.498, 0.731, 0.06, 'Figures', 'Small people can be glimpsed standing between the red painted columns.'),
], ['Cleveland Museum of Art: Pavilion beneath Spreading Trees', 'https://clevelandart.org/art/1915.705'])
A('CMA160731', 'Mount Changchao', 'A wide plain of water and fields stretches from a wooded foreshore to a far pagoda.\nSong Xu painted this view around 1588 for an album of scenic places near Lake Tai, at a time when travel to such sites was much enjoyed. Tiny boats give the measure of distance.', [
    sp(0.373, 0.633, 0.08, 'Temple halls', 'Red walls and grey roofs sit among the trees on the shore.'),
    sp(0.560, 0.090, 0.04, 'Pagoda', 'A slender tower marks the far horizon beyond the wide plain.'),
    sp(0.853, 0.859, 0.05, 'Boat', 'A small vessel carries several passengers across the near water.'),
], ['Cleveland Museum of Art: Mount Changchao', 'https://clevelandart.org/art/1998.78.16'])
A('CMA159729', 'Mountain Village in Summer', 'Dense wooded ridges climb in folds above a stream, with houses tucked among the trees.\nWang Shimin painted this scroll in 1659. He was a leading scholar painter who studied older masters closely, and here builds the mountains from patient layers of dry brushwork. The eye climbs slowly from the water up to the far summit, pausing at each hollow.', [
    sp(0.401, 0.210, 0.08, 'Main peak', 'The rounded summit gathers all the lesser ridges below it.'),
    sp(0.423, 0.670, 0.07, 'Village', 'Small roofs shelter in the folds of the lower hills.'),
    sp(0.738, 0.841, 0.08, 'Tall trees', 'A stand of slim trunks rises up beside the winding stream.'),
], ['Cleveland Museum of Art: Mountain Village in Summer', 'https://clevelandart.org/art/1997.104'])
A('CMA142573', 'A Pine beside a Mountain Cottage', 'A tall pine leans across a hut where someone sits, with craggy slopes crowding behind.\nShitao made this album leaf as part of a set recalling the Qinhuai River. Soft rose and blue washes, dotted accents and restless lines give the hills a sense of movement. The colour is light and the mood fresh, like a remembered visit.', [
    sp(0.892, 0.448, 0.09, 'Pine', 'A dark flat crown tops the slender trunk as it bends.'),
    sp(0.836, 0.897, 0.06, 'Cottage', 'A thatched roof shelters a small seated figure inside the hut.'),
    sp(0.387, 0.948, 0.06, 'Path', 'A curving track with a bridge leads in from the foreground.'),
], ['Cleveland Museum of Art: A Pine beside a Mountain Cottage', 'https://clevelandart.org/art/1966.31.2'])
A('CMA149628', 'Looking for a Monastery in Misty Mountains', 'Steep peaks and a waterfall rise above bands of cloud, while walkers cross a bridge far below.\nChen Chun, a painter and calligrapher of the Ming dynasty, built this view from soft wet dabs of ink. The poem at the top adds to the dreamlike air. The climb feels long.', [
    sp(0.362, 0.153, 0.08, 'Peaks', 'Rounded pillars of stone tower high above the drifting cloud.'),
    sp(0.206, 0.950, 0.05, 'Bridge', 'Two small figures pause on the crossing near the bottom.'),
    sp(0.781, 0.777, 0.09, 'Trees', 'A tall group of leafy trees fills the near foreground.'),
], ['Cleveland Museum of Art: Looking for a Monastery in Misty Mountains', 'https://clevelandart.org/art/1979.28'])
A('CMA152553', 'Birds on an Autumn Inlet', 'Birds settle and fly over a quiet inlet framed by bamboo and bare branches on a round fan.\nThis Chinese painting of about 1200 comes from the Southern Song dynasty. The small scene is weighted to the right, leaving open water and air that invite a slow look. Autumn leaves add a little colour.', [
    sp(0.289, 0.206, 0.04, 'Flying bird', 'A single bird beats its wings high on the left.'),
    sp(0.260, 0.764, 0.06, 'Waterbirds', 'A pair rest together on the water near the shore.'),
    sp(0.742, 0.436, 0.09, 'Bamboo and branches', 'Fine leaves and bare twigs lean in from the right.'),
], ['Cleveland Museum of Art: Birds on an Autumn Inlet', 'https://clevelandart.org/art/1985.369'])
A('CMA137712', 'The Parrot Addresses Khujasta', 'A woman in a blue bodice and green skirt stands in a courtyard facing a parrot on its perch.\nThis Mughal page of about 1560 belongs to the Tales of a Parrot, made at the court of Akbar. Each night the bird delays Khujasta from leaving by telling another story.', [
    sp(0.418, 0.202, 0.05, 'Khujasta', 'She raises her face toward the bird as she speaks.'),
    sp(0.681, 0.219, 0.05, 'Parrot', 'The green storyteller sits upright on a small wooden stand.'),
    sp(0.507, 0.71, 0.11, 'Text', 'Lines of Persian script fill the lower half of the page.'),
], ['Cleveland Museum of Art: The Parrot Addresses Khujasta', 'https://clevelandart.org/art/1962.279.268.a'])
A('CMA146190', 'Krishna Reaching for the Moon', "A blue skinned child stretches from his mother's lap as women gather round a tray of water.\nThis Pahari painting of about 1820 shows the infant Krishna asking for the moon. His mother offers its reflection in the water, while the real crescent hangs above and cattle rest nearby. The women pause to watch.", [
    sp(0.343, 0.596, 0.07, 'Child and mother', 'The little figure in her arms reaches out with eager attention.'),
    sp(0.604, 0.720, 0.05, 'Moon in water', 'A pale crescent seems to float inside the dark round tray.'),
    sp(0.404, 0.088, 0.04, 'Crescent', 'The new moon shines in the blue sky above the wall.'),
], ['Cleveland Museum of Art: Krishna Reaching for the Moon', 'https://clevelandart.org/art/1971.80'])
A('CMA170869', 'Holi on a Moonlit Terrace', 'A prince and the women of the palace play at Holi on a terrace beneath a full moon.\nPainted in the Farrukhabad manner around 1760, the scene sets pale pink and yellow dress against a dark night. Candles, a gold pavilion and a gleaming river frame the merriment. Joy fills the night.', [
    sp(0.513, 0.029, 0.03, 'Full moon', 'A bright disc hangs in the night above the cloud.'),
    sp(0.505, 0.279, 0.09, 'Pavilion', 'A golden open sided structure stands beyond the terrace railing.'),
    sp(0.341, 0.578, 0.07, 'Revellers', 'The prince and a companion lean together as they play.'),
], ['Cleveland Museum of Art: Holi on a Moonlit Terrace', 'https://clevelandart.org/art/2013.342.a'])
A('CMA95097', 'Wild Geese and Reeds', 'Geese descend through the air to join others feeding in a marsh thick with reeds.\nThis Korean hanging scroll of the Joseon dynasty shows the birds in different activities from top to bottom. Brisk ink strokes make the grasses bristle around their pale bodies. The tall shape lets the flight unfold from sky to shore.', [
    sp(0.476, 0.146, 0.05, 'Descending goose', 'A bird with spread wings drops from the top of the scroll.'),
    sp(0.413, 0.449, 0.06, 'Gliding bird', 'Another goose swoops low on its way to the water.'),
    sp(0.508, 0.877, 0.09, 'Flock', 'A group gathers among the reeds to rest and feed.'),
], ['Cleveland Museum of Art: Wild Geese and Reeds', 'https://clevelandart.org/art/1915.631'])

# Batch 214: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET61725', 'Initiation Card with an Armoured Figure', 'A blue-faced figure in blue scale armour strides across a lotus base, holding a wheel and a long spear.\nSmall cards like this one were painted in Tibet in the early fifteenth century for use in initiation rituals. A red halo and dark blue border make the tiny figure blaze. The paint has worn at the edges from handling.', [
    sp(0.483, 0.209, 0.08, 'Blue face', 'The calm blue face wears a tall pointed headdress above the armour.'),
    sp(0.681, 0.24, 0.08, 'Wheel', 'A spoked wheel is held up beside the shoulder like a shield.'),
    sp(0.522, 0.845, 0.09, 'Lotus base', 'Large rose coloured petals carry the figure above the painted ground.'),
], ['Metropolitan Museum of Art: Initiation Card with an Armoured Figure', 'https://www.metmuseum.org/art/collection/search/61725'])
A('MET45668', 'Puppies Playing beside a Palm Tree and Garden Rock', 'A long-haired mother dog rests on the ground while three puppies tumble and scamper around her.\nAn unidentified Chinese painter made this album leaf on silk in the fifteenth century. The soft black and white coat is brushed hair by hair, and a pitted garden rock and fan palm frame a peaceful moment of family life.', [
    sp(0.511, 0.637, 0.1, 'Mother dog', 'She lies at ease with her head raised, watching the young ones.'),
    sp(0.37, 0.789, 0.08, 'Wrestling pair', 'Two puppies roll together in play on the bare ground before her.'),
    sp(0.217, 0.25, 0.1, 'Palm fronds', 'Sharp fan shaped leaves spread above the weathered garden rock.'),
], ['Metropolitan Museum of Art: Puppies Playing beside a Palm Tree and Garden Rock', 'https://www.metmuseum.org/art/collection/search/45668'])
A('MET737741', 'Gentlewoman at a Window', 'A young woman looks out from the window of a white house, half hidden among flowering spring trees.\nHu Xigui painted this album leaf in 1882. Thin washes and open paper give the garden a quiet, airy feeling, while lines of poetry along the side invite the viewer to read her thoughts. The mood is gentle and wistful.', [
    sp(0.677, 0.634, 0.06, 'Woman', 'She leans at the open window with her eyes on the garden.'),
    sp(0.343, 0.399, 0.11, 'Spring trees', 'Slender trunks rise with fine leaves and dabs of pale blossom.'),
    sp(0.222, 0.786, 0.07, 'Round gate', 'An arched wooden door closes the garden wall at the left.'),
], ['Metropolitan Museum of Art: Gentlewoman at a Window', 'https://www.metmuseum.org/art/collection/search/737741'])
A('MET51585', 'Canonization Scroll of Li Zhong', 'A procession of immortals and officials in flowing robes advances through bands of red and blue cloud.\nThis Chinese handscroll carries a colophon dated 1641 and records a ceremony honouring Li Zhong. Gold, red and azure figures stand out against the warm silk, and dragons coil along the decorated border that frames the heavenly gathering.', [
    sp(0.437, 0.597, 0.07, 'Robed immortals', 'A solemn group with haloes stands close together at the centre.'),
    sp(0.62, 0.597, 0.07, 'Riding figure', 'A bearded dignitary sits upon a dark beast wreathed in vapour.'),
    sp(0.732, 0.22, 0.07, 'Clouds', 'Curling scrolls of red and blue cloud roll across the upper edge.'),
], ['Metropolitan Museum of Art: Canonization Scroll of Li Zhong', 'https://www.metmuseum.org/art/collection/search/51585'])
A('MET49457', 'Flower and Toad', 'A speckled toad creeps beneath sprays of red pomegranate blossom, blue flowers and long green leaves.\nZhang Xiong painted this round fan in nineteenth century China. The plants are associated with the summer Duanwu festival, and the artist balances bright colour against broad areas of bare silk so that each form breathes within the circle.', [
    sp(0.498, 0.701, 0.09, 'Toad', 'The plump toad stretches its legs as it crawls across the silk.'),
    sp(0.295, 0.584, 0.08, 'Red blossom', 'A full crimson flower glows at the left on a thin branch.'),
    sp(0.137, 0.437, 0.07, 'Inscription', "Dark brushed characters and red seals record the painter's dedication."),
], ['Metropolitan Museum of Art: Flower and Toad', 'https://www.metmuseum.org/art/collection/search/49457'])
A('MET37881', 'A Heroine Plucking a Flower', 'A woman pauses in a garden to pick a blossom beside a white pavilion under a dark, rain-streaked sky.\nThis page from Malwa, in central India, dates to about 1660 to 1680 and belongs to a series describing types of heroines in love. Flat bright colour and the waiting empty bed hint at longing for an absent beloved.', [
    sp(0.261, 0.534, 0.07, 'Heroine', 'Her striped skirt and dark veil stand out against the red wall.'),
    sp(0.202, 0.269, 0.07, 'Peacock', 'A peacock perches in the dense tree above her bowed head.'),
    sp(0.675, 0.722, 0.08, 'Empty bed', 'A red covered bed waits inside the arched doorway of the pavilion.'),
], ['Metropolitan Museum of Art: A Heroine Plucking a Flower', 'https://www.metmuseum.org/art/collection/search/37881'])
A('MET40063', 'Sparrows, Plum Blossoms and Bamboo', 'Sparrows settle among white plum blossoms and slender bamboo leaves on a small rounded fan of silk.\nAn unidentified Chinese painter made it in the late twelfth century, in the Southern Song era. Close observation of feathers and petals turns a winter branch into an intimate scene, darkened by age but still full of quiet life.', [
    sp(0.305, 0.44, 0.08, 'Perched sparrow', 'One bird sits upright on the branch with its head turned.'),
    sp(0.732, 0.53, 0.09, 'Ruffled sparrow', 'A second bird fluffs its striped wings among the leaves.'),
    sp(0.59, 0.305, 0.08, 'Plum blossoms', 'Pale five petalled flowers cluster along the thin winter twigs.'),
], ['Metropolitan Museum of Art: Sparrows, Plum Blossoms and Bamboo', 'https://www.metmuseum.org/art/collection/search/40063'])
A('MET54673', 'Bird on a Branch Watching a Spider', 'A grey bird leans from a bare twig and fixes its eye on a tiny spider hanging by a thread.\nWatanabe Seitei painted this album leaf around 1887. Loose washes and crisp detail combine in a single tense instant, with red leaves at the corners and a wide field of soft grey silk around the small drama.', [
    sp(0.348, 0.271, 0.1, 'Bird', 'The bird lowers its head and watches with a sharp dark eye.'),
    sp(0.688, 0.501, 0.05, 'Spider', 'A small spider dangles on a fine thread just below the beak.'),
    sp(0.327, 0.094, 0.09, 'Red leaves', 'Clusters of deep red leaves droop into the upper part.'),
], ['Metropolitan Museum of Art: Bird on a Branch Watching a Spider', 'https://www.metmuseum.org/art/collection/search/54673'])
A('MET37897', 'Malkos Raga', 'A moustached nobleman reclines against a spotted cushion while women fan him and hold musical instruments.\nMade in Marwar, Rajasthan, around 1640 to 1650, this page gives visible form to a musical mode. A green backdrop, a white pavilion roof and patterned carpet arrange the gathering into clear bands of colour, much like the parts of a melody.', [
    sp(0.475, 0.532, 0.08, 'Nobleman', 'He sits at ease in a pale tunic with a red turban.'),
    sp(0.24, 0.522, 0.07, 'Attendant', 'A woman in a red skirt waves a white cloth over him.'),
    sp(0.76, 0.689, 0.08, 'Musicians', 'Seated companions cradle a stringed instrument and turn toward him.'),
], ['Metropolitan Museum of Art: Malkos Raga', 'https://www.metmuseum.org/art/collection/search/37897'])
A('MET57218', 'Rice-Drying Frame', 'Sheaves of harvested rice hang heaped over a wooden frame in an autumn field below soft hills.\nShibata Zeshin, a master of lacquer, painted this album leaf in nineteenth century Japan. Warm browns in thick glossy strokes build the straw, while quick flicks suggest bending grasses, all from a remarkably limited range of colour.', [
    sp(0.619, 0.249, 0.09, 'Straw stack', 'Heavy bundles drape downward in broad streaks of brown in this painted scene.'),
    sp(0.186, 0.772, 0.09, 'Autumn grasses', 'Fine curving strokes show the dry grass bending in the wind.'),
    sp(0.804, 0.856, 0.05, 'Seal', 'A small red seal sits under the brushed signature on the painted surface.'),
], ['Metropolitan Museum of Art: Rice-Drying Frame', 'https://www.metmuseum.org/art/collection/search/57218'])
A('MET37923', 'A Tiger from a Book of Omens', 'A bright yellow tiger with black stripes prances across the page, wearing a red saddle cloth and collar.\nThis leaf from an Indian book of omens dates to about 1800. Its lively outline, wide eye and looping tail give the animal more charm than menace, and a few tufts of green grass are enough to set the scene.', [
    sp(0.397, 0.306, 0.09, 'Head', 'The tiger turns a wide round eye and bared teeth leftward.'),
    sp(0.722, 0.265, 0.08, 'Looping tail', "The long striped tail curls high over the animal's back."),
    sp(0.231, 0.788, 0.08, 'Grass tufts', 'Short sprays of green mark the ground around the paws.'),
], ['Metropolitan Museum of Art: A Tiger from a Book of Omens', 'https://www.metmuseum.org/art/collection/search/37923'])
A('MET37892', "A Palace Scene from a Lover's Guide to Poetry", 'Lovers and messengers talk in coloured rooms beneath a crowd of white domes and a dark sky.\nPainted in Malwa around 1650, the page illustrates the Rasikapriya, a celebrated Hindi poem about the moods of love. Verses fill the upper band, and the building below is split into compartments so that several moments unfold side by side.', [
    sp(0.454, 0.120, 0.1, 'Verses', 'Lines of script fill the yellow band at the top of the page.'),
    sp(0.495, 0.383, 0.08, 'Domed roofs', 'White pavilions with pointed domes crowd against the night sky.'),
    sp(0.538, 0.723, 0.07, 'Woman in the doorway', 'A single figure stands framed by a green arched doorway.'),
], ["Metropolitan Museum of Art: A Palace Scene from a Lover's Guide to Poetry", 'https://www.metmuseum.org/art/collection/search/37892'])
A('MET38012', 'Melancholy Courtesan', 'A richly dressed woman leans forward on a cushion, one finger raised to her lips as she gazes downward.\nPainted in Rajasthan around 1750, possibly at Bundi or Kota, the portrait dwells on a private mood. Jewels, a spotted blue veil and a broad red border surround a face of great stillness against the plain green ground.', [
    sp(0.581, 0.350, 0.08, 'Face', 'Lowered eyes and a finger at the lips suggest deep thought.'),
    sp(0.238, 0.504, 0.08, 'Blue veil', 'The veil is scattered with small gold motifs and edged neatly.'),
    sp(0.606, 0.712, 0.08, 'Jewelled hand', 'Her hand rests low, adorned with rings and strings of pearls.'),
], ['Metropolitan Museum of Art: Melancholy Courtesan', 'https://www.metmuseum.org/art/collection/search/38012'])
A('MET36089', 'Autumn Landscape for Zhou Lianggong', 'Trees turned red and orange stand on a rocky bank beside a wide pale lake and distant blue hills.\nXiang Shengmo painted this album leaf in 1654 for the collector Zhou Lianggong. Much of the paper is left blank to stand for water and sky, and dense lines of writing share the page with the view.', [
    sp(0.437, 0.541, 0.09, 'Autumn trees', 'Fine stippled leaves glow in red and ochre along the shore.'),
    sp(0.344, 0.229, 0.08, 'Distant hills', 'Blue washes shape the low mountains across the water within the whole picture.'),
    sp(0.142, 0.216, 0.07, 'Inscription', 'Columns of writing and red seals fill the upper left corner.'),
], ['Metropolitan Museum of Art: Autumn Landscape for Zhou Lianggong', 'https://www.metmuseum.org/art/collection/search/36089'])
A('MET51367', 'Birds on Branches', 'Two long-tailed birds rest together on a twisting branch, with sprigs of white blossom reaching in from the left.\nThis painting on silk is by an unidentified Chinese artist. The angular wood, delicate flowers and blue-grey plumage are drawn with care, and the long horizontal format lets the eye wander slowly from blossom to birds.', [
    sp(0.62, 0.476, 0.08, 'Paired birds', 'The two birds perch close with their heads nearly touching.'),
    sp(0.142, 0.559, 0.09, 'White blossom', 'Small flowers open along thin twigs at the left side.'),
    sp(0.854, 0.538, 0.09, 'Twisting trunk', 'The gnarled branch bends sharply beneath the resting pair in this painted scene.'),
], ['Metropolitan Museum of Art: Birds on Branches', 'https://www.metmuseum.org/art/collection/search/51367'])
A('MET45806', 'Woman Putting on Plectrums to Play the Koto', 'A woman kneels behind a long koto and carefully fits the picks onto her fingers before playing.\nUtagawa Toyohiro painted this hanging scroll in early nineteenth century Japan. Layers of red, green and gold fabric spill around her, and the plain warm background lets the quiet moment of preparation take all of our attention.', [
    sp(0.47, 0.24, 0.08, 'Face', 'Her lowered gaze rests on the small task in her hands.'),
    sp(0.49, 0.417, 0.07, 'Hands', 'She slips a playing pick onto one finger with great care.'),
    sp(0.613, 0.699, 0.09, 'Koto', 'The long wooden zither lies slanted across the lower scroll.'),
], ['Metropolitan Museum of Art: Woman Putting on Plectrums to Play the Koto', 'https://www.metmuseum.org/art/collection/search/45806'])
A('MET65595', 'Radha Crosses a River to Visit a Sage', "Small figures swim and float across a broad grey river between two banks thick with trees.\nChokha painted this page at Mewar in Rajasthan around 1820. A story of the god Krishna's beloved unfolds in a lush landscape seen from above, where each leaf is patterned and the water sweeps diagonally through the composition.", [
    sp(0.386, 0.61, 0.09, 'Crossing party', 'Heads and bright garments bob together in the grey current.'),
    sp(0.753, 0.566, 0.07, 'Sage', 'A holy figure sits in the shelter of a shady bower.'),
    sp(0.173, 0.506, 0.07, 'Seated visitor', 'A figure in orange rests on the left bank among flowering plants.'),
], ['Metropolitan Museum of Art: Radha Crosses a River to Visit a Sage', 'https://www.metmuseum.org/art/collection/search/65595'])
A('MET57197', 'Kettle and Box with Paintbrushes', 'A dark water vessel, a holder full of brushes and a blue box sit together on a glittering gold ground.\nShibata Zeshin made this still life in 1882. Flat shapes and subtle surface textures, drawn from his skill with lacquer, turn the tools of a writer or painter into a bold and surprisingly modern arrangement.', [
    sp(0.417, 0.73, 0.1, 'Dark vessel', 'The low footed pot spreads in a deep slate coloured shape.'),
    sp(0.75, 0.292, 0.09, 'Brushes', 'Red handled brushes fan out with pointed tips of hair.'),
    sp(0.894, 0.824, 0.05, 'Seal', 'The signature and red seal stand at the lower right.'),
], ['Metropolitan Museum of Art: Kettle and Box with Paintbrushes', 'https://www.metmuseum.org/art/collection/search/57197'])
A('MET37987', 'A Lady Gazing at Doves', 'A lady sits on a low couch on a white terrace and watches doves feeding beneath her, while an attendant waves a fan of peacock feathers.\nThis Pahari page from Mandi dates to about 1780 to 1800. Rolling white clouds and open space heighten her wistful mood as she waits.', [
    sp(0.525, 0.49, 0.07, 'Lady', 'She rests her cheek on her hand and looks down.'),
    sp(0.304, 0.803, 0.08, 'Doves', 'Pale birds gather and peck on the floor of the terrace.'),
    sp(0.65, 0.125, 0.09, 'Clouds', 'Two great curling clouds roll across the top of the sky.'),
], ['Metropolitan Museum of Art: A Lady Gazing at Doves', 'https://www.metmuseum.org/art/collection/search/37987'])
A('MET54633', 'Squirrels Gathering Chestnuts', 'Two squirrels busy themselves among spiny chestnut burrs, serrated leaves and clumps of low bamboo.\nKawanabe Kyosai painted this album leaf around 1887. Working almost entirely in shades of grey ink on silk, he conveys soft fur, prickly husks and crisp leaves with great variety and an evident delight in the animals.', [
    sp(0.684, 0.779, 0.09, 'Feeding squirrel', 'The bushy tailed creature crouches with a nut in its paws.'),
    sp(0.361, 0.442, 0.06, 'Upper squirrel', 'A second squirrel peers out from among the hanging leaves.'),
    sp(0.506, 0.292, 0.09, 'Chestnut burr', 'A spiny husk splits open to show the nuts inside.'),
], ['Metropolitan Museum of Art: Squirrels Gathering Chestnuts', 'https://www.metmuseum.org/art/collection/search/54633'])
A('MET670954', 'Courtesan and Attendant in Early Spring', 'A tall woman in a pale blue robe and a young attendant stand on a veranda beneath pine and red plum blossom.\nThe painter Kakondo worked in Japan in the early eighteenth century. Painted mounting with butterflies and cherry flowers surrounds the scene, so that the whole scroll becomes part of a playful celebration of spring.', [
    sp(0.502, 0.365, 0.07, 'Woman', 'She glances down toward her young companion with a calm face.'),
    sp(0.218, 0.230, 0.1, 'Pine', 'Flat green clusters of needles spread above the two figures.'),
    sp(0.538, 0.626, 0.09, 'Blue robe', 'The long robe parts to show a vivid red lining.'),
], ['Metropolitan Museum of Art: Courtesan and Attendant in Early Spring', 'https://www.metmuseum.org/art/collection/search/670954'])
A('MET36459', 'Peahen and Hibiscus', 'A peahen walks below a flowering hibiscus and a craggy rock as small birds flit overhead.\nThe painting is given to Bian Lu, who worked in China in the middle of the fourteenth century. Time has warmed the silk to a deep brown, against which pale blossoms and finely patterned feathers still show clearly.', [
    sp(0.744, 0.772, 0.09, 'Peahen', 'The bird steps forward with its patterned body in profile.'),
    sp(0.622, 0.334, 0.1, 'Hibiscus', 'Large pale blooms open among broad green leaves on the painted surface.'),
    sp(0.571, 0.115, 0.06, 'Small birds', 'A tiny pair flies near the top of the scroll.'),
], ['Metropolitan Museum of Art: Peahen and Hibiscus', 'https://www.metmuseum.org/art/collection/search/36459'])
A('MET48982', 'Morning Glories', 'Deep blue morning glories and green leaves wind in great loops across a screen of shining gold.\nSuzuki Kiitsu painted these folding panels in the early nineteenth century. By leaving out ground, fence and sky, he lets the climbing vine become a rhythm of colour that carries the eye from one side to the other.', [
    sp(0.299, 0.573, 0.08, 'Blue flowers', 'Rounded blooms with white centres gather along the winding stems.'),
    sp(0.677, 0.349, 0.08, 'Looping vine', 'The tendrils swing upward in a broad open curve within the whole picture.'),
    sp(0.109, 0.865, 0.08, 'Gold ground', 'Wide areas of bare gold set off the trailing leaves.'),
], ['Metropolitan Museum of Art: Morning Glories', 'https://www.metmuseum.org/art/collection/search/48982'])
A('MET54696', 'Snowy Landscape with Village', 'A misty mountain rises over a river valley where thatched houses and tiny travellers huddle among dark pines.\nHashimoto Gaho painted this landscape around 1885 to 1889. Soft grey washes dissolve the distance, while firmer brushwork in the foreground trees gives depth and keeps the small village snug beneath the heavy sky.', [
    sp(0.481, 0.313, 0.1, 'Mountain', 'The great peak looms softly above a band of drifting mist.'),
    sp(0.335, 0.803, 0.08, 'Village', 'Low roofs cluster beside the water at the foot of the slope.'),
    sp(0.757, 0.689, 0.09, 'Pines', 'Dark twisting branches lean out over the valley from the right.'),
], ['Metropolitan Museum of Art: Snowy Landscape with Village', 'https://www.metmuseum.org/art/collection/search/54696'])
A('MET904735', 'Flowering Peach Branch', 'Branches crowded with bright pink blossom and fresh green leaves climb across a pale album page.\nLiang Yuwei, a Chinese painter and scholar, lived from 1844 to 1917. Colour is laid down directly, without heavy outlines, so the petals seem soft and translucent beside the brown washes of the sturdy stems.', [
    sp(0.230, 0.697, 0.09, 'Open flowers', 'Clusters of pink flowers open thickly along the lower branch.'),
    sp(0.528, 0.130, 0.08, 'Young leaves', 'Slender yellow green leaves sprout at the tips of the twigs.'),
    sp(0.862, 0.890, 0.07, 'Inscription', "Short columns of writing sit beside the artist's red seals."),
], ['Metropolitan Museum of Art: Flowering Peach Branch', 'https://www.metmuseum.org/art/collection/search/904735'])
A('MET53513', 'Luohan', 'A shaven-headed holy man in a red and grey robe sits calmly on a throne amid clouds, teachers and fierce guardians.\nThis Chinese painting by an unidentified artist shows a luohan, an enlightened disciple of the Buddha. Small vignettes surround the large central figure, inviting a slow journey around the whole crowded and colourful surface.', [
    sp(0.487, 0.397, 0.07, 'Central figure', 'His pale face and steady gaze anchor the busy composition.'),
    sp(0.892, 0.198, 0.08, 'Teacher', 'A haloed figure sits on a red seat at the upper right.'),
    sp(0.504, 0.897, 0.08, 'Guardian', 'A fierce red figure flames at the bottom of the painting.'),
], ['Metropolitan Museum of Art: Luohan', 'https://www.metmuseum.org/art/collection/search/53513'])
A('MET37998', 'Krishna and Radha Conversing', 'The blue god Krishna and Radha sit facing one another beneath a flowering tree, while a woman waits in a shelter below.\nThis page from Orissa illustrates the Gita Govinda, a much loved Sanskrit poem of divine love, and dates to the eighteenth century. Dense fine pattern covers trees and garments like embroidery.', [
    sp(0.330, 0.498, 0.07, 'Krishna', 'The blue skinned god reclines beneath the blossoming boughs on the painted surface.'),
    sp(0.703, 0.49, 0.07, 'Radha', 'She raises a hand as she speaks to her beloved.'),
    sp(0.479, 0.835, 0.08, 'Waiting woman', 'A lone figure sits within the white roofed shelter below.'),
], ['Metropolitan Museum of Art: Krishna and Radha Conversing', 'https://www.metmuseum.org/art/collection/search/37998'])
A('MET57163', 'Crane amid Waves', 'A white crane wades into swirling water and calls beneath a bough laden with ripening fruit and blossom.\nTaki Katei painted this album leaf in nineteenth century Japan. Long looping lines describe the waves, delicate strokes build the plumage, and a dark rock at the lower edge steadies the movement all around the bird.', [
    sp(0.671, 0.349, 0.06, "Crane's head", 'Its long beak opens toward the fruit hanging overhead within the whole picture.'),
    sp(0.508, 0.647, 0.1, 'Plumage', 'White wings and black tail feathers fan above the water.'),
    sp(0.61, 0.116, 0.08, 'Fruit bough', 'Rounded fruit and leaves hang down from a dark trunk.'),
], ['Metropolitan Museum of Art: Crane amid Waves', 'https://www.metmuseum.org/art/collection/search/57163'])
A('MET51412', 'Bird on a Fruiting Branch', 'A small bird perches with raised wing and open beak on a branch heavy with leaves and green fruit.\nThe Chinese painter of this fan on silk is unidentified. Leaves pierced by insects and fruit just touched with red show patient looking at nature, and the empty silk around them gives the bird room.', [
    sp(0.766, 0.553, 0.08, 'Bird', 'It lifts a wing and opens its beak as if calling.'),
    sp(0.445, 0.678, 0.08, 'Green fruit', 'Plump fruit hangs in a small cluster beneath the leaves.'),
    sp(0.528, 0.407, 0.09, 'Green foliage', 'Dark leaves are dotted with the holes left by insects.'),
], ['Metropolitan Museum of Art: Bird on a Fruiting Branch', 'https://www.metmuseum.org/art/collection/search/51412'])

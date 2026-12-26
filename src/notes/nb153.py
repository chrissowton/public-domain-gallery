# Batch 153: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])


A('Q18542737', 'The Holy Family with the Infant Saint John', 'The Virgin draws the Christ child close as the young John the Baptist approaches.\nJoshua Reynolds painted this late in his career, around 1788. Joseph sits quietly behind, and the warm shadows and dusky sky show how closely Reynolds studied the Italian and Flemish masters. The two children lean towards each other.', [
    sp(0.621, 0.438, 0.1, 'The Virgin', 'She bends her head tenderly over the child held in her arms.'),
    sp(0.479, 0.386, 0.08, 'Joseph', 'An old bearded man watches quietly from the shadows behind them.'),
    sp(0.299, 0.626, 0.1, 'Young Saint John', 'The little boy holds his reed cross and comes forward shyly.'),
], 'https://www.tate.org.uk/art/artworks/A00837')
A('Q28547521', 'The Artist Attending the Mourning of a Young Girl', 'A girl lies in her open coffin while two figures in black stand beside her.\nJohn Everett Millais painted this small scene in 1847, when he was still in his teens. The plain grey room, the white cloth and the covered face of the mourner make a quiet, direct record of grief.', [
    sp(0.58, 0.54, 0.09, 'The child', 'Her pale face is the only warm spot inside the dark coffin.'),
    sp(0.661, 0.172, 0.09, 'The mourner', 'A woman presses a white handkerchief to her face in her sorrow.'),
    sp(0.844, 0.466, 0.14, 'Figure in black', 'A tall figure bends forward with head lowered beside the coffin.'),
], 'https://www.tate.org.uk/art/artworks/T07135')
A('Q28548204', 'The Window', 'A deep window looks out over green fields towards a strip of blue sea.\nJohn Quinton Pringle painted this in 1924, near the end of his life. The Glasgow artist earned his living repairing optical instruments and painted in his spare time, with an unusually patient eye for light. The room itself is left bare.', [
    sp(0.409, 0.25, 0.1, 'Upper pane', 'Pale cloud and small dabs of blue fill the upper pane.'),
    sp(0.536, 0.449, 0.08, 'Distant sea', 'A band of blue water runs across the middle of the window.'),
    sp(0.511, 0.71, 0.11, 'Green field', 'Beneath the raised sash the grass slopes away from the house.'),
], 'https://www.tate.org.uk/art/artworks/T02329')
A('Q28548311', 'Birmingham with Patrick Conolly Up', "A dark racehorse stands with its jockey while its owner, John Beardsworth, looks on.\nJohn Frederick Herring painted this in 1830, the year Birmingham won the St Leger. Herring was the great painter of Britain's racehorses, and set the animal clearly against a wide sky. The flat course stretches far behind them.", [
    sp(0.23, 0.66, 0.08, 'The owner', 'A man in a top hat and white trousers faces his horse.'),
    sp(0.614, 0.349, 0.09, 'Patrick Conolly', 'The jockey sits upright in pale orange silks and a cap.'),
    sp(0.397, 0.391, 0.09, 'Birmingham', "The horse's fine head is turned in profile towards its owner."),
], 'https://www.tate.org.uk/art/artworks/T02361')
A('Q28551623', 'Harvest Field with Gleaners, Haywood, Herefordshire', 'Stooks of corn stand in rows while gleaners gather what has been left behind.\nGeorge Robert Lewis painted this in 1815, working closely from nature in Herefordshire. The clear summer light, the great tree and the distant hill are recorded with unusual freshness for the time. People work among them.', [
    sp(0.325, 0.287, 0.13, 'Great tree', 'A tall leafy tree rises above the whole golden harvest field.'),
    sp(0.315, 0.703, 0.09, 'Gleaner', 'A woman in red and blue stoops to collect the fallen ears.'),
    sp(0.793, 0.746, 0.12, 'Stooks', 'Sheaves are propped together in tall golden cones to dry.'),
], 'https://www.tate.org.uk/art/artworks/T03234')
A('Q28551787', 'Tomb and Distant View of Rajmahal Hills', 'A tall slender palm leans across a wide green plain with a river and hills beyond.\nWilliam Hodges painted this in 1782 after travelling in India, where he was among the first British landscape painters to work. A ruined building frames the view on the right. Sheep graze on the slopes below.', [
    sp(0.488, 0.107, 0.1, 'The palm', 'Its crown of fronds sways high above the whole open landscape.'),
    sp(0.92, 0.382, 0.07, 'The ruin', 'An old domed structure rises in shadow at the right edge.'),
    sp(0.539, 0.835, 0.07, 'Seated figure', 'A small person rests on the slope and takes in the view.'),
], 'https://www.tate.org.uk/art/artworks/T00690')
A('Q28552004', 'Christopher Nisbet Pringle', 'A young man with a red moustache looks past the viewer against a dark patterned ground.\nJohn Quinton Pringle painted his elder brother in 1890. The small, separate touches of colour in the face show the careful manner that the self-taught Glasgow painter was developing. The dark ground sets off the face.', [
    sp(0.442, 0.24, 0.11, 'The face', 'Flushed cheeks and pale eyes are built from many small strokes.'),
    sp(0.505, 0.835, 0.1, 'Waistcoat', 'A checked waistcoat is picked out beneath the dark jacket.'),
    sp(0.9, 0.897, 0.07, "Painter's initials", "The painter's linked initials appear in white at the lower corner."),
], 'https://www.tate.org.uk/art/artworks/T02258')
A('Q28552711', 'A Peacock and Other Birds in a Landscape', 'A peacock, turkeys and pigeons crowd beside a stone pillar under a warm evening sky.\nMarmaduke Cradock painted this around 1700. He specialised in lively pictures of farmyard and exotic birds, often made to decorate the walls of houses, with each creature caught in motion. Every feather is carefully described.', [
    sp(0.881, 0.376, 0.09, 'Peacock', 'Its blue neck and crest stand out against the pale masonry.'),
    sp(0.289, 0.282, 0.11, 'Dove', 'A white bird swoops down with both wings spread wide open.'),
    sp(0.403, 0.553, 0.09, 'Turkey', 'A fanned tail glows gold behind the long peacock train.'),
], 'https://www.tate.org.uk/art/artworks/T06488')
A('Q28552798', 'Portrait of an Unknown Lady', 'A young woman in an embroidered pink gown stands beside a painted coat of arms.\nHans Eworth, a Netherlandish painter working in England, painted her in 1566. Her name has been lost, but the arms, pearls and costly fabric announce a family of high rank. A date is lettered beside her.', [
    sp(0.575, 0.209, 0.1, 'Her face', 'A smooth pale face looks out calmly above a small ruff.'),
    sp(0.203, 0.136, 0.12, 'Coat of arms', 'A crowned shield with many quarters declares her family connections.'),
    sp(0.379, 0.918, 0.07, 'Pendant', 'A jewelled medallion hangs on a black ribbon from her hand.'),
], 'https://www.tate.org.uk/art/artworks/T03896')
A('Q28553989', 'A Turkey and Other Fowl in a Park', 'A bird of prey swoops over a park where a turkey, hens and ducks are feeding.\nJan Griffier, a Dutch painter who settled in London, made this around 1710. The stone urn and pool suggest a grand garden, upset for a moment by the raider overhead. Smaller birds scatter around the water.', [
    sp(0.366, 0.13, 0.11, 'Raptor', 'Broad brown wings stretch right across the upper part of the scene.'),
    sp(0.295, 0.652, 0.13, 'Turkey', 'The great dark bird stands its ground with feathers puffed out.'),
    sp(0.732, 0.873, 0.09, 'Ducklings', 'A white duck shelters her little brood beside the stone pool.'),
], 'https://www.tate.org.uk/art/artworks/T04129')
A('Q28563836', 'Mrs Sarah Ingram', 'A woman in shimmering blue satin sits in a red chair and smiles at the viewer.\nThomas Hudson, the most fashionable London portraitist of his day and the teacher of Joshua Reynolds, painted this in 1752. The folds of the dress are a display of skill. She looks composed and friendly.', [
    sp(0.47, 0.219, 0.09, 'Her face', 'A kindly, direct look appears under a frilled white lace cap.'),
    sp(0.502, 0.668, 0.08, 'White gloves', 'One gloved hand holds the other glove lightly in her lap.'),
    sp(0.37, 0.877, 0.14, 'Blue satin', 'Light ripples across the deep folds of her wide glossy skirt.'),
], 'https://www.tate.org.uk/art/artworks/T00401')
A('Q28564106', 'Ships in Distress in a Storm', 'Sailing ships heel and pitch in a heavy sea under black clouds.\nPeter Monamy painted this around 1725. He was one of the first English marine painters to rival the Dutch, and here the breaking white water and torn sky make the danger plain. The ships look very small indeed.', [
    sp(0.732, 0.513, 0.12, 'Foundering ship', 'A vessel leans hard over as white water bursts against it.'),
    sp(0.126, 0.613, 0.1, 'Second ship', 'Far to the left another craft struggles with bare masts.'),
    sp(0.437, 0.257, 0.14, 'Break in the sky', 'A patch of blue opens behind the great dark storm clouds.'),
], 'https://www.tate.org.uk/art/artworks/T00807')
A('Q28553090', 'The Three Public Houses, Morning Sunlight', 'Three London public houses stand in soft morning light beside a quiet pavement.\nPaul Maitland painted this in 1889. A painter of Chelsea and a follower of Whistler and Sickert, he found his subjects in ordinary streets and built them from calm, closely matched tones. A bare young tree stands in front.', [
    sp(0.248, 0.198, 0.08, 'Red flag', 'A single bright flag flies above the rooftops in the breeze.'),
    sp(0.495, 0.48, 0.14, 'Public houses', 'Warm brick fronts and signboards catch the low sun from one side.'),
    sp(0.574, 0.929, 0.07, 'On the bench', 'Two small figures sit together at the foot of the picture.'),
], 'https://www.tate.org.uk/art/artworks/T03647')
A('Q28555758', 'Portrait of John Banckes', 'A man in a loose golden gown rests his arm on a table covered with a carpet.\nGodfrey Kneller painted this in 1676, soon after arriving in England, where he became the leading portrait painter. The informal gown was a fashionable way for a gentleman to be shown at ease.', [
    sp(0.471, 0.25, 0.08, 'His face', 'Long dark hair frames a steady and thoughtful gaze towards us.'),
    sp(0.603, 0.543, 0.13, 'Golden gown', 'Broad folds of silk catch the light down the whole figure.'),
    sp(0.847, 0.689, 0.09, 'Papers', 'Letters lie on the patterned carpet close beside his hand.'),
], 'https://www.tate.org.uk/art/artworks/T05019')
A('Q28564027', 'Mrs Salesbury with her Grandchildren', "An elderly woman in a tall black hat holds a baby while a small child stands beside her.\nJohn Michael Wright painted this in 1675. The lettering names the children as Edward and Elizabeth Bagot, and the black dress and ermine suggest the sitter's widowhood and rank. A wide landscape opens behind them.", [
    sp(0.61, 0.266, 0.08, 'Mrs Salesbury', 'Her calm face appears beneath the wide brim of the hat.'),
    sp(0.423, 0.457, 0.08, 'The baby', 'The plump infant sits on her lap, looking down at a toy.'),
    sp(0.132, 0.734, 0.09, 'Elder child', 'A child in pink looks up and holds a little dog.'),
], 'https://www.tate.org.uk/art/artworks/T06750')
A('Q28555003', 'Portrait of an Unknown Gentleman', 'A young man with dark hair wears a wide lace collar and a red sash.\nCornelis Janssens painted this in 1629. Born in London to a family from the Netherlands, he was admired for the fine finish of his faces and lace, both on show here. The plain ground keeps all attention on him.', [
    sp(0.554, 0.334, 0.11, 'His face', 'A thin moustache and wide eyes give him a youthful look.'),
    sp(0.5, 0.626, 0.15, 'Lace collar', 'The deep scalloped edge is painted thread by thread with care.'),
    sp(0.689, 0.845, 0.08, 'Red sash', 'A band of crimson crosses the slashed black doublet diagonally.'),
], 'https://www.tate.org.uk/art/artworks/T00744')
A('Q28552946', 'Cockermouth Castle', "A ruined castle rises above a still river under a wide evening sky.\nTurner painted Cockermouth Castle in 1810 for the Earl of Egremont's circle of northern views. The calm reflections and golden light turn a topographical record into something grand and quiet. The mountains are faint in the distance.", [
    sp(0.539, 0.415, 0.11, 'The castle', 'Broken towers and walls stand dark against the glowing sky.'),
    sp(0.447, 0.815, 0.11, 'Reflection', 'The smooth water mirrors the trees and the ruin above them.'),
    sp(0.061, 0.769, 0.08, 'Figures', 'Small people are just visible on the bank at the left.'),
], 'https://www.tate.org.uk/art/artworks/T03879')
A('Q28551854', 'Professor Richard Cassirer', 'A thin man in a dark suit sits with his hands folded in front of him.\nMax Liebermann painted this portrait of Richard Cassirer, a Berlin neurologist and member of a family of art patrons, in 1918. Quick, loose brushwork keeps the sitter alert and alive. The plain background is brushed in freely.', [
    sp(0.482, 0.209, 0.11, 'His face', 'Raised brows and parted lips suggest he is about to speak.'),
    sp(0.325, 0.824, 0.11, 'Folded hands', 'The pale hands are sketched with just a few decisive strokes.'),
    sp(0.885, 0.063, 0.05, 'Signed and dated', "The painter's name and the year are written in the corner."),
], 'https://www.tate.org.uk/art/artworks/T00632')
A('Q28564771', 'Improved Short-Horned Cattle', 'Red and white cattle stand in profile with a great house on a hill behind.\nBenjamin Marshall painted these animals in 1816 for their owner, J. Wilkinson of Lenton near Nottingham. Breeders commissioned such pictures to show off the results of careful selection. A wide open valley stretches beyond them.', [
    sp(0.61, 0.618, 0.12, 'Prize beast', 'A huge deep-bodied animal displays the shape that breeders prized.'),
    sp(0.183, 0.811, 0.09, 'The calf', 'A small red calf stands at the front beside the others.'),
    sp(0.163, 0.335, 0.09, 'The house', 'A large building on the hill overlooks the broad valley.'),
], 'https://www.tate.org.uk/art/artworks/T03433')
A('Q28564829', "Thomas Morris's Sheep Show", 'A crowd of men in dark coats inspects plump shorn sheep inside a tall barn.\nThomas Weaver painted this show at Barton-on-Humber in Lincolnshire in 1810. Such gatherings let breeders compare and hire their best rams, and many of those present were meant to be recognised. Sheep fill the floor around their feet.', [
    sp(0.437, 0.674, 0.09, 'The showman', 'A man in a long pale coat handles one of the sheep.'),
    sp(0.281, 0.187, 0.08, 'Window', 'A single small opening lets daylight into the high brick barn.'),
    sp(0.203, 0.89, 0.09, 'The flock', 'Broad pink-fleeced animals fill the floor in the left corner.'),
], 'https://www.tate.org.uk/art/artworks/T03438')
A('Q28564956', 'John Burgess of Clipstone with his Harriers', 'A huntsman in green sits on a grey horse as his hounds stream across the ground.\nJohn Ferneley painted John Burgess of Clipstone in 1838. Ferneley worked in Leicestershire hunting country and was much sought after by sportsmen who wanted their horses and hounds recorded. Other riders follow across the open country.', [
    sp(0.59, 0.375, 0.09, 'John Burgess', 'He sits upright in a top hat and a green coat.'),
    sp(0.671, 0.57, 0.1, 'Grey horse', 'The pale mount stands out sharply against the dark storm cloud.'),
    sp(0.305, 0.84, 0.13, 'Harriers', 'The pack hurries forward with noses down and tails raised high.'),
], 'https://www.tate.org.uk/art/artworks/T03423')
A('Q28565089', 'Trolling for Pike in the River Lee', 'Three men in top hats work their rods beside a foaming weir.\nJames Pollard painted this in 1831. Better known for coaching scenes, he was a keen angler, and he shows the tackle, basket and catch with the knowledge of someone who fished. Tall trees close in along the riverbank.', [
    sp(0.281, 0.544, 0.1, 'Anglers', 'One raises a long bending rod while his companions watch closely.'),
    sp(0.651, 0.797, 0.1, 'The weir', 'White water pours in a broad sheet over the wooden sill.'),
    sp(0.132, 0.911, 0.08, 'Tackle', 'A basket and red cloth lie ready on the grass nearby.'),
], 'https://www.tate.org.uk/art/artworks/T03437')
A('Q28565153', 'Sportsmen in Scottish Dress Driving to the Moors', 'A two-wheeled cart packed with men races along a moorland road.\nCharles Cooper Henderson painted this around 1845. He was a specialist in horses and road travel, and the flying manes and dust give a strong sense of speed on the way to the shoot. Purple hills lie beyond them.', [
    sp(0.275, 0.444, 0.1, 'Sportsmen', 'Four men in caps and plaids cling together on the cart.'),
    sp(0.58, 0.637, 0.1, 'The horses', 'Both animals gallop with their legs stretched out at speed.'),
    sp(0.305, 0.695, 0.08, 'Great wheel', 'The tall wheel dominates the light vehicle as it rattles along.'),
], 'https://www.tate.org.uk/art/artworks/T03428')
A('Q28565170', 'The Wash', 'A ragged man trudges along a muddy shore with a bundle over his shoulder.\nJames Guthrie painted this in 1882, when he was one of the young Glasgow painters who turned to working people and open air. Broad grey strokes make the weather as real as the figure. He seems tired.', [
    sp(0.508, 0.198, 0.11, 'Bowed head', 'A battered hat shades the weathered face as he walks.'),
    sp(0.59, 0.856, 0.11, 'Heavy boots', 'Thick muddy boots plod across the wet ground at the edge.'),
    sp(0.824, 0.282, 0.09, 'Far shore', 'A thin dark line marks the horizon beyond the flat water.'),
], 'https://www.tate.org.uk/art/artworks/T03446')
A('Q28565183', 'Brittany: 1914', 'A soldier and a young woman stand by a roadside cross above a harbour town.\nEdward Reginald Frampton painted this around 1920, looking back to the year the war began. The pale colours and firm outlines give a farewell the stillness of a prayer. Small boats crowd the water below.', [
    sp(0.824, 0.21, 0.09, 'The soldier', 'He stands in blue coat and red trousers with his rifle.'),
    sp(0.854, 0.346, 0.07, 'The woman', 'Her white cap bows low as she knits or prays.'),
    sp(0.366, 0.333, 0.1, 'Harbour', 'Boats and houses lie spread out in the bay below them.'),
], 'https://www.tate.org.uk/art/artworks/T03414')
A('Q28565277', 'James Belcher, Bare-Knuckle Champion of England', 'A boxer in a dark tailcoat and top hat stands calmly beside his dogs.\nBenjamin Marshall painted James Belcher in 1803. Belcher was a celebrated champion of the prize ring from Bristol, and here he appears not fighting but dressed as a man of fashion. The setting is plain and quiet.', [
    sp(0.528, 0.303, 0.09, 'Belcher', 'His steady look and top hat give him a gentlemanly air.'),
    sp(0.75, 0.3, 0.1, 'Stone pillar', 'A great block of masonry catches the light behind the boxer.'),
    sp(0.163, 0.73, 0.09, 'Dogs', 'A sturdy bulldog and a smaller dog wait at his side.'),
], 'https://www.tate.org.uk/art/artworks/T03431')
A('Q28565311', 'The Hunting Stud', 'Grooms brush and water a row of hunters in the stalls of a fine stable.\nJohn Frederick Herring junior painted this around 1845. Like his celebrated father he was a painter of horses, and he shows the daily work that kept a sporting stable in good order. Each groom has a task.', [
    sp(0.183, 0.567, 0.11, 'Grey hunter', 'A white horse lifts a foreleg while a groom grooms it.'),
    sp(0.722, 0.819, 0.09, 'Bucket', 'A stable lad crouches over a pail beside the dark horse.'),
    sp(0.946, 0.598, 0.07, 'Red coats', 'Two men in hunting dress look on from the right side.'),
], 'https://www.tate.org.uk/art/artworks/T03430')
A('Q28565396', 'Major Healey Riding with the Sedgefield Hunt', 'A rider in a red coat sails over the ground on a leaping chestnut horse.\nJohn Ferneley painted Major Healey in 1832, wearing the uniform of the Raby Hunt. The stretched pose of the horse was the accepted way of showing speed before photography revealed otherwise. A stormy sky fills the background.', [
    sp(0.533, 0.368, 0.09, 'Major Healey', 'He sits easily in the saddle, one hand on his hip.'),
    sp(0.305, 0.421, 0.09, 'Horse head', 'The chestnut reaches forward with ears pricked and nostrils wide.'),
    sp(0.905, 0.671, 0.07, 'The field', 'Other riders follow far off at the right of the picture.'),
], 'https://www.tate.org.uk/art/artworks/T03439')
A('Q28565431', 'Defiance with her Foal Reveller', 'A chestnut brood mare stands with her foal outside a shady barn.\nJohn Ferneley painted Defiance and Reveller in 1833. Owners valued such portraits as records of breeding stock, and the two sleek coats are compared side by side in clear profile. A soft evening sky lies to the left.', [
    sp(0.346, 0.459, 0.08, 'Defiance', "The mare's head and neck stretch out in quiet profile."),
    sp(0.142, 0.568, 0.1, 'Reveller', 'The young foal stands close on long and slender legs.'),
    sp(0.722, 0.243, 0.13, 'The barn', 'A dark thatched building gives a backdrop for the glossy coats.'),
], 'https://www.tate.org.uk/art/artworks/T03426')
A('Q28566055', 'Ann Constable', 'A woman in a white frilled bonnet sits holding a small black and white dog.\nJohn Constable painted his mother, Ann Constable, around 1807. Though he is famous for landscapes, he painted family and neighbours in these early years, partly to earn a living. The portrait is frank and affectionate.', [
    sp(0.467, 0.261, 0.11, 'Her face', 'A firm, rosy face looks out from under the lace frill.'),
    sp(0.442, 0.115, 0.07, 'The bonnet', 'Stiff ribbons rise in a bow above her dark hair.'),
    sp(0.657, 0.814, 0.11, 'The dog', 'A little spaniel rests on her lap within her arms.'),
], 'https://www.tate.org.uk/art/artworks/T03902')
A('Q52253938', 'Chichester Canal', "A golden sky is mirrored in a long straight canal with a sailing ship far off.\nTurner painted this around 1829 for the Earl of Egremont of Petworth, who had invested in the canal. The ship's masts and the bare trees barely break the glowing calm. Very little disturbs the water.", [
    sp(0.58, 0.611, 0.08, 'The ship', 'Tall masts stand at the centre, reflected straight down below.'),
    sp(0.183, 0.779, 0.08, 'Small boat', 'Figures sit low in a dark boat near the left bank.'),
    sp(0.875, 0.526, 0.11, 'Willow', 'Feathery bare branches rise against the light on the right.'),
], 'https://www.tate.org.uk/')

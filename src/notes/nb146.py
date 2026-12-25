# Batch 146: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q2911543', 'Esther', 'A woman with long red hair stands in profile before a deep blue curtain, her yellow robe trailing across the floor.\nJohn Everett Millais painted this in 1865. Esther is about to go uninvited to the Persian king to save her people, at the risk of death, and pauses to gather herself before she steps through.', [
    sp(0.462, 0.188, 0.1, 'Arranging her hair', 'She raises a hand to her pearls and hair before putting on her crown.'),
    sp(0.64, 0.563, 0.11, 'The yellow robe', 'A Chinese jacket, turned inside out, becomes a garment from no particular place.'),
    sp(0.283, 0.292, 0.12, 'The curtain', 'Its heavy blue folds separate her from the king she must face.'),
], 'https://en.wikipedia.org/wiki/Esther_(Millais)')
A('Q29346625', 'Ligeia Siren', "A nude siren stands among leaves, holding a long stringed instrument and gazing away to one side, with a ship far out at sea.\nDante Gabriel Rossetti drew this in coloured chalks in 1873, using Alexa Wilding's face. His siren is calm and unhurried, quite unlike the usual temptress luring sailors onto the rocks.", [
    sp(0.527, 0.173, 0.09, 'Her profile', 'The face, taken from the model Alexa Wilding, is turned from the viewer.'),
    sp(0.158, 0.553, 0.09, 'The instrument', 'A tall, carved and curious instrument rests in her hands.'),
    sp(0.348, 0.135, 0.05, 'A distant ship', 'A tiny sail hints at the sailors who might hear her song.'),
], 'https://en.wikipedia.org/wiki/Ligeia_Siren')
A('Q3224276', 'The Fish Market', 'A fishmonger looks up from cleaning a large fish, while shoppers crowd round other stalls under a wooden awning.\nAdriaen van Ostade painted this in 1659, known for peasants and village life. The strong fall of light picks out the seller and his goods, and the busy market fades into shadow behind him.', [
    sp(0.285, 0.586, 0.09, 'The fishmonger', 'He meets our eye, evidently proud of his finest catch.'),
    sp(0.452, 0.85, 0.1, 'The big fish', 'Its pale belly gleams on the board under his knife.'),
    sp(0.588, 0.397, 0.1, 'Shoppers', 'Customers lean over the other stalls to inspect what is on offer.'),
], 'https://en.wikipedia.org/wiki/The_Fish_Market')
A('Q3612432', 'Merry Company', 'Fashionably dressed young people gather round a small table in front of a great wall map, with a monkey peering from the side.\nWillem Buytewech was one of the first Dutch painters of the merry company, around 1620. Fine clothes, gaming and music look delightful, though viewers might also read a warning against idle pleasure.', [
    sp(0.175, 0.355, 0.1, 'The young man', 'In broad hat and lace collar, he lounges with his legs crossed.'),
    sp(0.807, 0.588, 0.11, 'Yellow breeches', 'A figure bends over the table in a dazzling striped costume.'),
    sp(0.908, 0.342, 0.06, 'The monkey', 'A monkey, a familiar emblem of foolish behaviour, watches the party from the side.'),
], 'https://en.wikipedia.org/wiki/Merry_Company_(Buytewech)')
A('Q4109849', 'Merry Trio', 'Three young revellers laugh and play, one in red holding a jug and glass while another saws at a violin.\nThis lively picture is attributed to Judith Leyster, though before 1903 it passed as the work of Frans Hals. The musician is thought to be Leyster herself, joining a scene that recalls the comic stage.', [
    sp(0.376, 0.161, 0.09, 'The man in red', 'Grinning broadly, he lifts his glass toward the rest of the company.'),
    sp(0.881, 0.182, 0.08, 'The violinist', 'The player, thought to be a self-portrait, throws back their head in song.'),
    sp(0.578, 0.182, 0.07, 'The third voice', 'A friend leans in from behind the others, laughing along with them.'),
], 'https://en.wikipedia.org/wiki/Merry_Trio')
A('Q5998624', 'Ill-Matched Marriage', 'A wealthy old woman caresses a young man and holds out a ring, while their companions grin, shout and help themselves.\nQuinten Massijs, painting around 1525, mocks a match made for money. Pairs of an old man and a young bride were the usual target; here the ages are reversed.', [
    sp(0.447, 0.252, 0.08, 'The bride', 'She gazes fondly at her young suitor, holding out a ring in her hand.'),
    sp(0.535, 0.295, 0.07, 'The young man', 'Handsome in his pink cap, he has an eye on her purse.'),
    sp(0.336, 0.168, 0.06, 'A mocking shout', 'Behind the unlikely couple a man bawls with his mouth wide open.'),
], 'https://en.wikipedia.org/wiki/Ill-Matched_Marriage')
A('Q10749451', "Abraham's Sacrifice", "An angel seizes an old man's wrist, and the knife drops from his hand above the bound body of his son.\nRembrandt painted this in 1635 and catches the single instant of rescue. Abraham has obeyed to the last moment, his great hand covering Isaac's face, before the messenger from heaven stops him.", [
    sp(0.344, 0.529, 0.08, 'The falling knife', "It hangs in mid-air, just released from the father's grip."),
    sp(0.291, 0.393, 0.08, "The angel's grip", "The angel catches the old man's wrist at the last possible moment."),
    sp(0.788, 0.626, 0.08, 'The hand over the face', "Abraham covers his son's eyes and presses back his head."),
], 'https://en.wikipedia.org/wiki/The_Sacrifice_of_Isaac_(Rembrandt)')
A('Q11777486', 'Mercury and Argus', 'A youth playing a pipe watches an old herdsman nod off beside a white cow under a tree.\nPeter Paul Rubens takes the story from Ovid, painted in the later 1630s. The cow is Io, a lover of Jupiter, and Argus is her watchman; once his eyes close, Mercury will reach for his sword.', [
    sp(0.206, 0.266, 0.09, 'Mercury', 'Still piping, he keeps a sharp eye on his victim.'),
    sp(0.637, 0.519, 0.09, 'Argus asleep', 'His head sinks onto his hand as the music does its work.'),
    sp(0.814, 0.646, 0.09, 'Io as a cow', 'Her mild white head is all that shows of the transformed girl.'),
], 'https://en.wikipedia.org/wiki/Mercury_and_Argus_(Rubens)')
A('Q11830152', 'The Money Changer', "An old man in spectacles studies a coin by the light of a hidden candle, walled in by ledgers and papers.\nRembrandt painted this at about twenty, in 1627. It is usually read as Christ's parable of the rich fool, who piled up wealth without thinking that his life might end that very night.", [
    sp(0.536, 0.31, 0.09, 'The spectacles', 'He peers closely through his lenses, absorbed in judging the little coin.'),
    sp(0.573, 0.41, 0.06, 'Hidden candle', 'His hand screens the flame that lights the whole picture.'),
    sp(0.702, 0.205, 0.11, 'Piles of paper', 'Ledgers and loose documents tower around him in high and unsteady heaps.'),
], 'https://en.wikipedia.org/wiki/The_Parable_of_the_Rich_Fool_(Rembrandt)')
A('Q13726955', 'History Painting', "A ruler with a sceptre stands before kneeling young men, while armour and shields lie heaped in the foreground.\nThis crowded, bright picture of 1626 is one of Rembrandt's earliest large works. Nobody knows for sure what story it tells, with more than a dozen suggestions made, and a face in the crowd may be the young painter's own.", [
    sp(0.305, 0.303, 0.08, 'The ruler', 'Crowned and holding a sceptre, he seems to deliver some solemn judgement.'),
    sp(0.671, 0.688, 0.09, 'The shield', 'A kneeling figure holds a round shield bearing a sunburst.'),
    sp(0.173, 0.798, 0.08, 'Heaped armour', 'Weapons and armour laid on the ground suggest a surrender or an oath.'),
], 'https://en.wikipedia.org/wiki/History_Painting_(Rembrandt)')
A('Q16599633', 'Samson Threatening His Father-in-Law', 'A richly dressed man with long hair shakes his fist at an old man who peers nervously from a small window.\nRembrandt painted this in 1635, a subject almost never tried by Dutch artists. Samson has come to see his wife and found that her father has given her to another; his revenge will soon set the fields alight.', [
    sp(0.415, 0.351, 0.08, "Samson's anger", 'His eyes flash and his lips curl beneath the moustache.'),
    sp(0.622, 0.334, 0.06, 'The clenched fist', "He brandishes his clenched hand right beneath the old man's little window."),
    sp(0.795, 0.146, 0.08, 'The father-in-law', 'Half hidden by the shutter, the old man looks out warily.'),
], 'https://en.wikipedia.org/wiki/Samson_Threatening_His_Father-In-Law')
A('Q16599636', 'Samson Betrayed by Delilah', "Samson sleeps in Delilah's lap while she lifts a lock of his hair and looks round to an armed man creeping up behind.\nRembrandt painted this small panel around 1629. The secret of Samson's strength lies in his hair, and everyone here except the sleeper knows what is about to happen.", [
    sp(0.541, 0.393, 0.09, 'Delilah', 'She turns her pale face upward toward her accomplice as if asking silently.'),
    sp(0.355, 0.133, 0.08, 'The lurking Philistine', 'With a weapon ready, he steps forward cautiously so as not to wake the sleeper.'),
    sp(0.359, 0.511, 0.07, 'The lock of hair', "Her fingers hold the very source of the sleeping man's great strength."),
], 'https://en.wikipedia.org/wiki/Samson_and_Delilah_(Rembrandt)')
A('Q16614604', 'The Wedding Feast of Samson', "A bride sits calm and upright at the centre of a noisy banquet, while her husband turns away to pose a riddle to his guests.\nRembrandt painted this in 1638. The feast follows the story in the book of Judges: Samson's riddle leads to a quarrel, and the marriage ends badly almost as soon as it begins.", [
    sp(0.566, 0.333, 0.08, 'The bride', 'Lit like an idol, she looks straight ahead, apart from the revels.'),
    sp(0.756, 0.422, 0.09, 'Samson', 'Leaning aside, he counts off the riddle on his fingers.'),
    sp(0.355, 0.458, 0.1, 'Carousing guests', 'On the far side diners flirt, drink and pay him no attention.'),
], 'https://en.wikipedia.org/wiki/The_Wedding_Feast_of_Samson')
A('Q18162181', 'Sarah Siddons as the Tragic Muse', 'The great actress sits on a raised throne among clouds, one arm resting and one hand lifted, with two shadowy figures behind her.\nJoshua Reynolds painted Sarah Siddons in 1784 as Melpomene, muse of tragedy. The figures of Pity and Terror, the emotions tragedy should stir, lurk in the gloom behind her chair.', [
    sp(0.554, 0.224, 0.08, 'Her upturned gaze', 'She looks away as if seized by some solemn thought.'),
    sp(0.843, 0.181, 0.07, 'Terror', 'A wild-eyed figure holds a cup in the shadows behind the great throne.'),
    sp(0.216, 0.165, 0.07, 'Pity', 'On the other side a bowed figure grasps a dagger.'),
], 'https://en.wikipedia.org/wiki/Sarah_Siddons_as_the_Tragic_Muse')
A('Q17319836', 'The Lute Player', 'A musician in a striped costume grins and glances sideways while strumming a lute.\nThis is a version of a well-known composition by Frans Hals, and is attributed to Judith Leyster. A drawing shows it existed by 1624, which would make it one of the earliest works linked with Leyster.', [
    sp(0.511, 0.228, 0.09, 'The sideways glance', 'Merry eyes slide sideways toward someone who stands outside the picture.'),
    sp(0.33, 0.753, 0.09, 'Strumming hand', 'Loose, quick strokes of paint give the playing hand a sense of movement.'),
    sp(0.534, 0.106, 0.08, 'The striped cap', 'A striped cap in red and dark bands frames the smiling, lively face.'),
], 'https://en.wikipedia.org/wiki/Copy_of_Lute_Player_by_Frans_Hals')
A('Q17321856', 'The Gazebo', 'A seated woman and a standing man look out from a leafy arbour toward the spires of a Gothic church.\nCaspar David Friedrich painted this in 1818. The two are turned away from us, as so often in his work, sharing with the viewer their quiet view across the garden to a church that seems half a vision.', [
    sp(0.554, 0.165, 0.1, 'The spires', 'Pale and airy, the Gothic church rises beyond the dense greenery of the garden.'),
    sp(0.141, 0.619, 0.09, 'The seated woman', 'She rests in the arbour with her face turned to the view.'),
    sp(0.835, 0.461, 0.09, 'The standing man', 'Wrapped in a long cloak, he keeps his own silent watch.'),
], 'https://en.wikipedia.org/wiki/The_Gazebo_(painting)')
A('Q17342000', 'Company in a Courtyard Behind a House', 'Two people sit at a little table in a sunny yard outside a red-roofed brick house, as a woman brings a glass of beer.\nPieter de Hooch painted this around 1663 to 1665. He loved the clear light on brickwork and the ordinary pleasures of a Dutch household, with everyone busy in a calm, well ordered space.', [
    sp(0.226, 0.782, 0.08, 'Squeezing a lemon', 'A woman presses lemon juice into a glass of wine.'),
    sp(0.399, 0.782, 0.08, 'The pipe smoker', 'A gentleman leans back comfortably at the little table, holding his long pipe.'),
    sp(0.667, 0.762, 0.07, 'Scrubbing brass', 'A servant standing by a tub polishes a gleaming pot.'),
], 'https://en.wikipedia.org/wiki/Company_in_a_Courtyard_Behind_a_House')
A('Q17405108', 'Laughing Fisherboy', 'A freckled boy with tousled fair hair grins broadly, arms folded across his coat, with dunes and sky behind him.\nFrans Hals painted a series of fisher children in the late 1620s. Quick, broken brushwork catches the laugh as if it might vanish, and gives an ordinary working child real presence.', [
    sp(0.439, 0.461, 0.11, 'The grin', 'Gaps in the teeth make the laugh all the more lively.'),
    sp(0.538, 0.753, 0.1, 'Folded arms', 'Hands clasped to his chest, he seems pleased with himself.'),
    sp(0.08, 0.482, 0.06, 'The dunes', 'A small figure and sandy hills place him by the sea.'),
], 'https://en.wikipedia.org/wiki/Laughing_Fisherboy')
A('Q18760265', 'Portrait of Herman Doomer', "A man in a broad black hat and a crisp white ruff turns his steady eyes toward the viewer.\nHerman Doomer was a successful Amsterdam cabinetmaker who worked in fashionable ebony. Rembrandt painted him in 1640, with a companion portrait of his wife, and the couple's son was later asked to copy both for his brothers and sisters.", [
    sp(0.484, 0.376, 0.1, 'The face', 'Warm light falls across a thoughtful face with a steady and direct expression.'),
    sp(0.421, 0.55, 0.11, 'The ruff', 'The starched white folds of the collar are painted with great care.'),
    sp(0.421, 0.218, 0.11, 'The hat', 'A sweeping black brim frames the head against the wall.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Herman_Doomer')
A('Q19326613', 'Unequal Love', 'A young man holding a lute looks out at us, while an older woman leans in with a ring and a fat purse.\nJudith Leyster painted this around 1631 on the old theme of the ill-matched couple. Coins and a candlestick on the table suggest money counts for more than love. The woman was painted over for many years.', [
    sp(0.198, 0.308, 0.08, 'The musician', 'His knowing glance out of the picture draws the viewer into the joke.'),
    sp(0.388, 0.281, 0.08, 'The offered ring', 'The older woman holds it up hopefully, as if pressing her suit.'),
    sp(0.609, 0.435, 0.07, 'The purse', 'Bulging with money, it appears to be her chief attraction for him.'),
], 'https://en.wikipedia.org/wiki/Unequal_Love')
A('Q21448755', 'The Risen Christ Appearing to Mary Magdalene', "At the mouth of a dark tomb a kneeling woman turns to find a man in a gardener's broad hat standing behind her.\nRembrandt painted this in 1638, following John's gospel. Mary Magdalene at first mistakes the risen Jesus for the gardener; dawn is breaking over the city as she begins to understand.", [
    sp(0.441, 0.459, 0.08, "The gardener's hat", "Christ appears in the humble gardener's guise that at first deceives her."),
    sp(0.555, 0.616, 0.08, 'Mary Magdalene', 'She twists round on her knees in surprise to face the stranger.'),
    sp(0.847, 0.586, 0.09, 'The angels', 'Two pale figures sit quietly beside the empty grave inside the tomb.'),
], 'https://en.wikipedia.org/wiki/Christ_and_St_Mary_Magdalen_at_the_Tomb')
A('Q21501589', 'Man with a Falcon', 'A bearded man in a plumed cap holds a hooded falcon on his wrist, emerging from deep brown shadow.\nPainted around 1661 and attributed to Rembrandt, though not without doubts, it has been thought to show Saint Bavo, a patron of falconers. Thick, rough paint builds the figure out of the darkness.', [
    sp(0.567, 0.323, 0.08, 'The face', 'Dark eyes look out steadily from beneath the brim of the plumed cap.'),
    sp(0.71, 0.507, 0.09, 'The falcon', 'The bird sits on his hand, a mark of noble sport.'),
    sp(0.579, 0.146, 0.09, 'Plumed cap', 'Feathers above the brow catch the light in heavy, textured strokes of paint.'),
], 'https://en.wikipedia.org/wiki/The_Knight_with_the_Falcon')
A('Q8355032', 'Rest on the Flight into Egypt', 'The Virgin sits on a rock nursing the Christ child, with a dark forest behind and a basket at her side.\nGerard David painted this around 1515 in Bruges. It is a moment of stillness on the journey away from Herod, while tiny scenes and a distant city carry the eye far into the landscape.', [
    sp(0.538, 0.313, 0.09, 'Mother and child', 'The Virgin bends her head gently over the child as the infant feeds.'),
    sp(0.814, 0.543, 0.08, 'The basket', 'A humble piece of luggage reminds us they are travelling.'),
    sp(0.84, 0.431, 0.06, 'Riders in the trees', "Tiny figures among the landscape recall the family's journey on the road."),
], 'https://en.wikipedia.org/wiki/Rest_on_the_Flight_into_Egypt_(David,_Madrid)')
A('Q27960485', 'General Sir David Baird Discovering the Body of Sultan Tipu', "A British officer in red stands above a heap of bodies in a dark gateway, lit by a soldier's lantern.\nDavid Wilkie painted this in 1839 for Baird's widow. It shows the end of the storming of Seringapatam in 1799, when Tipu Sultan, ruler of Mysore, was found among the dead. The staging exalts the conqueror.", [
    sp(0.573, 0.313, 0.11, 'General Baird', 'Upright and brightly lit, the general dominates the whole of the dark scene.'),
    sp(0.286, 0.563, 0.09, 'The lantern', 'Its warm glow is being used to search among the bodies of the fallen.'),
    sp(0.382, 0.835, 0.11, 'The fallen sultan', "The body of Tipu Sultan lies below, placed at the victor's feet."),
], 'https://en.wikipedia.org/wiki/Sir_David_Baird_Discovering_the_Body_of_Sultan_Tipoo_Sahib')
A('Q3793357', 'Bentheim Castle', 'A pale castle crowns a thickly wooded hill under a sky heaped with cloud.\nJacob van Ruisdael painted this in 1653 after travelling to the German borderlands. In reality the castle stands on a low rise; the painter turned it into a mountain, to make the building far grander and more remote.', [
    sp(0.316, 0.344, 0.1, 'The castle', 'Pale towers and steep roofs catch the light at the very summit of the hill.'),
    sp(0.4, 0.66, 0.1, 'Dense woodland', 'Dark trees of many different kinds climb the long slope below the walls.'),
    sp(0.544, 0.127, 0.11, 'Towering cloud', 'Great white masses of cloud add height and drama to the whole view.'),
], 'https://en.wikipedia.org/wiki/Bentheim_Castle_(painting)')
A('Q3888844', 'The Rainbow Landscape', 'A broad Flemish countryside glows after rain, with carts, cattle and ducks beneath a great rainbow.\nPeter Paul Rubens painted this around 1636, when he had bought a country estate, and it pairs with his view of that house, Het Steen. It is a celebration of harvest, plenty and peace.', [
    sp(0.563, 0.08, 0.07, 'The rainbow', 'Its arc sweeps across the sky as the storm clears.'),
    sp(0.081, 0.675, 0.09, 'The hay cart', 'A loaded farm wagon rolls slowly home along the winding country track.'),
    sp(0.793, 0.852, 0.09, 'Ducks on the water', 'A flock of birds splashes about in the stream in the lower corner.'),
], 'https://en.wikipedia.org/wiki/The_Rainbow_Landscape_(1636)')
A('Q3900153', 'Perseus and Andromeda', 'A young hero in armour takes the hand of a pale, unclothed princess, while a winged horse waits and a figure of Victory crowns him.\nRubens painted this around 1622. Perseus has just slain the sea monster, using the head of the Gorgon on his shield, and small cupids bustle to free Andromeda.', [
    sp(0.163, 0.399, 0.09, 'Andromeda', 'Shy and luminous, she stands before her rescuer, at last freed from her rock.'),
    sp(0.504, 0.479, 0.07, "The Gorgon's head", "Medusa's deadly face still stares out from the polished surface of the shield."),
    sp(0.854, 0.257, 0.11, 'Pegasus', 'The winged horse fills the right side with white feathers.'),
], 'https://en.wikipedia.org/wiki/Perseus_and_Andromeda_(Rubens)')
A('Q6126670', 'Lady and Her Cook', 'A maid shows a pail of fish to her seated mistress in a tiled courtyard beside a canal.\nPieter de Hooch painted this around 1660. The everyday task of choosing supper is bathed in warm evening light, and a gate leads the eye out to the water and the city beyond.', [
    sp(0.55, 0.527, 0.08, 'The mistress', 'She looks up from the needlework in her lap to consider the fish.'),
    sp(0.641, 0.534, 0.08, 'The brass pail', 'The maid holds up the gleaming pail with its catch for approval.'),
    sp(0.225, 0.449, 0.07, 'Beyond the fence', 'A path beyond the trellis gate leads toward the canal and the houses.'),
], 'https://en.wikipedia.org/wiki/Lady_and_Her_Cook')
A('Q40047099', 'Ambrosius Volmar Keller', "A solemn man in a fur-collared russet robe holds a book, with vine leaves and a rocky landscape behind him.\nHans Baldung painted this canon of a Strasbourg church in 1538. It is Baldung's largest portrait, probably the last, and the only one with a landscape, marking the sitter's new dignity.", [
    sp(0.441, 0.376, 0.09, 'The canon', 'His firm profile and steady gaze convey a sense of gravity and standing.'),
    sp(0.611, 0.751, 0.08, 'The book', 'Held in both hands, it speaks of learning and office.'),
    sp(0.256, 0.125, 0.1, 'The vine', 'Its broad leaves hang overhead, and their meaning remains something of a puzzle.'),
], 'https://en.wikipedia.org/wiki/Ambrosius_Volmar_Keller_(Baldung)')
A('Q3761428', 'Christ on the Cross between the Two Criminals', "Three crosses crowd the sky as a mounted soldier drives a lance into Christ's side.\nPainted around 1620 for an Antwerp church, this was long given to Rubens but is now credited by its museum to the young Anthony van Dyck, who worked in Rubens's studio. The violence presses close upon the mourners below.", [
    sp(0.467, 0.266, 0.08, 'The lance thrust', "The soldier pierces Christ's side to make sure of death."),
    sp(0.877, 0.73, 0.1, 'The mourners', 'Grieving figures turn away at the foot of the cross.'),
    sp(0.45, 0.144, 0.08, 'Christ', 'His head has fallen to one side beneath the sign fixed above it.'),
], 'https://en.wikipedia.org/wiki/Christ_on_the_Cross_(Rubens)')
A('Q52251659', 'Alexander the Great Taming Bucephalus', 'A young rider sits firmly on a rearing black horse, while onlookers recoil and marvel around him.\nBenjamin Haydon painted this in 1826, studying horses at a cavalry riding school. The boy Alexander has mastered a mount no one else could manage, to the astonishment of his father and mother.', [
    sp(0.386, 0.317, 0.08, 'Young Alexander', 'Calm and upright on its back, the boy holds the restless animal in check.'),
    sp(0.539, 0.456, 0.11, 'Bucephalus', 'The great black horse arches its neck and stamps beneath its new master.'),
    sp(0.82, 0.308, 0.08, 'His mother', 'A woman in white raises her hand in alarm as she watches the boy.'),
], 'https://en.wikipedia.org/wiki/Alexander_the_Great_Taming_Bucephalus')
A('Q52253910', 'Jessica', "A young woman in a red hat with a white plume leans from a window against a wall of glowing yellow.\nJ. M. W. Turner showed this in 1830, taking Shylock's daughter from The Merchant of Venice. Critics attacked its blazing colour and unusual manner, but the Earl of Egremont bought it for Petworth.", [
    sp(0.516, 0.259, 0.1, 'The plumed hat', 'A deep red brim and a curling white feather crown the young figure.'),
    sp(0.539, 0.392, 0.08, 'Her face', 'She looks out from the window as if watching the life in the street.'),
    sp(0.89, 0.696, 0.08, 'At the window', 'Her hand rests on the frame as she leans forward.'),
], 'https://en.wikipedia.org/wiki/Jessica_(Turner)')
A('Q52257225', 'Woman in a Red Dress', "A Black woman in a white headcloth and red bodice tilts her head at a stone window with a red curtain behind.\nThe picture is attributed to Gabriel Metsu and dated to the 1660s. The bodice resembles one in a portrait of the painter's wife, which suggests that the sitter was someone known to Metsu's household.", [
    sp(0.428, 0.392, 0.1, 'Her expression', 'A sidelong, thoughtful look gives the sitter a strikingly distinct and individual presence.'),
    sp(0.451, 0.563, 0.1, 'The red bodice', 'Its rich warm colour is set off by the white sleeves and headcloth.'),
    sp(0.492, 0.897, 0.09, 'Carved relief', 'Playful children are sculpted on the stone below the sill.'),
], 'https://en.wikipedia.org/wiki/Woman_in_a_Red_Dress')
A('Q50937931', "David Garrick and Susannah Cibber in Venice Preserv'd", "A man raises a dagger while a kneeling woman clutches his arm, beneath a lantern and a moonlit view of Venice.\nJohann Zoffany painted this around 1762, showing two stars of the London stage in Thomas Otway's tragedy. The actors wear the fashions of their own day, and the backdrop is the scenery of Drury Lane.", [
    sp(0.298, 0.196, 0.08, 'The raised dagger', 'The climax of the tragic scene is frozen here in the middle of a gesture.'),
    sp(0.591, 0.492, 0.08, 'Belvidera', 'Susannah Cibber, in character, pleads with him with both of her hands.'),
    sp(0.834, 0.052, 0.04, 'Painted moon', 'Stage moonlight falls softly on a painted view of the city of Venice.'),
], 'https://en.wikipedia.org/wiki/Venice_Preserv%27d_(painting)')
A('Q28050222', 'Sir Edwin Landseer in His Studio', "A small figure works at the paw of an enormous clay lion in a raftered studio, with two more lions behind.\nJohn Ballantyne shows Edwin Landseer around 1865, modelling the great lions that now sit at the foot of Nelson's Column. The painter of animals had turned sculptor, in a borrowed studio.", [
    sp(0.5, 0.353, 0.11, 'The great lion', 'The full-size model of the reclining beast towers over its modest maker.'),
    sp(0.603, 0.544, 0.07, 'Landseer', 'Perched beside the enormous paws, the artist carefully shapes the wet clay.'),
    sp(0.844, 0.748, 0.08, 'Drawings and tools', 'Sketches, buckets and tools litter the floor around the foot of the plinth.'),
], 'https://en.wikipedia.org/wiki/Sir_Edwin_Landseer_in_His_Studio')
A('Q15707415', 'Louis XIII Crowned by Victory', 'A king in black armour stands firmly as a winged figure holds a laurel wreath above his head.\nPhilippe de Champaigne painted this around 1635, probably for Cardinal Richelieu, to celebrate the royal victory at the siege of La Rochelle. A view of the port appears at the lower right.', [
    sp(0.383, 0.167, 0.07, 'The king', 'With one hand on his hip, the king poses with cool and easy authority.'),
    sp(0.435, 0.084, 0.07, 'Laurel wreath', 'The leafy reward of a conqueror hovers just above the royal head.'),
    sp(0.92, 0.751, 0.08, 'The port', 'A distant harbour in the background recalls the city that was captured.'),
], 'https://en.wikipedia.org/wiki/Louis_XIII_Crowned_by_Victory')
A('Q16965240', 'Florinda', "A group of young women, partly undressed, lounge and dry themselves beside a pool in a shady park.\nFranz Xaver Winterhalter painted this in 1853 from a Spanish legend. King Roderic, spying on the bathers, chooses Florinda, and her father's revenge for what follows brings the Moors into Spain. The scene is staged like a pageant.", [
    sp(0.692, 0.53, 0.09, 'Florinda', 'At rest in the centre right, she is the one singled out.'),
    sp(0.264, 0.753, 0.1, 'The bathers', 'Companions chat together and arrange their clothes and hair beside the quiet water.'),
    sp(0.325, 0.126, 0.08, 'The watching tower', 'Old buildings glimpsed among the trees hint at the presence of the hidden king.'),
], 'https://en.wikipedia.org/wiki/Florinda_(Winterhalter)')
A('Q17020127', 'Leda and the Swan', 'A powerfully built nude woman curls around a great white swan, whose beak reaches up to her lips.\nRubens painted this around 1601 in Italy, working from a lost composition by Michelangelo known through copies and prints. In the myth the god Jupiter took the shape of a swan to approach Leda.', [
    sp(0.6, 0.32, 0.09, 'The kiss', 'Bird and woman meet in the closed circle of the design.'),
    sp(0.196, 0.624, 0.11, 'The swan', 'Its broad white wing spreads out across the dark folds of cloth.'),
    sp(0.264, 0.896, 0.08, 'The foot', 'The flexed toes show just how closely Rubens studied the living body.'),
], 'https://en.wikipedia.org/wiki/Leda_and_the_Swan_(Rubens)')
A('Q14922848', 'Young Woman Stringing Pearls', "A girl in satin and lace bends over her work, threading pearls at a table covered with a rich carpet.\nFrans van Mieris the Elder, the leading painter of Leiden's polished manner, painted this in 1658. Every texture is rendered minutely, from the knotted wool to the gleam of silk, while a maid waits in shadow.", [
    sp(0.515, 0.38, 0.08, 'Lowered eyes', 'With eyes cast down, the girl gives her whole attention to the delicate task.'),
    sp(0.251, 0.616, 0.07, 'Threading pearls', 'Her fine fingers carefully draw the thread through each small bead in turn.'),
    sp(0.222, 0.772, 0.1, 'The carpet', 'A thick and heavily patterned woven cloth covers the top of the table.'),
], 'https://en.wikipedia.org/wiki/Young_Woman_Stringing_Pearls')
A('Q13099109', 'Morning Ride on the Beach', 'Three riders walk their horses down across pale sand toward the sea, seen from behind.\nAnton Mauve, a leader of the Hague School, painted this at Scheveningen in 1876. Soft blues and sandy yellows give the air of a cool bright morning, with bathing huts waiting near the water. Nothing dramatic happens at all.', [
    sp(0.39, 0.593, 0.08, 'The grey horse', 'The pale coat of the horse almost seems to melt into the sand.'),
    sp(0.645, 0.44, 0.11, 'Riders in black', 'Two companions follow along the beach on their darker horses, dressed in black.'),
    sp(0.32, 0.37, 0.04, 'Bathing huts', 'Small white bathing cabins stand waiting along the edge of the quiet shore.'),
], 'https://en.wikipedia.org/wiki/Morning_Ride_on_the_Beach')
A('Q132355548', "Christ's Entry into Jerusalem", 'Christ rides a dark donkey through a pressing crowd that spreads cloaks in the road.\nBenjamin Haydon spent years on this huge canvas, first showing it around 1820. Into the crowd he put faces of famous people, among them the poets Wordsworth and Keats, along with Hazlitt, Newton and Voltaire.', [
    sp(0.417, 0.178, 0.08, 'Christ', 'A pale halo marks him out clearly above the heads of the throng.'),
    sp(0.468, 0.446, 0.08, 'The donkey', "The animal's dark head faces straight out of the picture toward the viewer."),
    sp(0.895, 0.611, 0.08, 'A kneeling woman', 'Richly dressed, she looks up as she spreads her mantle.'),
], 'https://en.wikipedia.org/wiki/Christ%27s_Entry_into_Jerusalem_(Haydon)')
A('Q119668889', 'Wellington at Sorauren', 'An officer on a white horse picks a way along a dizzy mountain path, led by local guides.\nThomas Jones Barker painted this in 1853, showing the Duke of Wellington, then a marquess, in the Pyrenees in 1813. The battle of Sorauren stopped a French attempt to relieve the besieged city of Pamplona.', [
    sp(0.431, 0.354, 0.09, 'Wellington', 'Calm in the saddle, the commander looks steadily along the path toward the front.'),
    sp(0.64, 0.481, 0.08, 'The guide', 'A local man on foot points out the way that lies ahead.'),
    sp(0.843, 0.586, 0.08, 'The waterfall', 'A sheer drop beside the path adds to the danger.'),
], 'https://en.wikipedia.org/wiki/Wellington_at_Sorauren')
A('Q119823311', 'The Festival of the Opening of the Vintage at Mâcon', 'Dancers celebrate on a hillside above a wide river valley flooded with hazy light.\nJ. M. W. Turner showed this in 1803, after crossing Burgundy during a short peace with France. The view owes much to the Thames at Richmond, and its golden calm pays homage to Claude Lorrain. The scene feels like a festival.', [
    sp(0.453, 0.205, 0.09, 'The sunlit sky', 'A blaze of hazy light fills the sky and the whole middle distance.'),
    sp(0.626, 0.814, 0.11, 'The dancers', 'Harvest revellers gather and dance together on the slope in the foreground.'),
    sp(0.374, 0.614, 0.09, 'The bridge', 'A long line of arches spans the broad river as it winds below.'),
], 'https://en.wikipedia.org/wiki/The_Festival_of_the_Opening_of_the_Vintage_at_M%C3%A2con')
A('Q3610098', 'Pallas Athena', "A youthful figure in a gleaming helmet, holding a spear and shield, turns in profile out of the darkness.\nThe painting dates from the mid 1650s. Most read it as Athena, with an owl on the helmet and Medusa on the shield, though others have proposed Alexander the Great, and many now see Rembrandt's workshop in it.", [
    sp(0.522, 0.16, 0.09, 'The plumed helmet', 'Bright highlights flash on the polished metal and on the soft feathers.'),
    sp(0.489, 0.401, 0.08, 'The face', "Soft, youthful features leave the figure's identity open to much argument."),
    sp(0.434, 0.84, 0.11, 'The shield', 'Barely visible in the gloom, it carries the fearsome head of the Gorgon.'),
], 'https://en.wikipedia.org/wiki/Pallas_Athena_(Rembrandt)')
A('Q3686309', 'The Concord of the State', 'Armed horsemen muster around a chained lion in a sketch painted almost entirely in browns.\nRembrandt made this panel in the early 1640s, about the time of The Night Watch. It is an allegory of the Dutch Republic and Amsterdam, calling for unity in arms; its exact programme is still discussed.', [
    sp(0.303, 0.759, 0.08, 'The chained lion', 'The lion, bound with a chain, is a symbol that stands for the Republic.'),
    sp(0.705, 0.49, 0.09, 'Horsemen', 'Riders in armour crowd forward together with their long lances held high.'),
    sp(0.377, 0.448, 0.08, 'A lone rider', 'One mounted figure turns away toward the army gathered in the distance.'),
], 'https://en.wikipedia.org/wiki/Concord_of_the_State')

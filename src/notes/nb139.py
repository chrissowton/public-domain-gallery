# Batch 139: paintings from the National Gallery, London.
M = 'https://www.nationalgallery.org.uk/paintings/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['National Gallery: ' + title, M + slug]])

A('Q26705970', 'jan-wijnants-a-landscape-with-a-ruined-archway', 'A Ruined Archway with Sheep', 'Low evening light slants through a ruined archway and picks out a shepherdess and her sheep, which cast long shadows across the track. Slender trees rise beside the broken walls under banks of cloud.\nWijnants painted this in 1667, drawing on the countryside around Haarlem, where ruins still recalled the wars with Spain nearly a century before. The figures and animals were added by Adriaen van de Velde, a frequent collaborator.', [
    sp(0.22, 0.36, 0.13, 'The broken arch', 'The tall arch of crumbling brick frames the sky and gives the gentle pastoral scene a sense of long-past history.'),
    sp(0.43, 0.75, 0.1, 'The flock', "Van de Velde's sheep wander through a pool of sunlight, their pale fleeces standing out against the darkening ground."),
])
A('Q26706201', 'sir-william-boxall-self-portrait-at-the-age-of-about-nineteen', 'Self-Portrait at about Nineteen', 'A young man with cropped brown hair looks steadily out from a dark background, his pale face set off by a white collar and black neckcloth.\nBoxall painted himself around 1819, shortly before entering the Royal Academy Schools, and gave the picture to his sister Anne. He went on to earn his living mainly by portraiture and in 1866 became the second Director of the National Gallery.', [
    sp(0.49, 0.31, 0.13, 'The direct gaze', 'Lit from the front and side, the eyes and mouth give an earnest, rather wary impression of the young student.'),
    sp(0.47, 0.55, 0.1, 'Collar and neckcloth', 'The flash of white linen and the black cloth separate the face from the dark coat below.'),
])
A('Q26707750', 'jan-wijnants-peasants-driving-cattle-and-sheep', 'Peasants Driving Cattle and Sheep by a Sandhill', 'A great sunlit dune rises on the right as two peasants drive sheep and cattle along a winding track. Two sportsmen with guns and dogs come over the hill, and a sky heaped with cloud fills most of the panel.\nThe sandy country lies near Haarlem, a few miles inland from the North Sea. The shrinking figures lead the eye far into the distance, and were probably added by Adriaen van de Velde.', [
    sp(0.64, 0.75, 0.13, 'The sandhill', 'Warm light on the pale sand and scrubby turf makes the dune the brightest and most solid feature of the landscape.'),
    sp(0.43, 0.38, 0.14, 'Towering clouds', 'White clouds billow across the blue, giving the small picture a sense of airy space.'),
])
A('Q26707875', 'john-linnell-samuel-rogers', 'Samuel Rogers', 'An elderly man in a black coat stands before us, head tilted, with a faint and knowing smile. The room behind him is brushed in loosely in warm browns.\nSamuel Rogers was a poet and a noted art collector who served as a trustee of the National Gallery. This 1846 version repeats a portrait Linnell painted in 1835. Only the face is highly finished. Linnell hoped to have it engraved as a print, but that never happened.', [
    sp(0.52, 0.31, 0.13, 'The finished face', 'Fine, careful modelling of the bald head, dark brows and thin mouth contrasts with the sketchy handling elsewhere.'),
    sp(0.29, 0.82, 0.09, 'The hand', "A hand tucked at the sitter's side gives an easy, informal air to the pose."),
])
A('Q26708000', 'frederick-de-moucheron-figures-in-an-italian-garden', 'Figures in an Italian Garden', 'Tall cypresses and umbrella pines surround a garden with statues, a stone bath and an orange tree in a tub. Elegant men in Dutch dress of the 1660s stand near the water while peasant women climb the slope.\nMoucheron probably never visited Italy, and built this imagined garden from the drawings of artists who had. The small figures were probably painted by Adriaen van de Velde. What story they act out is unknown.', [
    sp(0.91, 0.55, 0.08, 'Classical statue', 'Life-sized goddesses on plinths lend the garden its air of ancient Rome.'),
    sp(0.85, 0.81, 0.08, 'Man at the bath', 'His bright blue breeches and stockings make a small, vivid accent as he leans over the stone basin.'),
])
A('Q26708031', 'willem-van-mieris-a-woman-and-a-fish-pedlar-in-a-kitchen', 'A Woman and a Fish Pedlar in a Kitchen', 'Framed by a stone arch and a heavy curtain, a young woman buys fish from an old pedlar. Game hangs beside them, a cabbage gleams on the sill and a cat looks up from below.\nPainted in 1713, the scene shows off the minute finish of the Leiden fine painters. Scales, fur, feathers and wicker are each rendered in turn. The carved relief beneath, showing the sea nymph Galatea, lends an ordinary kitchen a grander air.', [
    sp(0.46, 0.42, 0.09, 'The young buyer', "Her white cap and smooth face are the brightest point in the niche as she considers the pedlar's wares."),
    sp(0.71, 0.92, 0.05, 'The cat', 'The tortoiseshell cat peers upwards with evident interest in the fish on the ledge above.'),
    sp(0.32, 0.86, 0.09, 'Carved relief', 'A painted stone carving of figures in the waves imitates sculpture below the busy kitchen scene.'),
])
A('Q26708327', 'hendrick-sorgh-a-woman-playing-cards-with-two-peasants', 'A Woman Playing Cards with Two Peasants', "A woman in a red jacket reaches for her winnings as her opponent looks downcast, a jug in his hand. A second man with a pipe watches and smiles.\nThe duck and basket of eggs suggest the men were on their way to or from market. She may have lured a victim into a game, or he may be losing on purpose to win her favour. The oval panel pairs with Sorgh's Two Lovers at Table.", [
    sp(0.22, 0.47, 0.1, 'The winning woman', 'Leaning forward in her bright jacket, she is clearly in command of the table.'),
    sp(0.76, 0.78, 0.09, 'The basket of eggs', 'Set on the floor with the duck, it hints at the market takings that are now at risk.'),
])
A('Q26493101', 'jan-van-der-heyden-a-farm-among-trees', 'A Farm among Trees', 'A screen of trees half hides a farm or mill house beside a still, shadowed pool, under a bright sky with rolling grey clouds. A cowherd dangles a leg in the water while a sheep drinks nearby.\nVan der Heyden is best known for crisp town views, so this hazy, quiet landscape is unusual for him. A punt moored at the far right is the only hint of what lies beyond the trees.', [
    sp(0.67, 0.73, 0.11, 'The hidden building', 'Walls and roof are only loosely suggested through the leaves, so that the house seems to melt into the wood.'),
    sp(0.3, 0.2, 0.14, 'Sunny spells', 'Broken cloud over blue sky suggests a day of bright intervals, while the foreground stays in deep shade.'),
])
A('Q26508702', 'barent-fabritius-the-adoration-of-the-shepherds', 'The Adoration of the Shepherds', 'In a bleak, shadowy stable, Mary kneels with lowered eyes over the child, whose small body seems to be the main source of light. Joseph stands behind her, shepherds crowd close, and an ox and ass look on.\nFabritius, a follower of Rembrandt, painted this in 1667. Its plain, homely Mary reflects the Dutch Protestant taste for small, intimate religious pictures in place of grand altarpieces.', [
    sp(0.36, 0.63, 0.1, 'The shining child', 'Wrapped in white cloth, the infant glows and lights the faces gathered around.'),
    sp(0.68, 0.39, 0.08, 'The little girl', 'Her white bonnet catches the light as she watches, almost smiling.'),
])
A('Q26512439', 'wybrand-hendriks-fruit-flowers-and-dead-birds', 'Fruit, Flowers and Dead Birds', 'A pineapple, grapes, peaches and a crimson cockscomb spill from a basket against a soft green woodland, while two dead snipe lie on the marble ledge below.\nHendriks built the heap on a steep diagonal, as though the weight of the pineapple had tipped it over. Painted around 1780, it appeals to taste, touch and smell as well as sight. Hendriks also worked as a portrait painter and museum curator.', [
    sp(0.35, 0.11, 0.12, 'The pineapple', 'A costly rarity, it crowns the arrangement and seems to set the whole pile leaning.'),
    sp(0.26, 0.84, 0.1, 'Dead game birds', 'The limp snipe, with their long bills, end the diagonal and contrast with the plump ripe fruit.'),
])
A('Q26521388', 'probably-by-jan-van-goyen-a-cottage-on-a-heath', 'A Cottage on a Heath', 'A sandy bank catches the sun beneath a wide, cloudy sky. Small trees with new leaves half hide a cottage, and tiny figures, including two men chatting on a dune, are tucked into the scene.\nThought to be an early work of about 1629, probably by Jan van Goyen, it shows the thin, loose paint and muted colours for which he became known. Cleaning in 1958 removed later additions and revealed a monogram.', [
    sp(0.74, 0.63, 0.09, 'Figures on the dune', 'Two men pause to talk on the rise, small dark shapes against the pale sky.'),
    sp(0.45, 0.63, 0.1, 'The cottage', 'Its roof barely shows among the trees, part of the land rather than a feature apart.'),
])
A('Q26700490', 'possibly-by-jan-lingelbach-roman-street-scene-with-card-players', 'Roman Street Scene with Card Players', 'Men crowd around a game of cards in a Roman street, where a player in a red coat has just laid down an ace. A dog noses the ground, a stone fountain splashes and a tall house stands against a deep blue sky.\nThe picture belongs to the everyday street scenes made popular by northern painters in Rome. It is possibly by Jan Lingelbach, and has a quiet, slightly melancholy mood.', [
    sp(0.25, 0.73, 0.12, 'The card game', 'The players bend intently over their cards, caught in a patch of light at the foot of the wall.'),
    sp(0.86, 0.52, 0.09, 'The fountain', 'Its broad stone basins close the right side and place the scene firmly in Rome.'),
])
A('Q26507900', 'quiringh-van-brekelenkam-an-interior-with-a-man-and-a-woman-seated-by-a-fire', 'A Man and a Woman Seated by a Fire', 'A woman sits in light from a high window beside a table with bread, cheese and ham on a linen cloth, while a man smokes by the hearth. Clean pots and pans surround them.\nThe scene is imagined rather than a portrait of real people. Painted in 1653, five years after the northern Netherlands won independence, it honours good housekeeping and domestic harmony.', [
    sp(0.5, 0.53, 0.11, 'The housewife', 'She looks towards us from her work, her white collar and yellow bodice catching the daylight.'),
    sp(0.19, 0.52, 0.11, 'The smoker', 'Seated in the shadow of the great chimney, the man draws on his long pipe.'),
])
A('Q26508302', 'johannes-bosboom-the-interior-of-the-bakenesserkerk-haarlem', 'The Bakenesserkerk, Haarlem', 'Golden light pours through the windows of a church aisle, washing over cream walls, stone pillars and brass chandeliers. A man in a red cloak stands on the left, and women in white caps sit in the pews.\nBosboom, a specialist in church interiors, dressed his figures in seventeenth-century costume. Painted around 1870, the loose brushwork reads as rough texture up close and as sunlit space from further off.', [
    sp(0.27, 0.4, 0.1, 'Glowing windows', 'The brightest paint is here, where daylight floods in and becomes the real subject of the picture.'),
    sp(0.24, 0.8, 0.08, 'Man in a red cloak', 'His single note of warm colour gives scale to the lofty interior.'),
])
A('Q26510897', 'jan-hackaert-and-nicolaes-berchem-a-stag-hunt-in-a-forest', 'A Stag Hunt in a Forest', 'Riders and hounds close in on a stag splashing through still water beneath a high canopy of birches. A rider on a white horse looks on, and a boy with a horn wades in from the right.\nThis was a joint work: Hackaert painted the airy forest and Nicolaes Berchem the figures and animals. Hunting was an aristocratic pastime, and the picture once belonged to the future George IV.', [
    sp(0.18, 0.77, 0.11, 'Rider on a white horse', 'The pale horse and red coat stand out sharply and lead the eye into the chase.'),
    sp(0.45, 0.78, 0.11, 'The stag at bay', 'Surrounded by dogs in the shallows, the stag is at the centre of the action.'),
])
A('Q26521877', 'willem-duyster-two-men-playing-tric-trac-with-a-woman-scoring', 'Two Men Playing Tric-trac', "Two men bend over a board of tric-trac, a form of backgammon, while a woman chalks the score on its side. One companion smokes, lost in thought, and another lights a pipe.\nNobody speaks or meets another's eye: everything passes through the game. Unlike many Dutch gaming scenes, there is no drink or obvious moral warning, only quiet concentration in a plain room lit from the left.", [
    sp(0.13, 0.51, 0.11, 'The scorer', 'Her red sleeve and broad white collar frame her as she keeps count with a piece of chalk.'),
    sp(0.38, 0.53, 0.1, 'The game board', "Set on a patterned carpet, which carries the painter's signature, it draws every gaze."),
])
A('Q26522315', 'jan-van-os-fruit-flowers-and-a-fish', 'Fruit, Flowers and a Fish', 'Grapes, peaches, a split melon, a pomegranate, roses and hollyhocks tumble over a stone ledge, with a fish gleaming on a pewter plate.\nPainted in 1772, this showy display was probably assembled from drawings, not from one real arrangement. Some fruit is already blemished. The fly and butterfly may speak of passing time, while the pomegranate and fish can carry Christian meanings.', [
    sp(0.45, 0.21, 0.09, 'The split pomegranate', 'Its burst skin shows glistening red seeds, a traditional sign of resurrection.'),
    sp(0.69, 0.86, 0.11, 'Fish on pewter', 'The silvery fish and reflective plate offer a cool contrast to the warm fruit around.'),
])
A('Q26692012', 'jan-van-os-dutch-vessels-in-calm-water', 'Dutch Vessels in Calm Water', 'Boats rest on glassy water beneath a great sky of soft cloud that fills most of the panel. A small craft glides towards us, and on the right a passenger vessel with red sails flies the flag of the Dutch East India Company.\nVan Os was better known for flower painting. Here, late in the eighteenth century, he looks back more than a hundred years to the calm seascapes of Willem van de Velde and Jan van de Cappelle.', [
    sp(0.89, 0.7, 0.1, 'Red sails', 'The warm sail and flags give the right side its weight and colour.'),
    sp(0.14, 0.83, 0.09, 'The approaching boat', 'A man in a red hat points towards the open sea from this low, broad craft.'),
])
A('Q26512295', 'dirck-van-delen-an-architectural-fantasy', 'An Architectural Fantasy', 'Dark marble columns and arches of a grand loggia open onto a bright square of ornate palaces, statues and a fountain, where elegantly dressed people stroll.\nNo such place existed. Van Delen invented it from classical and Italian Renaissance forms, using careful perspective and light to make it convincing. The figures were probably added by another painter, and the man in the foreground may portray a patron or friend.', [
    sp(0.26, 0.32, 0.14, 'The loggia', "Richly carved stone, niches and balustrades show off the painter's command of perspective."),
    sp(0.6, 0.85, 0.1, 'Strolling company', 'The group in black and red gives scale and life to the imaginary square.'),
])

# Batch 157: paintings from the Walters Art Museum.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('WAM35167', 'River View with Fishermen', 'A wide, still river runs back into the distance beside a bank crowded with rounded trees, under a sky of heaped clouds.\nSalomon van Ruysdael was a pioneer of the tonal landscape, a Dutch invention in which a narrow range of colour evokes the pale light of overcast skies. The bank runs both across the picture and back into depth, drawing the eye along the water.', [
    sp(0.712, 0.387, 0.15, 'Great willow', 'A heavy, leaning tree rises above the others on the right bank.'),
    sp(0.264, 0.855, 0.1, 'Mirror of water', 'The calm river repeats the dark shapes of the trees along its surface.'),
    sp(0.5, 0.72, 0.07, 'Men by the bank', "Small figures work at the water's edge under the low branches."),
], ['Walters Art Museum: River View with Fishermen', 'https://purl.thewalters.org/art/37.351'])
A('WAM35625', 'The Medieval Walls of Nijmegen', 'The old walls and towers of Nijmegen rise above the Waal River in the eastern Netherlands, while a crowded ferry crosses in front of them.\nJan van Goyen travelled widely in search of scenic views. Much of the beauty here lies in simple effects: sky and stone reflected in the water, set against the dry surfaces of buildings and earth, all in a cool, limited range of tones.', [
    sp(0.85, 0.319, 0.07, 'Castle tower', 'A tall square tower, remnant of the medieval castle, crowns the hill.'),
    sp(0.342, 0.864, 0.11, 'The ferry', 'Travellers, farmers and their cows are carried across the river to market.'),
    sp(0.136, 0.652, 0.06, 'Sailing boat', 'A single brown sail stands out against the hazy far shore.'),
], ['Walters Art Museum: The Medieval Walls of Nijmegen', 'https://purl.thewalters.org/art/37.375'])
A('WAM26502', 'Saint Matthew', "The evangelist Matthew pauses over his book and looks up as a winged child brings him inspiration for his Gospel.\nThe painting belonged to a series of the Four Evangelists. Joachim Wtewael twists the saint's body into a tight space against a black background to convey strain and concentration, a deliberately artful manner that was growing old-fashioned as other Dutch painters turned towards naturalism.", [
    sp(0.165, 0.167, 0.12, 'Angel', 'The winged figure leans in from behind, reaching down towards the pages.'),
    sp(0.572, 0.647, 0.1, 'Counting fingers', 'The raised hand suggests the saint is working through a point in his mind.'),
    sp(0.806, 0.877, 0.09, 'Hourglass', 'A small hourglass stands beside the book, a reminder that time runs out.'),
], ['Walters Art Museum: Saint Matthew', 'https://purl.thewalters.org/art/37.2617'])
A('WAM6636', 'Shipwreck in a Storm', "Ships break up on a heaving sea below dark clouds, while survivors struggle onto the shore.\nWillem van Diest filled his seascapes with vivid incident. Sermons and popular books of the time encouraged Dutch viewers to draw lessons from such scenes, so a picture of a foundering ship could prompt thoughts of the soul's dangerous voyage through life.", [
    sp(0.549, 0.637, 0.13, 'Foundering ship', 'A vessel heels over in the surf with its torn sail flapping.'),
    sp(0.132, 0.8, 0.09, 'On the shore', 'Figures wave and haul in whatever the waves have thrown up.'),
    sp(0.203, 0.607, 0.09, 'Second ship', 'Another ship rides out the storm farther off, its masts bare.'),
], ['Walters Art Museum: Shipwreck in a Storm', 'https://purl.thewalters.org/art/37.877'])
A('WAM22565', 'Winter Landscape', 'A bare tree stands before a snowbound village as travellers make their way along the road at the end of a winter day.\nJoos de Momper painted in Antwerp during the Little Ice Age, when winters were far colder than now and war made life harder still. Muted colour and a lacework of leafless branches give the scene its bleak, hushed mood.', [
    sp(0.285, 0.328, 0.14, 'Bare tree', 'Its dark, twisting branches make a stark pattern against the pale sky.'),
    sp(0.692, 0.849, 0.11, 'Travellers', 'A loaded horse and several people trudge along the snowy road.'),
    sp(0.203, 0.432, 0.06, 'Church spire', 'A pointed steeple marks the centre of the village under its white roofs.'),
], ['Walters Art Museum: Winter Landscape', 'https://purl.thewalters.org/art/37.363'])
A('WAM21710', 'Two Peasants in an Inn', 'A grinning drinker hugs a large jug while a companion in a red cap stands behind in the gloom.\nThe sketchy handling and frank expressions follow Adriaen Brouwer, but the picture is not by him; the bodies are too awkward. Brouwer, who died young from the excesses he painted, was eagerly collected and had many imitators.', [
    sp(0.388, 0.417, 0.14, 'Grin', 'The broad, open-mouthed smile shows the simple pleasure of a good beer.'),
    sp(0.176, 0.657, 0.14, 'Jug', 'A large, rounded jug catches the light and is cradled in both hands.'),
    sp(0.737, 0.24, 0.11, 'Red cap', "The second man's cap is the warmest note in an otherwise brown room."),
], ['Walters Art Museum: Two Peasants in an Inn', 'https://purl.thewalters.org/art/37.2409'])
A('WAM23727', 'Merrymakers in an Inn', "Fashionably dressed young people dance and make music as masked visitors with a torch arrive at the door, suggesting that it is Carnival.\nRespectable young women did not join parties in public inns, so viewers would have understood these smiling companions to be prostitutes in hired finery. The painting on copper may come from Simon de Vos's workshop.", [
    sp(0.336, 0.289, 0.07, 'Newcomers', 'Masked revellers crowd the doorway, one of them carrying a lighted torch.'),
    sp(0.626, 0.942, 0.05, 'Lap dog', "A little dog gnaws a bone on the floor, undercutting the company's elegance."),
    sp(0.22, 0.577, 0.11, 'Dancers', 'A man in black bows to his partner as the dance begins.'),
], ['Walters Art Museum: Merrymakers in an Inn', 'https://purl.thewalters.org/art/37.1741'])
A('WAM5649', 'The Jolly Drinker', "A rumpled, smiling man clutches his jug to his chest and tilts towards an unseen companion.\nGerard Seghers set the gestures along a diagonal, as if the man were caught in mid-movement, and brought him so close that he seems a particular person with his own story. The painter was an innkeeper's son and had travelled in Italy, where he learned such dramatic light.", [
    sp(0.464, 0.344, 0.12, 'Lively glance', 'Raised brows and a crooked smile turn him towards someone outside the picture.'),
    sp(0.801, 0.678, 0.12, 'Stoneware jug', 'The pewter-lidded jug glints as he presses it close to his chest.'),
    sp(0.309, 0.157, 0.16, 'Broad hat', 'A wide dark hat with a feather frames his brightly lit face.'),
], ['Walters Art Museum: The Jolly Drinker', 'https://purl.thewalters.org/art/37.2745'])
A('WAM30268', 'Lute Player', 'A young musician in profile bends over a lute, lost in thought and lit sharply against darkness.\nSingle swaggering musicians were a favourite of the Utrecht painters, but Jan Lievens makes the mood quiet and inward, with delicate light and colour. The sitter may be his friend Rembrandt, then also struggling to make a name in Leiden; young painters often posed for one another.', [
    sp(0.644, 0.292, 0.14, 'Profile', 'The face may be that of the young Rembrandt, posing for a friend.'),
    sp(0.283, 0.49, 0.13, 'Pegbox', "Rows of tuning pegs bristle at the end of the lute's neck."),
    sp(0.393, 0.824, 0.15, 'Golden sleeve', 'Shimmering yellow fabric catches the strongest light beside the green cloak.'),
], ['Walters Art Museum: Lute Player', 'https://purl.thewalters.org/art/37.2493'])
A('WAM21661', 'Portrait of a Lady of the Court as a Shepherdess', 'A noblewoman from the court in The Hague poses as a shepherdess, holding a staff and a bunch of flowers.\nGerrit van Honthorst helped to make such pastoral portraits fashionable in elite circles, borrowing the dream of an idyllic Arcadia from ancient and Italian poetry. The sitter may be Catharina Elisabeth of Hanau, who married in 1628.', [
    sp(0.527, 0.136, 0.11, 'Plumed hat', 'A huge blue hat trimmed with flowers stands in for rustic headgear.'),
    sp(0.08, 0.689, 0.08, "Shepherd's staff", 'The long staff signals her pretended life among the flocks.'),
    sp(0.224, 0.893, 0.11, 'Posy', 'Tulips and other blooms are gathered loosely in her hand.'),
], ['Walters Art Museum: Portrait of a Lady of the Court as a Shepherdess', 'https://purl.thewalters.org/art/37.2457'])
A('WAM39703', 'Portrait of a Family', 'Seated parents are surrounded by their children in the open countryside, all soberly dressed in black, white and grey.\nThe family portrait first became an important subject in the Dutch Republic, especially among the prosperous middle class. The land implies property, and the pearls and roses of the older girls hint at dowries and readiness for marriage.', [
    sp(0.864, 0.091, 0.07, 'Children in the sky', 'Small souls above recall infants who died young or were stillborn.'),
    sp(0.244, 0.561, 0.13, 'Parents', 'Father and mother sit at the heart of the group with the youngest.'),
    sp(0.742, 0.515, 0.09, 'Daughters', 'Two young women of marriageable age stand together holding roses.'),
], ['Walters Art Museum: Portrait of a Family', 'https://purl.thewalters.org/art/37.287'])
A('WAM8100', 'Still Life with Chinese Bowl and Vase of Flowers', 'A basket heaped with grapes sits between a blue and white bowl of mulberries and a glass of spring flowers.\nIsaak Soreau specialised in table-top still lifes that appeal to the senses, from the bloom on the fruit to the thinness of porcelain. Chinese bowls were admired as marvels, and striped tulips could at the time fetch extraordinary prices.', [
    sp(0.146, 0.747, 0.08, 'Chinese bowl', 'The porcelain is of a kind made in the reign of the emperor Wanli.'),
    sp(0.858, 0.353, 0.07, 'Striped tulip', 'This flamed red and yellow flower was the most costly thing on the table.'),
    sp(0.504, 0.448, 0.16, 'Grapes', 'Pale and dark bunches spill over the rim of the woven basket.'),
], ['Walters Art Museum: Still Life with Chinese Bowl and Vase of Flowers', 'https://purl.thewalters.org/art/37.1902'])
A('WAM37794', 'Dutch Ships on High Seas off the Dutch Coast', 'Ships and fishing boats pitch on a choppy sea beneath an enormous sky of banked clouds.\nLudolf Backhuysen gave the water only a narrow band and let the sky fill most of the canvas, recreating the feeling of being afloat. He hired fishermen to take him out in storms to study wind and waves, and later was asked to teach Peter the Great.', [
    sp(0.214, 0.629, 0.14, 'Tall ship', 'Pale sails billow on a large vessel flying the flag at the left.'),
    sp(0.844, 0.721, 0.1, 'Small boat', 'A tan sail leans hard over as the little craft rides the swell.'),
    sp(0.692, 0.262, 0.19, 'Cloud bank', 'Grey masses of cloud tower over the ships and carry the wind.'),
], ['Walters Art Museum: Dutch Ships on High Seas off the Dutch Coast', 'https://purl.thewalters.org/art/37.340'])
A('WAM24343', "Noah's Family Assembling Animals before the Ark", "Animals from all over the world gather in a green valley as Noah's family shepherds them towards the distant ark.\nThe crowded scene descends from a 1613 composition by Jan Brueghel the Elder that was repeated many times. Beyond the Bible story, it offered the pleasure of a princely menagerie, with exotic birds and beasts arranged so that each could be studied.", [
    sp(0.529, 0.555, 0.1, 'Grey horse', 'A dappled Spanish horse faces out from the middle of the crowd.'),
    sp(0.132, 0.204, 0.12, 'Parrots', 'Brightly coloured birds perch in the bare tree at the left.'),
    sp(0.864, 0.774, 0.1, 'Big cats', 'Spotted cats sprawl peacefully in the right foreground among the other creatures.'),
], ["Walters Art Museum: Noah's Family Assembling Animals before the Ark", 'https://purl.thewalters.org/art/37.1998'])
A('WAM2074', 'The Note', 'A woman in a fur-trimmed jacket holds out a small folded note while a companion in black looks on.\nGabriel Metsu was one of the great painters of the domestic life of well-off Dutch households in the middle of the seventeenth century, when letters offered a favourite hint of private feeling. This panel is damaged, but the attribution to him has been affirmed.', [
    sp(0.595, 0.563, 0.09, 'The note', 'The little white paper is the quiet centre of the whole scene.'),
    sp(0.648, 0.73, 0.08, 'Little dog', 'A small dog sits up at her lap and looks towards her hand.'),
    sp(0.811, 0.47, 0.12, 'Basket', 'The visitor in black holds a woven bag with a paper tucked into it.'),
], ['Walters Art Museum: The Note', 'https://purl.thewalters.org/art/37.676'])
A('WAM18691', 'Imaginary Interior of a Protestant Church', 'Tall white columns and arches soar above a congregation listening to a sermon.\nAfter the northern Netherlands broke from Catholic Spain, churches were whitewashed and preaching became the centre of worship. Hendrick van Streeck based this invented interior on the Old Church in Amsterdam, giving its bare spaces an abstract beauty lit by one vivid splash of crimson.', [
    sp(0.693, 0.845, 0.09, 'Man in red', 'His crimson coat and long shadow break the calm of the floor.'),
    sp(0.448, 0.688, 0.09, 'Pulpit', "The preacher's place stands among the columns, surrounded by listeners."),
    sp(0.128, 0.449, 0.07, 'Memorial boards', 'Diamond-shaped coats of arms commemorating the dead hang on the pillars.'),
], ['Walters Art Museum: Imaginary Interior of a Protestant Church', 'https://purl.thewalters.org/art/37.2752'])
A('WAM369', 'Vanitas Still Life', 'Books, globes, a lute, pearls and an hourglass crowd a table covered in shining blue silk.\nSuch Dutch still lifes warned that learning, wealth and pleasure pass away, taking their theme from Ecclesiastes: all is vanity. Adam Bernaert, a little-known painter who often followed the example of Evert Collier, shows even heaven and earth, as two globes, subject to time.', [
    sp(0.26, 0.408, 0.07, 'Hourglass', 'Half hidden at the left, it marks the relentless passage of time.'),
    sp(0.824, 0.463, 0.1, 'Open atlas', 'The map shows lands that were the source of many Dutch fortunes.'),
    sp(0.264, 0.871, 0.07, 'Seal', "A red seal dangles from an official document over the table's edge."),
], ['Walters Art Museum: Vanitas Still Life', 'https://purl.thewalters.org/art/37.682'])
A('WAM40794', 'Allegory on Human Life', 'A lavish garland of flowers and fruit frames a dim niche holding a skull, a candle and an hourglass.\nThe contrast between blooms at their height and these emblems of death urged viewers to think on the shortness of life and the Christian hope of resurrection. One owner had the skull painted over; it was uncovered again in 1988.', [
    sp(0.519, 0.442, 0.09, 'Skull', 'Barely visible in the shadows, it was once painted out by an owner.'),
    sp(0.449, 0.751, 0.12, 'Grapes', 'Pale and purple bunches hang ripe to the point of bursting.'),
    sp(0.252, 0.282, 0.11, 'Roses', 'Full pink and white blooms crown the upper left of the wreath.'),
], ['Walters Art Museum: Allegory on Human Life', 'https://purl.thewalters.org/art/37.2623'])
A('WAM9960', 'Venetian Kitchen Interior', "A tradesman offers roosters to a cook across a kitchen table while the lady of the house watches.\nDirck de Vries was one of many Netherlanders who left their war-torn homeland for Venice. The bawdy joke is Netherlandish, since words for bird could refer to sex and the man is propositioning the cook, while the broad brushwork and the lady's costume are Venetian.", [
    sp(0.085, 0.266, 0.1, 'Lady', 'Her pink dress and poise set her apart; she misses the joke.'),
    sp(0.376, 0.533, 0.13, 'Tradesman', 'He crouches in a red cap, holding up his birds to the cook.'),
    sp(0.702, 0.785, 0.1, 'Larder', 'Fish, melons and other provisions spill across the table and floor.'),
], ['Walters Art Museum: Venetian Kitchen Interior', 'https://purl.thewalters.org/art/37.2651'])
A('WAM24128', 'Peasant Wedding Dance', "Villagers whirl to the bagpipes among the trees while wedding guests crowd round the bride's table.\nPieter Brueghel the Younger based the scene on a famous composition by his father, which he knew through an engraving. Town collectors enjoyed such raucous country festivities, and the son produced many versions to meet the demand.", [
    sp(0.61, 0.183, 0.08, "Bride's table", 'The bride sits before a hanging cloth and crown as guests bring coins.'),
    sp(0.224, 0.716, 0.11, 'Dancers', 'Bright orange and red legs kick out as couples spin across the ground.'),
    sp(0.895, 0.548, 0.06, 'Onlookers', 'Men at the edge of the dance watch from beside the tree.'),
], ['Walters Art Museum: Peasant Wedding Dance', 'https://purl.thewalters.org/art/37.364'])
A('WAM3337', 'Prince Maurits with His Horse and Groom', 'Prince Maurits of Orange stands in a field beside an immense dapple-grey war horse held by a groom.\nMaurits commanded the Dutch army in the long struggle for independence from Spain and was famous for breeding horses for battle. Adriaen van Nieulandt gives the animal so much room that the picture becomes almost a double portrait of prince and steed.', [
    sp(0.138, 0.242, 0.08, 'The prince', 'Wide hat, white ruff and yellow boots mark out the commander.'),
    sp(0.533, 0.182, 0.11, 'Horse', 'The grey may descend from a prized Spanish horse captured in the war.'),
    sp(0.749, 0.372, 0.1, 'Saddle', "A richly worked saddle and cloth wait ready on the horse's back."),
], ['Walters Art Museum: Prince Maurits with His Horse and Groom', 'https://purl.thewalters.org/art/37.2507'])
A('WAM554', 'Portrait of a Woman in a Lynx Cloak', 'A woman with lowered gaze fingers a rosary, wrapped in a sumptuous mantle of spotted fur.\nThe plain linen headdress was widely worn by women of standing, and her sober air and dark cap may mean she is a widow. The panel is unsigned and was long given to Jan Gossaert; it is now attributed by style to Jan Vermeyen, a painter favoured at the Habsburg court.', [
    sp(0.178, 0.626, 0.14, 'Lynx fur', 'The spotted European lynx shows wealth against the plain black dress.'),
    sp(0.585, 0.793, 0.11, 'Rosary', 'Her fingers move over the beads, suggesting prayer or mourning.'),
    sp(0.639, 0.271, 0.08, 'Linen cap', 'A simple white headdress frames one side of her face.'),
], ['Walters Art Museum: Portrait of a Woman in a Lynx Cloak', 'https://purl.thewalters.org/art/37.370'])
A('WAM19277', 'Portrait of an Officer', 'A young officer in a red coat rests one hand on his sword, with palms and army tents behind him.\nHe has been identified as a junior officer of an infantry brigade in Bengal. Tilly Kettle was among the first British portrait painters to seek a living in India, where he worked from 1769 to 1776 with considerably more success than he later found in London.', [
    sp(0.487, 0.48, 0.07, 'Gorget', 'The crescent of metal at his neck marks him as the officer on duty.'),
    sp(0.752, 0.188, 0.13, 'Palm trees', 'Tall feathery palms against the clouds set the portrait firmly in India.'),
    sp(0.117, 0.793, 0.08, 'Sword hilt', 'His hand rests on the red-tasselled weapon in an easy, confident pose.'),
], ['Walters Art Museum: Portrait of an Officer', 'https://purl.thewalters.org/art/37.2524'])
A('WAM19559', 'Portrait of a Lady Holding a Book', 'A British woman in a lace-trimmed cap and kerchief looks calmly out, holding a small book.\nThe portrait balances modesty with quiet display: several layers of lace, rings on her hand and a devotional volume. George Beare worked in Salisbury, a thriving cloth town, and the picture reflects the comfort of a merchant class far from London.', [
    sp(0.497, 0.261, 0.14, 'Direct gaze', 'Her steady look and faint smile convey composure and self-possession.'),
    sp(0.63, 0.824, 0.07, 'Devotional book', 'The volume signals piety and also that she could read.'),
    sp(0.454, 0.73, 0.1, 'Posy', 'Fresh pink and red flowers are pinned where the lace kerchief crosses.'),
], ['Walters Art Museum: Portrait of a Lady Holding a Book', 'https://purl.thewalters.org/art/37.232'])
A('WAM13900', 'Brothel', 'Men fondle their companions at the table while a drunk balances upside down on a stool.\nCarousing scenes like this amused sixteenth-century collectors, and the antics suggest a moral: excess leads to folly. Joachim Beuckelaer slipped his signature and the date among the chalk tallies of drinks on the chimney, and drew on an older Antwerp painter known as the Brunswick Monogrammist.', [
    sp(0.193, 0.439, 0.11, 'Headstand', 'A reveller tips upside down, his legs waving in the air.'),
    sp(0.549, 0.115, 0.08, 'Chimney hood', "Chalk marks counting the drinks hide the painter's signature and date."),
    sp(0.081, 0.22, 0.08, 'Back room', 'Through the doorway another couple is busy by the window.'),
], ['Walters Art Museum: Brothel', 'https://purl.thewalters.org/art/37.1784'])
A('WAM21286', 'Panorama with the Abduction of Helen', 'Paris carries Helen off towards the Trojan ships across a vast panorama studded with the wonders of the ancient world.\nMaarten van Heemskerck painted it in Rome, where he had gone to study antiquities and modern masters. Scholars still disputed which monuments counted as wonders, and viewers could enjoy hunting for and naming each one.', [
    sp(0.279, 0.86, 0.08, 'The abduction', 'A procession with a white horse leads Helen down to the shore.'),
    sp(0.413, 0.616, 0.06, 'Round temple', 'A splendid domed building is one of the marvels to identify.'),
    sp(0.722, 0.09, 0.07, 'Rainbow', 'It announces Iris, on her way to tell Menelaus of the theft.'),
], ['Walters Art Museum: Panorama with the Abduction of Helen', 'https://purl.thewalters.org/art/37.656'])
A('WAM1490', 'River Landscape with Mining', 'From a wooded height the ground drops steeply to a river winding between towns and crags where ore is worked.\nMining was important in the southern Netherlands, Germany and Austria, and powerful patrons with stakes in it helped make it a popular subject. Martin Ryckaert borrowed the dramatic design from older landscapes but painted it with a tighter, finer touch.', [
    sp(0.814, 0.379, 0.14, 'Crags', 'Sheer rocks tower over the river, pierced and built upon.'),
    sp(0.539, 0.837, 0.09, 'Travellers', 'A group in the foreground are selling farm tools made from metal.'),
    sp(0.264, 0.237, 0.14, 'Tall trees', 'Leafy crowns frame the left side and deepen the distance.'),
], ['Walters Art Museum: River Landscape with Mining', 'https://purl.thewalters.org/art/37.1730'])
A('WAM19250', 'Virgin and Child in a Landscape', 'Mary sits by a fence in a richly detailed landscape, playing with the infant Christ on her knee.\nThe design comes from a watercolour drawing of 1503 by Albrecht Dürer, then owned by the emperor Rudolf II, who had court artists copy or adapt it. This version on copper, with its enamel-like finish, belongs to the Dürer revival of around 1600.', [
    sp(0.538, 0.586, 0.07, 'Christ Child', "The baby wriggles and stretches out a hand on his mother's lap."),
    sp(0.923, 0.501, 0.07, 'Saint Joseph', 'An old man stands at the gate near the house.'),
    sp(0.901, 0.762, 0.07, 'Swans', 'Two white swans swim quietly in the lower right corner.'),
], ['Walters Art Museum: Virgin and Child in a Landscape', 'https://purl.thewalters.org/art/37.383'])

# Batch 136: paintings from the National Gallery, London.
M = 'https://www.nationalgallery.org.uk/paintings/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['National Gallery: ' + title, M + slug]])

A('Q26493078', 'jacob-van-ruisdael-a-landscape-with-a-ruined-building', 'A Landscape with a Ruined Building', "A dark sky hangs over wooded cliffs and a broken tower beside a river. In front, a birch lies fallen, as if a storm has only just passed.\nThis very small panel dates from about 1655. It is signed with Jacob van Ruisdael's initials and is probably his, though some have wondered whether it is another painter's version of such a scene. A larger, related picture is in Dresden, with a birch that still stands.", [
    sp(0.15, 0.6, 0.09, 'The ruin', 'Gravestones lean by a roofless building that was almost certainly a church. Together with the fallen tree it gives the view its melancholy.'),
    sp(0.67, 0.69, 0.09, 'The fallen birch', 'The pale trunk cuts across the dark foreground. It suggests how quickly nature can bring down what has grown for years.'),
])
A('Q26493093', 'jan-van-der-heyden-an-imaginary-view-of-nijenrode-castle', 'An Imaginary View of Nijenrode Castle', 'A tall brick church building looms in shadow over a cobbled street, and beyond it a castle gate and house stand in sunshine.\nJan van der Heyden painted this probably between 1665 and 1670. The scene never existed: the building on the left is the sacristy of Utrecht Cathedral, set opposite Nijenrode Castle, which lies about seven miles away. He also turned its stone into brick. The figures may be by Adriaen van de Velde.', [
    sp(0.22, 0.37, 0.11, 'The borrowed sacristy', 'Every window and buttress is carefully described, yet the building has been moved to suit the composition.'),
    sp(0.79, 0.85, 0.09, 'Figures in the street', 'A small group in the shade gives scale to the walls. The sunlit square behind them draws the eye into depth.'),
])
A('Q26707770', 'jan-both-men-with-an-ox-and-cattle-by-a-pool', 'Men with an Ox and Cattle by a Pool', 'Muleteers and a herdsman pause with their animals by a pool, where a white ox stands out against the brown earth. Thin birches rise into a hazy golden sky.\nJan Both painted this around 1645 in Utrecht, working from drawings made in Italy. The country is imagined, but its soft, warm light was just what he was admired for. Fine cattle also spoke to Dutch buyers of prosperity.', [
    sp(0.45, 0.73, 0.09, 'The white ox', 'The pale animal catches the evening light and fixes the centre of the foreground.'),
    sp(0.2, 0.14, 0.08, 'Slender trees', 'The leaning trunks and thin foliage let the glow of the sky show through, and frame the view on one side.'),
])
A('Q26713975', 'jan-steen-a-peasant-family-at-meal-time-grace-before-meat', 'A Peasant Family at Meal-time', 'A little girl folds her hands to say grace while her brother looks on. Their mother serves from a pot, and their father cuts dark rye bread in the shadows.\nJan Steen painted this around 1665. The food is meagre and a toy boat on the floor looks home-made. Steen often mixed tenderness with warning, and leaves us to judge whether this is a model household or a careless one.', [
    sp(0.68, 0.62, 0.09, 'Saying grace', "The child's folded hands set an example of piety at a poor table."),
    sp(0.26, 0.83, 0.09, 'The dog and the pot', 'A dog licks out a bowl on the floor. It may hint at a home that is not quite in order, or at children left undisciplined.'),
])
A('Q26713967', 'jacob-van-ruisdael-a-cottage-and-a-hayrick-by-a-river', 'A Cottage and a Hayrick by a River', 'A thatched cottage and a covered hayrick stand on a river bank beside a clump of bushy trees, with a small boat moored in front.\nJacob van Ruisdael painted this small panel around 1646 to 1650, when he was about twenty and newly a master in Haarlem. The careful leaves and calm water may owe something to his uncle, Salomon van Ruysdael. Another version is in Detroit.', [
    sp(0.27, 0.52, 0.09, 'The hayrick', 'A roof on poles could be raised or lowered to keep the hay dry. It is painted more loosely than the trees.'),
    sp(0.65, 0.47, 0.12, 'Leaves', 'The foliage is built from countless small dabs of green, brown and yellow with a few flecks of white.'),
])
A('Q26692138', 'meindert-hobbema-a-woody-landscape', 'A Woody Landscape', "A track winds past a great clump of trees to a cottage, where a woman stands in the doorway. Billowing clouds fill the sky above the heavy summer leaves.\nMeindert Hobbema painted this around 1665. His woods are places of ease, where people stroll or fish instead of toiling. Yet there are signs that the land is worked, in pollarded willows and fences, and hints of nature's rougher moods.", [
    sp(0.73, 0.63, 0.09, 'The cottage', 'The lit house gives the winding path a goal and offers a picture of settled country life.'),
    sp(0.09, 0.88, 0.07, 'Broken stump', 'A rotten tree has recently snapped, probably in a gale. It is a small note of destruction in a gentle scene.'),
])
A('Q26706236', 'salomon-van-ruysdael-river-scene', 'River Scene with a Ferry', 'A still river winds into the distance under a wide cloudy sky. Fishermen work their nets from low boats and a ferry crosses towards a village among the trees.\nSalomon van Ruysdael painted this in 1632, when painters in Haarlem were trying out a narrow range of soft greys and browns. The view was composed in the studio from sketches of the countryside rather than copied from one place.', [
    sp(0.38, 0.82, 0.09, 'The ferry', 'Boats were the everyday way of moving people and goods in a land laced with water.'),
    sp(0.66, 0.55, 0.12, 'Trees on the bank', 'A spit of land runs diagonally into the picture. The trees grow smaller and fainter, which creates the sense of distance.'),
])
A('Q26707791', 'salomon-van-ruysdael-a-river-with-fishermen-drawing-a-net', 'A River with Fishermen drawing a Net', 'Flat water mirrors trees, sails and a pale sky. Men in a low boat crouch over their work while another stands upright.\nSalomon van Ruysdael painted this between 1630 and 1635. It shows ordinary labour on the waterways, a matter of pride in a republic that had won land from the sea and grew rich partly by fishing. He was the uncle of the landscape painter Jacob van Ruisdael.', [
    sp(0.22, 0.8, 0.08, 'Cork floats', 'The row of dark dots on the water marks where the net lies.'),
    sp(0.4, 0.58, 0.09, 'The sail', 'The tall pale sail hangs almost without a ripple and gives a strong upright in a picture of level lines.'),
])
A('Q26693088', 'gabriel-metsu-two-men-with-a-sleeping-woman', 'Two Men with a Sleeping Woman', 'A woman dozes in her chair while one man leans in with the stem of his pipe at the front of her dress and another laughs. A dog looks on.\nGabriel Metsu painted this in the later 1650s. Cards, a pipe, a tankard and a slate for running up debts suggest a tavern. Such scenes were then enjoyed as comedy about vice, though today they are more likely to be seen as harassment.', [
    sp(0.64, 0.47, 0.1, 'Asleep at the table', 'Drink, tobacco and gaming are laid out around her as the faults being mocked.'),
    sp(0.24, 0.83, 0.1, 'The dog', "The spaniel's coat, like the patterned rug and the gleaming metal, shows Metsu's gift for textures."),
])
A('Q26492649', 'jan-steen-a-man-blowing-smoke-at-a-drunken-woman', 'A Man blowing Smoke at a Drunken Woman', 'A young woman has nodded off, a wine glass in one hand. A man behind her puffs tobacco smoke at her ear while another grins from the table.\nJan Steen painted this around 1660 to 1665. The curtained bed suggests a brothel more than an ordinary tavern. His contemporaries saw drink and tobacco as threats to virtue, so the joke carries a warning within it.', [
    sp(0.25, 0.27, 0.09, 'The prankster', "He lifts his hat and leans close with his pipe, enjoying his friend's laughter."),
    sp(0.47, 0.76, 0.08, 'The empty glass', 'The glass slipping in her lap explains her sleep and points to the moral.'),
])
A('Q26511970', 'jan-van-huysum-hollyhocks-and-other-flowers-in-a-vase', 'Hollyhocks and Other Flowers in a Vase', 'Pale hollyhocks and poppies glow against a dark room, with violas, harebells and marigolds tumbling around them onto a ledge.\nJan van Huysum painted this between 1702 and 1720. The most celebrated Dutch flower painter of his day, he could combine blooms that do not flower at the same season, building each bouquet from studies. The brightest heads are set forward and others fade into shadow.', [
    sp(0.34, 0.55, 0.1, 'Pale blooms', 'The soft pink and white petals catch the most light and anchor the whole arrangement.'),
    sp(0.77, 0.9, 0.07, 'A snail', 'Snails, ants and drops of dew reward a closer look and add to the illusion of something living.'),
])
A('Q26517879', 'jan-both-a-rocky-landscape-with-an-ox-cart', 'A Rocky Landscape with an Ox-cart', 'An ox cart climbs a steep road between crags and tall trees as low sunlight pours through from a distant valley.\nJan Both painted this large canvas around 1640 to 1645. In Rome he had known Claude Lorrain, whose golden light and misty distances he combined with solid, closely observed figures. The load of household goods suggests someone moving home or a travelling trader.', [
    sp(0.34, 0.76, 0.09, 'The ox cart', 'The heavy wagon gives a sense of slow, hard going on the rough road.'),
    sp(0.77, 0.52, 0.1, 'Evening light', 'The warm glow behind the trees was the great attraction of the Dutch painters who worked in the Italian manner.'),
])
A('Q26693280', 'john-hoppner-sir-george-beaumont', 'Sir George Beaumont', 'A man with powdered grey hair, dressed in black with a white stock, turns his eyes aside against a rich crimson ground.\nJohn Hoppner painted him in 1803, when the sitter was about fifty. Beaumont was a landscape painter as an amateur, a friend to artists and a keen collector, and he became the first great benefactor of the National Gallery. The few strong colours give the portrait its drama.', [
    sp(0.51, 0.29, 0.11, 'The head', 'Light falls fully on the face, painted with fresh colour and lively touches.'),
    sp(0.43, 0.5, 0.09, 'White and black', 'The crisp neckcloth and glimpse of waistcoat stand out sharply from the dark coat.'),
])
A('Q22337541', 'nicolaes-berchem-mountainous-landscape-with-muleteers', 'Mountainous Landscape with Muleteers', 'Muleteers halt with their pack animals on a rocky path below tall thin trees, while a broad valley opens to faraway hills under a soft autumn sky.\nNicolaes Berchem painted this in 1658. He may never have been to Italy, but learned its look from painters such as Jan Both who had. These warm southern views were much in demand among Dutch buyers. The mood here is quiet and a little wistful.', [
    sp(0.67, 0.82, 0.1, 'A halt on the road', 'The travellers stop to rest and tend one of their animals, tiny against the sweep of the land.'),
    sp(0.55, 0.3, 0.11, 'Autumn trees', 'The slender trunks and thinning leaves stand out against the sky and set the season.'),
])
A('Q22337543', 'gerrit-berckheyde-the-market-place-and-the-grote-kerk-at-haarlem', 'The Market Place and the Grote Kerk at Haarlem', "Strong sunlight falls on a great church and a market square where townspeople stroll, talk and do business. A columned portico closes the view on the right.\nGerrit Berckheyde painted this in 1674. He made Haarlem's main square one of his favourite subjects. Church, town hall and meat hall stand for faith, government and trade, making the picture a quiet statement of civic pride.", [
    sp(0.39, 0.2, 0.09, 'The tower', 'The church of Saint Bavo rises over the whole town and can be seen from far across the flat country.'),
    sp(0.08, 0.8, 0.08, 'A couple and their dog', 'Their smart clothes and easy walk add to the impression of an orderly, prosperous city.'),
])
A('Q21121966', 'ludolf-bakhuizen-a-beach-scene-with-fishermen', 'A Beach Scene with Fishermen', 'A small fishing boat rocks in the surf while its crew poles it off. On the sand, people bargain, sit and wander beneath a bright sky full of towering clouds.\nLudolf Bakhuizen painted this around 1665. It is a fairly early work, but the lively water already hints at the stormy seas for which he became known as one of the leading marine painters of the Netherlands.', [
    sp(0.69, 0.72, 0.09, 'Pushing off', 'The crew use a pole to free the boat from the shingle against the incoming waves.'),
    sp(0.27, 0.8, 0.1, 'Buying fish', 'A woman haggles with a sturdy fishwife while others look on. A smartly dressed man strolls past them.'),
])
A('Q20870755', 'jacob-van-ruisdael-a-bleaching-ground-in-a-hollow-by-a-cottage', 'A Bleaching Ground in a Hollow by a Cottage', 'Below a cottage among the dunes, people work at long strips of cloth laid out on the grass, under a sky of heavy cloud.\nJacob van Ruisdael painted this probably between 1645 and 1650. Haarlem was famous for bleaching linen, which was soaked in ditches and then spread in the sun. The dark sky is a reminder of how much the trade depended on fair weather.', [
    sp(0.6, 0.86, 0.09, 'Linen in the sun', 'The cloth gleams white against the dark ground. One worker stands knee deep in a ditch to rinse it.'),
    sp(0.7, 0.45, 0.1, 'The cottage', 'The steep roof rises above the dunes and overlooks the hidden works below.'),
])
A('Q21121934', 'arent-arentsz-fishermen-near-muiden-castle', 'Fishermen near Muiden Castle', 'On a river bank, a fisherman with his rod over his shoulder looks round as a boy and an older man handle their tiny catch. Across the misty water stands a castle.\nArent Arentsz painted this around 1630. The figures are lined up across the front, sharp against a flat, hazy distance. He felt free to rearrange the landscape to balance his design.', [
    sp(0.11, 0.43, 0.09, 'Muiden Castle', 'At this time the castle was a meeting place for a circle of writers and scholars.'),
    sp(0.83, 0.7, 0.11, 'Sorting the catch', 'The boy and the old man work with bowls and small fish, an everyday task observed with care.'),
])
A('Q26705919', 'melchior-d-hondecoeter-a-cock-hens-and-chicks', 'A Cock, Hens and Chicks', "A splendid red cockerel struts before his hens while chicks peck at the ground. A pigeon sits on a wooden yoke above an upturned basket.\nMelchior d'Hondecoeter painted this around 1668 to 1670. He specialised in birds and gave them the presence of people in a drama. The fine plumage shows prized breeds, an idealised farmyard that suited the walls of wealthy town and country houses.", [
    sp(0.64, 0.4, 0.11, 'The cockerel', 'His raised head and glossy tail make him the clear master of the yard.'),
    sp(0.72, 0.87, 0.08, 'Chicks', 'The small birds feed close to the hens, painted with a soft touch quite unlike the sharp feathers of the adults.'),
])

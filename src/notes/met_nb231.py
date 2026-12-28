# Met batch 231: American and French landscapes, genre scenes and views (two hotspots each; thin sourcing).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET10509', 'Spanish Peaks, Southern Colorado, Late Afternoon',
  'A wide, quiet plain stretches under a hazy sky, with a pale mountain rising on the horizon and a dark pool of water curving in from the right. Low haystacks and a few tiny cattle sit in the mid-ground, and the whole scene is wrapped in a warm golden light.\nSamuel Colman painted this in 1887. He was a founder of the American Watercolor Society and travelled in the West, where he made studies of the mountains and plains.',
  [sp(0.47, 0.33, 0.1, 'The Spanish Peaks', 'These Colorado summits are volcanic in origin, and long walls of hard stone, called dikes, run out from them across the surrounding plains.'),
   sp(0.41, 0.79, 0.05, 'Cattle at the water', 'Grazing animals no bigger than specks give the viewer a measure of how huge the plain and the mountain are.')])

A('MET10590', 'Skating on the Wissahickon',
  'Dozens of skaters glide across a frozen creek that winds between bare trees, while patches of snow cling to the banks and white clouds break up a blue sky. Groups in dark winter coats stand in the foreground, and the figures grow smaller toward a hazy distance.\nJohan Mengels Culverhouse painted this in 1875. The Wissahickon is a creek that runs through Philadelphia, and it was a favourite place for winter outings.',
  [sp(0.83, 0.8, 0.07, 'Bustled skirts', 'The long, back-gathered skirts and trimmed jackets belong to 1870s fashion, which helps place the scene in time.'),
   sp(0.7, 0.62, 0.07, 'Skaters in the haze', 'Far down the ice the skaters shrink to little dark marks, and the mist around them gives the stream depth.')])

A('MET10934', 'Broad Acres',
  'A broad field of ripe grain rolls toward a low line of trees and farm buildings, while a muddy path and wildflowers cross the foreground. Huge pale clouds fill most of the picture, and a row of tall posts runs along the edge of the farm.\nEdward Gay painted this in 1887. He grew up in Ireland and moved to the United States as a boy, and he became known for wide, open landscapes of fields and marshes.',
  [sp(0.2, 0.5, 0.07, 'Telegraph poles', 'Wires on poles are an unusual sight in a landscape of this date, and they show the modern world reaching the countryside.'),
   sp(0.55, 0.62, 0.12, 'Ripening grain', 'The pale yellow grain is brushed on in broad strokes and contrasts with the cool blue-green weeds in front of it.')])

A('MET10944', 'Near the Coast',
  'A lone, wind-bent tree stands in a stretch of brown scrub, with a broken branch lying on the ground in front of it. Beyond the bushes a thin strip of water meets a pale horizon, and heavy clouds crowd the sky.\nRobert Swain Gifford painted this around 1885. He worked on the Massachusetts coast, and the muted browns and soft edges echo the French Barbizon painters whom many American artists admired.',
  [sp(0.69, 0.32, 0.12, 'Wind-shaped tree', 'The tree leans hard to one side, and its crown is painted in a thin green that stands out from the dull brown thicket below.'),
   sp(0.4, 0.59, 0.08, 'Strip of water', 'A narrow band of bright water on the horizon is the only place in the picture that shows the sea is close.')])

A('MET11011', 'Scene at Napanoch',
  'A great tree rises above a grassy bank, with a few cattle standing in its shade and a calm river curving off to the left. Soft blue hills close the view, and cloud banks open here and there on patches of clear sky.\nWilliam Hart, who was born in Scotland and moved to the United States as a child, painted this in 1883. Napanoch is a village in Ulster County, New York, near the Catskills.',
  [sp(0.56, 0.37, 0.14, 'The great oak', 'Large trees were a favourite subject of the Hudson River School painters, who often used them to anchor a composition.'),
   sp(0.82, 0.79, 0.07, 'Cattle in the shade', 'The animals are placed at the edge of the shadow, which is a common way to add life to a quiet landscape.')])

A('MET11101', 'View of Yosemite Valley',
  'Tall granite cliffs open on a deep valley, with a slim waterfall dropping from the right wall and a clear river tumbling over boulders in the foreground. Mist hangs between the cliffs, and dark conifers fill the lower slopes.\nThomas Hill, an English-born painter who settled in California, painted this in 1885. He produced many views of Yosemite and is known for being one of the first painters to make a business of them.',
  [sp(0.76, 0.43, 0.08, 'The waterfall', 'The slender fall on the right wall appears to be Bridalveil Fall, one of the first sights seen on entering the valley.'),
   sp(0.48, 0.77, 0.1, 'River rapids', 'White water breaks over the rocks in the foreground, painted with quick, thick touches of pale paint.')])

A('MET11170', 'Morning on the Mountain',
  'A tall pine rises from a rocky shelf, its branches reaching out against a pale morning sky. Beyond a gap in the trees a flat, hazy plain stretches to the horizon, and a bird flies high above the valley.\nRichard William Hubbard painted this in 1856. He studied in Europe and worked in the style of the Hudson River School, which often placed a single tall tree in front of a wide view.',
  [sp(0.24, 0.3, 0.12, 'The tall pine', 'The pine is drawn needle by needle against the sky, which shows the careful detail that these painters valued.'),
   sp(0.47, 0.25, 0.05, 'A bird in flight', 'A tiny dark bird sits high in the empty sky and makes the space around it feel vast.')])

A('MET11226', 'Autumn Meadows',
  'The low sun glows through a golden haze above a slow river, and a large tree with red-brown leaves leans over the right bank. Cattle stand at the water\'s edge, and a small boat rests in the shallows.\nGeorge Inness painted this in 1869. He later became known for hazy, atmospheric landscapes, and this picture is an early step toward that style, with warm light and softened edges.',
  [sp(0.37, 0.26, 0.07, 'The pale sun', 'The sun is a soft disc half lost in the haze, and its glow tints the whole sky and the water below.'),
   sp(0.52, 0.77, 0.06, 'Cattle and boat', 'Animals drinking by a small boat are a quiet human note in the empty meadow.')])

A('MET11261', 'The Funding Bill',
  'Two men in dark suits sit in heavy carved chairs in a shadowy room, one resting his chin on his hand and the other with his arm hanging across the chair. A richly patterned fabric hangs beside them, and a dark cabinet holds glass and silver objects at the back.\nEastman Johnson painted this in 1881. He was best known for scenes of American family life, but he also took on portraits and group pictures like this one.',
  [sp(0.07, 0.6, 0.09, 'Patterned drapery', 'The red, green and gold fabric is the brightest area in the room, and it is painted in thick touches of paint.'),
   sp(0.34, 0.14, 0.06, 'Objects on the cabinet', 'Glass and metal vessels catch small points of light in the otherwise dark upper corner of the room.')])

A('MET11289', 'Approaching Storm',
  'Farm workers load hay onto a wagon pulled by oxen in a wide green meadow, while dark storm clouds roll in from the left. A strip of pale sky breaks the gloom above the far hills, and a farmhouse and a pond sit in the distance.\nWilliam Keith painted this in 1880. He was born in Scotland and worked in California, where he was known for landscapes of the Sierra Nevada and the coast.',
  [sp(0.35, 0.74, 0.08, 'Loading the hay', 'The haymakers are working fast to finish before the rain, which turns an everyday job into a small drama.'),
   sp(0.63, 0.38, 0.09, 'Gap in the clouds', 'A pale pink break in the sky lights up the horizon and makes the dark clouds above seem heavier.')])

A('MET11307', 'Eaton\'s Neck, Long Island',
  'A curving beach of pale sand sweeps toward a dark, wooded headland, with calm grey-green water on the left and a clear, even sky above. Nothing moves in the scene, and the shapes are simple and flat.\nJohn Frederick Kensett painted this in 1872, the year he died. He belonged to the group of painters known as Luminists, who looked for quiet, glowing light and smooth surfaces.',
  [sp(0.63, 0.72, 0.1, 'Curve of the beach', 'The sweeping shoreline leads the eye straight to the headland and divides the calm water from the land.'),
   sp(0.75, 0.57, 0.08, 'Wooded headland', 'The dark mass of trees is the heaviest part of the picture, and it anchors the empty space of sea and sky.')])

A('MET11619', 'Cider Making',
  'A thatched cider press stands in the middle of a sunlit farmyard, with men working beside it and barrels lined up in front. At the left a horse circles to turn the mill that grinds the apples, and a group of young people rests in the foreground with a dog beside them.\nWilliam Sidney Mount painted this in 1840 to 1841. He lived on Long Island, and his pictures of everyday country life were among the most popular of their time.',
  [sp(0.61, 0.46, 0.1, 'The cider press', 'The broad thatched shelter covers the press where ground apples were squeezed to get the juice.'),
   sp(0.2, 0.6, 0.08, 'Horse-powered mill', 'A horse walking in a circle drives the machine that crushes the apples, so the farm needs no engine.')])

A('MET11758', 'Talking It Over',
  'Two men sit on a bench and a chair in a barn, deep in conversation. Behind them a horse looks out of its stall, a huge barrel stands at the left, and pumpkins, dried husks and bits of corn lie on the floor.\nEnoch Wood Perry painted this in 1872. He studied in Europe and later painted scenes of rural American life, as well as a number of pictures made on his travels.',
  [sp(0.47, 0.23, 0.07, 'Horse in the stall', 'The horse looks quietly out from the darkness, a small detail that makes the barn feel lived in.'),
   sp(0.48, 0.7, 0.07, 'Pumpkins and husks', 'The heap of orange pumpkins and the scattered corn show that the scene takes place at harvest time.')])

A('MET11761', 'Office Board',
  'Letters, a folded newspaper, a card, a photograph and a book are held on a wooden board by pink tape, all painted so exactly that they seem to be real objects. Dabs of leftover paint mark the board near the top, a length of string hangs from a nail, and a worn green card sits at the lower left.\nJohn F. Peto painted this in 1885. He specialised in trompe l\'oeil, a style of picture meant to fool the eye, and he often chose worn, ordinary objects.',
  [sp(0.2, 0.57, 0.08, 'Postcard and stamps', 'The card is marked with postal stamps, and its tiny lettering and cancellation marks are painted with great care.'),
   sp(0.5, 0.72, 0.1, 'The open book', 'A small printed picture inside the book is painted at a scale so tiny it reads as a real engraving.')])

A('MET11771', 'Banks of the Loing',
  'A quiet river runs beside a sandy towpath lined with tall trees, with a barge moored near a row of pale houses on the far bank. A single figure on a horse moves along the path, and a bright, cloud-flecked sky stretches overhead.\nWilliam Lamb Picknell painted this around 1894 to 1897. The Loing is a small river near Fontainebleau in France, and it drew many American painters who spent time in the villages nearby.',
  [sp(0.62, 0.6, 0.06, 'Barge and towpath', 'A barge like this would have been pulled along the bank by a horse, which explains the rider on the path.'),
   sp(0.27, 0.56, 0.1, 'Village across the water', 'The houses are reflected in the still river, with their roofs painted in warm red against the grey-green hill.')])

A('MET11851', 'High Bridge, New York',
  'A great stone viaduct of many arches crosses a wide river under a fiery, brushy sky, with a steam tug on the water beneath it and a tower rising behind. Dark, rough hillsides frame the picture at the bottom and right.\nHenry Ward Ranger painted this in 1905. High Bridge carried the Croton Aqueduct across the Harlem River in New York City, and the tower beside it was a water tower.',
  [sp(0.88, 0.33, 0.07, 'The tower', 'The tall tower was part of the aqueduct works that sent water to New York City.'),
   sp(0.22, 0.75, 0.07, 'Steam tug', 'A little steamer with a plume of smoke shows the bridge was above a working waterway.')])

A('MET11936', 'The Old Mill (Vieux Moulin)',
  'A pale farmhouse with a red-tiled roof sits above a winding dirt road that is edged by a rough wooden fence. A hillside rises behind in soft green and pink, and a haystack stands beside the second building on the right.\nTheodore Robinson painted this around 1892. He spent several summers at Giverny, in France, near Claude Monet, and his loose, light brushwork shows the influence of Impressionism.',
  [sp(0.27, 0.25, 0.11, 'The old mill house', 'The thick, chalky paint on the walls helps the stone seem to catch the sun.'),
   sp(0.84, 0.42, 0.06, 'Haystack by the wall', 'The round yellow stack at the edge of the farmyard is a typical sign of a French farm in summer.')])

A('MET11974', 'Under a Cloud',
  'A small boat with a single large sail rushes over dark, choppy water, while a pale moon shines in a golden sky below a huge black cloud. Two figures huddle in the stern, and the sea fills the lower third of the picture.\nAlbert Pinkham Ryder painted this around 1900. He built up his pictures in thick layers of paint and varnish, which have cracked over time and left a rough surface.',
  [sp(0.4, 0.47, 0.04, 'The moon', 'The small round moon is the brightest spot in the picture, and it sets off the black cloud above it.'),
   sp(0.7, 0.47, 0.09, 'The black sail', 'The sail is reduced to a dark, pointed shape, a bold simplification that gives the picture a modern look.')])

A('MET12605', 'East Hampton Meadows',
  'A flat meadow of tall grass and green pasture runs back to a distant line of dark trees, with two wind-bent bushes and a rail fence in the middle. A small pond reflects the sky at the front, and a few white birds rest in the grass beside it.\nGeorge Henry Smillie painted this in 1883. East Hampton, on the eastern end of Long Island, was a favourite place for artists in the later 1800s.',
  [sp(0.65, 0.68, 0.07, 'White birds in the grass', 'Small white marks near the pond are birds, probably ducks or geese, which give the empty meadow a sign of life.'),
   sp(0.5, 0.49, 0.08, 'Split-rail fence', 'The zig-zag fence is the kind used on farms of the time, and it breaks the flat ground into two parts.')])

A('MET12843', 'Horseneck Falls',
  'Water pours over a ledge and down a rocky slope in a mass of foam, painted in blues, greens and white. Mossy boulders stand in the stream, and green slopes and a line of trees fill the top of the picture.\nJohn Henry Twachtman painted this around 1889 to 1900. The falls were near his home in Greenwich, Connecticut, and he returned to the spot many times to paint it.',
  [sp(0.5, 0.3, 0.12, 'Top of the falls', 'The water gathers at the lip before it breaks into foam, and thick white paint seems to mimic the spray.'),
   sp(0.4, 0.7, 0.1, 'Turquoise water', 'The unusual blue-green tones in the stream show Twachtman\'s liking for Impressionist colour.')])

A('MET13312', 'The Camp Meeting',
  'A large crowd gathers in the shade of tall trees on the far side of a calm pond, and the late sun fills the forest with gold. A few figures stand at the water\'s edge in the foreground, and the whole scene is reflected in the still water.\nWorthington Whittredge painted this in 1874. Camp meetings were open-air religious gatherings, held for several days at a time in the woods.',
  [sp(0.52, 0.62, 0.1, 'The gathered crowd', 'The people are only tiny touches of colour under the trees, which makes the forest seem like a cathedral.'),
   sp(0.47, 0.88, 0.08, 'Reflection in the pond', 'The still water doubles the tree trunks and the glow of the light.')])

A('MET12534', 'The Third Avenue Railroad Depot',
  'A large red-brick building with a flag on top stands at a street corner, with horse-drawn streetcars pulling out of its arches and carts and riders moving over the cobbles. A hot-air balloon floats in the sky, and a row of small figures stands in the open ground in front.\nWilliam H. Schenck painted this around 1859 to 1860. He is known today from a handful of New York City views.',
  [sp(0.6, 0.13, 0.04, 'Balloon in the sky', 'A small balloon over the building is an odd detail, and it may refer to the new fashion for balloon ascents.'),
   sp(0.12, 0.73, 0.07, 'Horsecar', 'Streetcars of this kind ran on rails but were pulled by horses, and the depot housed them.')])

A('MET11062', 'The North Dutch Church, Fulton and William Streets, New York',
  'A tall brownstone church with a clock tower and a gold weathervane rises above a busy downtown corner. Horse-drawn carriages, an omnibus and a streetcar pass in front of it, and brick commercial buildings crowd in on the right.\nEdward Lamson Henry painted this in 1869. The church was built in the 1700s, and it was torn down in the 1870s as the neighbourhood turned to business.',
  [sp(0.55, 0.24, 0.08, 'Church tower', 'The tower and weathervane show an eighteenth-century church standing among much newer offices.'),
   sp(0.7, 0.83, 0.08, 'Horse-drawn streetcar', 'A streetcar crosses in front of the church, an example of the new city transport of the day.')])

A('MET11083', 'View of Poestenkill, New York',
  'A raised view looks down a long main street of white houses, red barns and a church, with green hills rising on both sides and storm clouds at the top. A single horse and carriage can be seen on the dirt road.\nJoseph H. Hidley painted this around 1870. He was a self-taught artist who painted village views in the Hudson valley, and Poestenkill is a small town near Troy.',
  [sp(0.83, 0.3, 0.07, 'White church', 'The church with its tall steeple is one of the few buildings that rises above the rooftops.'),
   sp(0.1, 0.85, 0.09, 'Red barns', 'The red barns at the lower left are among the strongest colours in the picture and anchor the corner.')])

A('MET11080', 'The Falls of Niagara',
  'The great falls roar in the distance, seen from a rocky bank with a twisted tree rising on the left. A wide border of golden lettering, with verse and the date 1825, frames the scene on all four sides, and a cloud of mist rises from the base of the falls.\nEdward Hicks painted this around 1825. He was a Quaker preacher and a self-taught painter, and he copied many of his views from prints.',
  [sp(0.72, 0.62, 0.12, 'The falls and mist', 'The falls are shown in an almost flat style, with a column of mist rising in a soft white cloud.'),
   sp(0.18, 0.66, 0.09, 'Animals at the bank', 'Animals like these were often added by Hicks to scenes of wild places, and they were usually not part of the real site.')])

A('MET10491', 'Bay and Harbor of New York from Bedlow\'s Island',
  'A tall-masted ship under full sail glides across a still, green harbour while small sailboats dot the water beyond. A brick fort wall juts into the left of the picture with a flag flying behind it, and a low city skyline lies along the horizon beneath piles of golden cloud.\nThe picture is attributed to Edmund C. Coates and dates from the 1850s. Bedloe\'s Island, now known as Liberty Island, was a military site at the time.',
  [sp(0.1, 0.82, 0.1, 'Fort wall', 'The star-shaped fort on the island, named Fort Wood, is the base on which the Statue of Liberty was later built.'),
   sp(0.65, 0.58, 0.1, 'Ship under sail', 'The ship is shown with every sail set, which is a proud sign of the busy harbour trade.')])

A('MET10858', 'The Tow Boat Conqueror',
  'Two big sailing ships lie side by side in a choppy brown harbour, with a small steam tug pushing in beside them. Flags and long pennants fly from every mast, and a smudge of black smoke trails from the tug\'s funnel.\nJames Guy Evans painted this in 1852. Tugboats like the Conqueror helped sailing ships in and out of port, and Evans specialised in ship portraits.',
  [sp(0.6, 0.28, 0.07, 'Pennants', 'The long streamers at the mastheads were used to carry the names of the ships or the lines that owned them.'),
   sp(0.77, 0.7, 0.1, 'The steam tug', 'The tug\'s tall funnel and paddle housing show how a steam-powered vessel could move sailing ships in the harbour.')])

A('MET11834', 'Leatherstocking\'s Rescue',
  'In a dim forest clearing, a young woman kneels over a fallen companion while a large cat lies on the ground at the left. A hunter takes aim from a rocky ledge at the upper right, and the light picks out the pale dresses against the dark foliage.\nJohn Quidor painted this in 1832. He drew many of his subjects from American literature, and this one comes from a novel by James Fenimore Cooper.',
  [sp(0.17, 0.75, 0.09, 'The animal at left', 'The animal sprawled across the corner shows what the hunter has just done, and it frames the foreground.'),
   sp(0.9, 0.31, 0.07, 'Hunter on the ledge', 'The rifleman at the top right is small and high above the clearing, which sets up a long diagonal through the picture.')])

A('MET10209', 'Shipwreck off Nantucket (Wreck off Nantucket after a Storm)',
  'A battered ship lies on its side in heavy green waves, with its masts broken and its deck swamped by the surf. A rowboat with a few survivors pulls away in the foreground, and two sailing boats approach from the right under a cloudy sky.\nWilliam Bradford painted this around 1860 to 1861. He grew up in Massachusetts and became known for ships and coastal scenes, including later voyages he took to the Arctic.',
  [sp(0.43, 0.5, 0.12, 'The wrecked hull', 'The ship has run onto the shoals, and its golden-brown hull stands out against the sea.'),
   sp(0.56, 0.84, 0.05, 'Rowboat', 'A tiny boat with a few figures in it gives the viewer a scale for the huge waves.')])

A('MET10191', 'Corn Husking',
  'On a stormy night a group of men crouch around a heap of corn beside a farmhouse, tearing the husks away by lamplight. A barn with a rooster weathervane stands at the right, and a lantern glow lights the faces while dark clouds hang overhead.\nDavid Gilmour Blythe painted this around 1863 to 1864. He worked in Pittsburgh and made pictures of country life that carried a sharp, dark edge.',
  [sp(0.94, 0.17, 0.05, 'Rooster weathervane', 'The weathervane on the barn roof is a small farm detail that stands out against the cloudy sky.'),
   sp(0.5, 0.8, 0.09, 'Heap of husks', 'The pile of orange-red ears glows in the lamplight and is the brightest area in the picture.')])

A('MET10178', 'The Boulder and the Flume',
  'A narrow boardwalk winds down through a steep, mossy gorge, with tall rock walls that close in on both sides and a small cascade tumbling over rocks at the bottom. A thin patch of pale light shows at the top where the cliffs open to the sky.\nRalph Albert Blakelock painted this in 1878. The Flume is a famous gorge in Franconia Notch, New Hampshire, and the walkway was built for visitors to explore it.',
  [sp(0.25, 0.83, 0.12, 'Visitor boardwalk', 'The boards zigzag through the ravine, and they were placed so that visitors could pass between the walls.'),
   sp(0.5, 0.08, 0.08, 'Glow in the gorge', 'The only bright part of the picture is the high opening of sky, which gives the gorge a sense of depth.')])

A('MET10149', 'Canadian Rockies (Lake Louise)',
  'Snow-covered peaks rise above a still green lake, with dark spruce trees on the right and a pile of drift logs scattered along the shore. Pale glaciers hang on the highest slopes, and a soft grey haze lies over the mountains.\nAlbert Bierstadt painted this around 1889. It is oil on paper, mounted on board, and it was probably made as a sketch of the Canadian Rockies after a journey west.',
  [sp(0.45, 0.2, 0.1, 'Glacier-covered peak', 'The snowy summit with a hanging glacier is the central point of the view, and it is painted in thin white and pale violet.'),
   sp(0.55, 0.9, 0.09, 'Drifted logs', 'The fallen trunks lying in the shallows lead the eye across the water toward the mountains.')])

A('MET11253', 'Bayside, New Rochelle, New York',
  'A huge, dark tree grows beside a cove, with tall reeds in front of it and a small rowboat on the calm water at the right. A man sits at the lower left among the grasses, and the far shore is a thin line of houses beneath heavy clouds.\nDavid Johnson painted this in 1886. He is known for precise views of the Hudson River valley and nearby shores, and New Rochelle lies on Long Island Sound.',
  [sp(0.4, 0.35, 0.15, 'The old tree', 'The leaves are painted one clump at a time, which is typical of the careful, detailed technique this painter used.'),
   sp(0.82, 0.8, 0.07, 'Boat on the cove', 'A single figure in a small boat sets the scale for the big tree and the water.')])

A('MET437521', 'A Village in a Valley',
  'A sunlit village of pale stone houses and red roofs lies in a wide valley, with a long stone wall and wooden fence crossing the foreground. Heavy blue-grey clouds sweep across the sky and the plain beyond is lit in soft lilac.\nThéodore Rousseau painted this in the late 1820s. It is oil on paper mounted on canvas, which suggests an outdoor study, and Rousseau later became a leader of the Barbizon painters.',
  [sp(0.23, 0.45, 0.1, 'Village roofs', 'The pale walls and red-tiled roofs are painted in quick dabs, a sign that this was done from nature.'),
   sp(0.5, 0.1, 0.1, 'Cloud study', 'The streaked clouds are brushed in quickly, a mark of an outdoor study made on paper before being fixed to a canvas.')])

A('MET459099', 'Landscape with Cattle at Limousin',
  'A group of large trees rises above a flat pasture where cattle graze, and a woman in a pale cap stands among them. A huge, billowing sky of white and grey clouds fills most of the picture, with small patches of blue breaking through.\nJules Dupré painted this in 1837. He belonged to the circle of Barbizon painters, and he was especially known for his cloudy skies and trees.',
  [sp(0.47, 0.28, 0.12, 'Cluster of trees', 'The group of trees is painted as one dark mass, a way of showing mood rather than every leaf.'),
   sp(0.33, 0.81, 0.08, 'Grazing cattle', 'The cattle are placed in a line across the pasture, and they give the landscape its life.')])

A('MET459096', 'Landscape with Ducks',
  'A calm pond mirrors a sunset sky of gold and grey, with dark trees on the far bank and bright green grass in the front. A few white ducks float and rest on the water at the left, and a couple of figures can just be seen under the trees.\nCharles-François Daubigny painted this in 1872. He was a leading painter of rivers and ponds, and he travelled by boat to find his subjects.',
  [sp(0.77, 0.5, 0.1, 'Glowing sky', 'The last light of the sun is picked out in orange and pink touches, and it is repeated on the water below.'),
   sp(0.21, 0.89, 0.07, 'Ducks on the water', 'The white ducks stand out against the dark pond and are the only light accents at the left.')])

A('MET459103', 'The Rocky Path in the Morvan (Chemin des roches dans le Morvan)',
  'A dirt path winds through a shady wood of oak and birch trees and past mossy boulders, toward a bright patch of sky and a small stream tumbling over rocks. The hills of the Morvan stand in a pale distance.\nHenri-Joseph Harpignies painted this in 1869. The Morvan is a wooded upland in central France, and Harpignies lived to the age of 97, painting landscapes for most of his life.',
  [sp(0.42, 0.65, 0.07, 'Stream in the clearing', 'A flash of white water is the brightest spot in the shaded wood and draws the eye into the distance.'),
   sp(0.8, 0.25, 0.12, 'Birch trunks', 'The pale birch trunks contrast with the dark oaks and add to the shifting light.')])

A('MET435660', 'Ravine at Sorrento',
  'A steep, narrow ravine of golden rock is overgrown with green shrubs and trees, with a dark cave opening at the left and a tuft of spiky plants at the top. A strip of pale sky shows above, and a thin trickle of water runs down the rocks at the bottom.\nÉdouard Bertin made this oil sketch on paper, mounted on board, after 1821. He travelled in Italy, where painters liked to study the rocky gorges near Sorrento.',
  [sp(0.07, 0.57, 0.07, 'Dark cave mouth', 'The small hollow in the cliff is painted in deep brown and is the darkest part of the picture.'),
   sp(0.6, 0.27, 0.07, 'Spiky plant', 'A tuft of spiky leaves against the sky is a sign of the southern setting, far from northern woods.')])

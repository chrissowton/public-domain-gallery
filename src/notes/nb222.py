# Batch 222: paintings and drawings from the Metropolitan Museum of Art (thin sourcing: two hotspots only where there is a real fact to add).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET10150', 'Merced River, Yosemite Valley',
  'A still, glassy river reflects sheer granite cliffs and a distant pinnacle, while storm light breaks through clouds over a grassy bank dotted with pines. Tiny figures and boats give the scene its enormous scale.\nAlbert Bierstadt first visited Yosemite in 1863 and painted this view in his New York studio in 1866. Like many of his Western pictures it heightens the height of the walls and the drama of the light, so that the valley seems grander than a visitor would find it.',
  [sp(0.16, 0.93, 0.05, 'Tiny boat and campers', 'The small boat and the people at the water\u2019s edge are only a few brushstrokes, but they give the cliffs their sense of height. Bierstadt used small figures in this way throughout his career.'),
   sp(0.45, 0.3, 0.13, 'Studio drama', 'Bierstadt sketched in the valley but built the finished canvas back in New York, where he could arrange clouds, mist and rock for effect. Visitors found the results more spectacular than reality.')])

A('MET11623', 'Long Island Farmhouses',
  'A shingled farmhouse sits on a green rise behind a split-rail fence, with a bare, crooked tree spreading across the right and farm buildings clustered beyond. A grey spring or autumn sky hangs low over the quiet scene, and tiny figures stand at the doorway.\nWilliam Sidney Mount, a Long Island painter who spent his life in and around Setauket, painted this in 1862 or 1863. He was famous for rural genre scenes and, for outdoor work, famously had a horse-drawn wagon fitted out as a portable studio.',
  [sp(0.36, 0.52, 0.1, 'Local farmstead', 'Mount was born on Long Island and mostly painted its farms and people. Houses like this, with plain gabled roofs and simple outbuildings, were the setting of his daily life.'),
   sp(0.45, 0.12, 0.14, 'Painted outdoors', 'Mount fitted a horse-drawn wagon as a travelling studio, with a skylight and a stove, so that he could paint skies and landscapes from nature in all weathers.')])

A('MET11938', 'Still Life: Flowers and Fruit',
  'Roses, peonies, irises, morning glories and tulips crowd a glass bowl beside a basket of plums and grapes, peaches and a pineapple, all set on a marble ledge against a dark ground. A small bird\u2019s nest with eggs rests among the fruit.\nSeverin Roesen, born in Germany, worked in New York before moving to Pennsylvania, and was among the most successful American still-life painters of the 1850s. His luxuriant pictures, with their every petal sharply drawn, were popular with the growing class of prosperous urban buyers.',
  [sp(0.77, 0.83, 0.06, 'Bird\u2019s nest', 'A nest with eggs is a recurring motif in Roesen\u2019s still lifes. It is often read as a symbol of home and domestic abundance, in keeping with the mood of the pictures.'),
   sp(0.3, 0.35, 0.15, 'Flowers of every season', 'Blossoms that never bloom at the same time are painted together in one bouquet. The picture is an ideal of abundance, assembled in the studio, rather than something a viewer could ever see in a garden.')])

A('MET11737', 'Still Life with Cake',
  'Wedges of iced sponge cake lie on a blue-rimmed plate beside green grapes, dried dates and a glass of golden wine, set along a bare ledge against a dark wall. The foreground is lit evenly from the left, and the artist\u2019s name and the date appear at the lower right.\nRaphaelle Peale, eldest son of Charles Willson Peale of Philadelphia, is often called the first professional still-life painter in America. He worked in a spare, ledge-and-wall format with few objects, and signed and dated this panel in 1818.',
  [sp(0.42, 0.62, 0.12, 'The cake', 'Cut into wedges with the icing showing, the cake is the heart of the picture. Peale painted ordinary food with a plain directness that made humble objects look monumental.'),
   sp(0.26, 0.5, 0.08, 'Wine glass', 'The glass is drawn with a few thin highlights, which suggest its transparency. Peale made a speciality of rendering such simple, clearly lit objects.')])

A('MET12037', 'Astarte',
  'A pale robed goddess stands with a crescent at her feet within a gold-framed niche, while a dark, winged void opens above her. Quick, loaded strokes of blue, gold, red and white give the tall narrow sketch a shimmering look.\nJohn Singer Sargent made it as a study for his mural decoration in the Boston Public Library, which occupied him for almost thirty years from 1890. Astarte was a Phoenician goddess linked with the moon, and the crescent identifies her among the pagan gods that Sargent planned to show.',
  [sp(0.5, 0.86, 0.12, 'Crescent', 'Astarte is associated with the moon, and the curved horn at her feet is her attribute. In the Boston scheme, she belongs to the group of ancient gods that Sargent contrasted with later religion.'),
   sp(0.5, 0.1, 0.1, 'Library mural', 'Sargent\u2019s \u201cTriumph of Religion\u201d for the Boston Public Library was a long project of 1890 to 1919. Many oil sketches like this one survive from the planning stage.')])

A('MET12110', 'The Hermit (Il solitario)',
  'An old bearded man lies back against rocks in a sunlit pine wood, his thin body painted in the same pale blues and golds as the stones around him. A young deer stands beside him and merges with the tawny brush.\nJohn Singer Sargent painted it in 1908 during one of his summer painting trips in the Alps, where he gave up portraits for a time to paint landscape and friends. The animal recalls old stories of holy hermits who tamed wild creatures, though Sargent gives no clear sign of a saint.',
  [sp(0.32, 0.65, 0.08, 'The deer', 'Hermits in Christian legend, such as Saint Jerome, are often shown with an animal companion. Sargent borrows the idea but leaves the man unnamed.'),
   sp(0.5, 0.15, 0.1, 'Hanging lichen', 'Pale lichen drapes from the pine trunks and is painted in quick, scumbled strokes. Sargent\u2019s Alpine summers produced many studies of rock, sunlight and tangled woodland.')])

A('MET13313', 'Evening in the Woods',
  'A warm, golden light fills an opening among slim beech trunks, glowing at the end of a path that follows a small, still stream. The foreground is dark and quiet, with reflections in the water and scattered fallen branches.\nWorthington Whittredge, a leading member of the Hudson River School, painted this in 1876. He had studied in Düsseldorf and Rome, and on returning home his woodland interiors grew softer and more intimate, a change often linked to the example of French Barbizon painters.',
  [sp(0.45, 0.62, 0.12, 'Glowing clearing', 'The pool of light at the end of the path is the picture\u2019s focus. Whittredge liked to draw the eye into a forest along a path toward a bright opening.'),
   sp(0.2, 0.88, 0.1, 'Still water', 'The pond in the foreground repeats the glowing sky in a dark mirror. It was a favourite device in his late landscapes of the quiet New England and New Jersey countryside.')])

A('MET11290', 'Yosemite Falls, from Glacier Point',
  'A narrow gorge opens beneath a rock overhang, with the great waterfall of Yosemite Falls plunging in the distance and distant ranges fading into a pale sky. Dark pines at the lower right anchor the composition.\nWilliam Keith, a Scottish-born painter who settled in California and was a friend of the naturalist John Muir, painted it in 1879. Glacier Point looks down into Yosemite Valley from the south rim, and it was already one of the most popular viewpoints for tourists and artists.',
  [sp(0.5, 0.28, 0.12, 'Overhanging rock', 'The ledge sticking out from the cliff at Glacier Point is a landmark, now called Overhanging Rock, that visitors have walked out on since the nineteenth century.'),
   sp(0.67, 0.41, 0.1, 'Yosemite Falls', 'Taken together, the upper and lower falls drop about 2,400 feet, among the tallest waterfalls in North America. Keith views them from across the valley.')])

A('MET11904', 'New Jersey Beach',
  'Long green-grey waves roll in under a pale, hazy sky and spill across a wet beach, with no boats or people to break the view. The horizon is low and the whole picture is built from soft greys and silvery greens.\nWilliam Trost Richards, a Philadelphia painter, became a specialist in the sea after trips to England and the coast of Cornwall, and he made many pictures of the Atlantic shore. This one dates from 1901, late in his career, and shows the foam and the thin wet sand with patient care.',
  [sp(0.5, 0.55, 0.12, 'Breaking wave', 'Richards painted waves with thin, transparent greens over pale grounds so that light seems to pass through the water. He studied this effect for decades.'),
   sp(0.08, 0.88, 0.09, 'Wet sand', 'The shine on the sand, where the wash has just drawn back, reflects the sky. It is the one place in the picture where the near ground shows the sky\u2019s colour.')])

A('MET12823', 'George Washington before the Battle of Trenton',
  'George Washington stands in the blue and buff uniform of a general, one hand on his hip and the other on the bridle of his horse, while a young soldier kneels beside the animal. Behind them, small smoke-wreathed figures fight in the distance beneath a stormy sky.\nJohn Trumbull had served in the Continental Army and became its best-known painter. He portrayed Washington many times, and this image of the commander at the moment before the victory at Trenton, in December 1776, was painted in the early 1790s.',
  [sp(0.68, 0.48, 0.12, 'Continental uniform', 'Washington wears the blue coat with buff facings and gold epaulettes that identified a general officer in the Continental Army.'),
   sp(0.3, 0.76, 0.07, 'Battle in the distance', 'The tiny skirmish behind the group is the fighting at Trenton, where Washington\u2019s army crossed the Delaware and surprised the Hessian garrison on 26 December 1776.')])

A('MET12819', 'Alexander Hamilton',
  'A man with powdered grey hair, wearing a dark coat and a white cravat, turns his head to one side against a plain brown background. The face is carefully modelled, while the clothing is painted in broad dark masses.\nJohn Trumbull painted Hamilton, the first US Treasury Secretary, who was killed in a duel with Aaron Burr in 1804. This portrait dates from 1804 to 1806, and it was among the images that kept Hamilton\u2019s memory before the public after his death.',
  [sp(0.7, 0.2, 0.14, 'Plain ground', 'Trumbull sets the sitter against bare brown paint with no props or setting, a simple format for a statesman\u2019s portrait that puts all the attention on the head.'),
   sp(0.45, 0.65, 0.1, 'Linen cravat', 'The white stock and ruffle, painted in a few thick, bright strokes, is the lightest area of the canvas and draws the eye down from the face.')])

A('MET13199', 'Hagar and Ishmael',
  'A woman in a green headcloth and red robe holds her faint, half-clothed son in a rocky wilderness, while an angel with streaming orange drapery leans from the clouds and points toward unseen help. A dark water skin lies on the ground at the lower left.\nBenjamin West, a Pennsylvania-born painter who became president of the Royal Academy in London, first painted the subject in 1776 and reworked it in 1803. The Bible tells how Hagar and Ishmael, sent away by Abraham, nearly died of thirst before an angel showed them a well.',
  [sp(0.36, 0.92, 0.06, 'Empty water skin', 'The leather bottle on the ground recalls the Genesis story, in which Hagar ran out of water in the desert and left her son under a bush to avoid watching him die.'),
   sp(0.68, 0.2, 0.1, 'Angel\u2019s gesture', 'The angel directs Hagar toward a well that she had not noticed. West makes the pointing hand the turning point of the story.')])

A('MET13200', 'Moses Shown the Promised Land',
  'A bearded Moses sits on a dark cliff top with his arms raised, while a tall angel in white swirling drapery reaches out toward a distant land and small winged children gather in shafts of light at the upper left.\nBenjamin West, who became president of the Royal Academy in London, painted many biblical subjects. Here, in a sketch-like oil of 1801, he illustrates the moment in Deuteronomy when Moses sees the land of Canaan from a mountain but is told he will never enter it.',
  [sp(0.3, 0.14, 0.07, 'Rays of light', 'The beams of light break through the stormy clouds like a vision. West used strong light from above in his religious pictures to suggest divine presence.'),
   sp(0.68, 0.22, 0.09, 'The angel points', 'The angel\u2019s outstretched hands show the distant country. According to Deuteronomy, Moses saw it from Mount Nebo, then died without crossing the Jordan.')])

A('MET10810', 'Arcadia',
  'In a sunny meadow edged with willows, a naked youth plays a double flute while two others recline on a cloth in the grass, one holding a small lyre. The grass and leaves glow in warm greens.\nThomas Eakins painted it around 1883 while teaching at the Pennsylvania Academy of the Fine Arts. He also made photographs of nude models in an outdoor setting in the same year, which helped him to plan the poses, and related ideas appear in his later painting The Swimming Hole.',
  [sp(0.64, 0.6, 0.08, 'The piper', 'Eakins posed his figures outdoors, and photographs from 1883 show that he used living models rather than inventing the poses. This helped his nudes to look natural instead of classical.'),
   sp(0.28, 0.7, 0.13, 'Reclining pair', 'The two resting figures are placed in a shallow band across the middle of the picture, an arrangement like a classical relief, with the idea of a mythical golden age.')])

A('MET10824', 'Pushing for Rail',
  'Under a pale morning sky, men stand in a vast golden marsh. Some hold long poles, one raises a gun, and tiny sails appear on the far horizon. The reeds spread uniformly to the edge of the world.\nThomas Eakins painted it in 1874 after spending days in the marshes of the Delaware River near Philadelphia. In rail shooting, a poler pushed a flat boat through the high reeds at high tide while a gunner shot the small birds as they flew up.',
  [sp(0.76, 0.66, 0.06, 'Gunner and poler', 'The hunter aims while the poler pushes. The sport depended on a high tide that lifted boats into the reeds and made the rail birds fly.'),
   sp(0.41, 0.58, 0.04, 'Sails on the river', 'The white sails far off mark the Delaware. Eakins loved sailing and rowing on this river, and he often put the river and its boats into his pictures.')])

A('MET10812', 'Carmelita Requena',
  'A young woman in a bright red scarf and jacket looks down in profile, her head slightly bowed, against a dark red-brown background. The jacket is built from thick, direct strokes of orange and blue, while the face is carefully modelled.\nThomas Eakins painted it in 1869, the year he finished his studies in Paris with Jean-L\u00e9on G\u00e9r\u00f4me and traveled to Spain. Its bold colour and solid paint show a debt to Spanish painting and a love of strong realistic effects.',
  [sp(0.25, 0.28, 0.1, 'Red headscarf', 'The scarf is a mass of thick, loaded red that Eakins brushed on freely. Intense colour accents like this recur in his early portraits.'),
   sp(0.5, 0.8, 0.14, 'Braided jacket', 'The trim, with blue and white braiding, is built up in lumps of paint. The costume is treated with as much attention as the sitter.')])

A('MET11141', 'The Studio',
  'In a cluttered artist\u2019s studio, a man in a black coat plays the cello while a second man plays the violin beside an easel. Frames and canvases line the walls, and a portfolio lies open on the floor. The room is lit by a rich, reddish brown light.\nWinslow Homer painted it in 1867, soon after a stay in Paris, and signed it in the lower right. It is one of his rare interior scenes, and it shows two friends at amateur music, a subject more European than the American country life for which he became known.',
  [sp(0.5, 0.955, 0.05, 'Signature and city', 'Homer wrote \u201cN.Y. \u201967\u201d under his name, which tells us it was painted in New York after he returned from his months in France.'),
   sp(0.75, 0.65, 0.08, 'Easel', 'The tall easel with a blank canvas stands at the centre of the studio. Homer often worked from the real objects around him, and he used a similar simple setup for the next decade.')])

A('MET11136', 'Searchlight on Harbor Entrance, Santiago de Cuba',
  'At night, a beam of electric light sweeps across a cloudy sky from the harbour mouth while an old cannon on a stone parapet points out to sea. A domed lookout turret and a ruined arch stand against the dark.\nWinslow Homer painted it in 1901, after the Spanish\u2013American War of 1898. The searchlight was a new kind of naval weapon used by the US fleet that blockaded Santiago, and Homer places it above the old Spanish fortifications, so that new and old technologies share one picture.',
  [sp(0.62, 0.3, 0.1, 'Searchlight beam', 'A pale shaft crosses the night sky. Searchlights were used by blockading US ships off Santiago to catch Spanish vessels trying to escape the harbour in 1898.'),
   sp(0.25, 0.4, 0.1, 'Spanish sentry box', 'The domed turret is the kind of watch post called a garita, built into Spanish colonial fortifications to guard harbours across the Caribbean.')])

A('MET11126', 'Maine Coast',
  'A huge wave bursts on dark rocks in a haze of white spray, sending foam streaming across the foreground and into a grey sky. Teal water runs between the ledges, and the whole picture is held together by cool greys and silvery whites.\nWinslow Homer painted it in 1896 at Prouts Neck, Maine, where he had lived since 1883. He worked in a studio close to the shore so that he could study the surf at all hours, and he built the foam in thick, dragged paint over thinner dark washes.',
  [sp(0.15, 0.3, 0.14, 'Wave burst', 'The spray is made with thick, almost dry white paint dragged and dabbed over a darker ground, so that it looks light and unstable like real foam.'),
   sp(0.75, 0.8, 0.12, 'Granite ledges', 'The dark rocks are the Maine granite of Prouts Neck. Homer made them heavy and still to contrast with the moving water that breaks over them.')])

A('MET11113', 'Cannon Rock',
  'Turquoise waves sweep in toward a rock-lined channel, their crests broken into white foam under a pale grey sky. Dark rocky ledges frame the sea at the left and right, and no ships or people are in sight.\nWinslow Homer painted it in 1895 in Maine, where he lived on the coast. In his late sea paintings he left out people and incidents and made the weather, the water and the rocks the only subjects, which gave them a stern, timeless feeling.',
  [sp(0.33, 0.34, 0.08, 'Breaking crest', 'A single bright crest rolls forward in the middle distance. Homer set the white of this wave against the deep green of the water to give a focus to an otherwise empty sea.'),
   sp(0.85, 0.75, 0.14, 'Dark headland', 'The almost black rocks at the right edge push the viewer\u2019s eye back toward the water. Homer often used such heavy foreground masses to emphasise depth.')])

A('MET10777', 'Landscape with Shepherd',
  'A broad river valley spreads out under a soft blue sky, with distant hills in haze, a waterfall tumbling over rocks in the middle ground, and a large dark tree rising at the left. A tiny shepherd and his flock rest on the plain.\nRobert S. Duncanson, a self-taught African American painter in Cincinnati, painted it in 1852. He found his first patrons there, including the collector Nicholas Longworth, and became one of the most celebrated landscape painters in the United States and later in Britain.',
  [sp(0.55, 0.36, 0.12, 'Hazy hills', 'The blue-grey hills melt into the sky in the manner of Claude Lorrain and the Hudson River School, whose idealised, light-filled views Duncanson greatly admired.'),
   sp(0.65, 0.8, 0.1, 'Waterfall', 'A small cascade breaks the dark foreground. Duncanson often included falls and streams in the Ohio Valley landscapes that made his reputation.')])

A('MET12552', 'Jungle Tales (Contes de la Jungle)',
  'Three people sit close together in a pale wicker chair against a blue wall patterned with flowers: a mother reads from a book while two girls lean in to listen, one resting her cheek on her hand. Gold-winged forms sweep across the upper right.\nThe American-born, London-based portrait painter James Jebusa Shannon painted it in 1895. The title refers to the stories of the Jungle Book, which Rudyard Kipling had published the year before, and the picture catches the pleasure of a family hearing tales read aloud.',
  [sp(0.65, 0.36, 0.06, 'The book', 'The story being read is likely Kipling\u2019s Jungle Book, which was a runaway success when it came out in 1894. The picture celebrates children\u2019s reading as a loved ritual of the home.'),
   sp(0.6, 0.1, 0.07, 'Gold wings', 'The gold, wing-like shapes at the top reflect the fashion for Japanese-influenced decorative backgrounds in painting of the 1890s, which Shannon uses to flatten the space behind the figures.')])

A('MET13124', 'Interior View of the Metropolitan Museum of Art when in Fourteenth Street',
  'A woman in black bends toward a glass case in a gallery with deep red walls, while paintings in thick gold frames are hung up to the ceiling around a doorway that opens into another room. Polished boards stretch across the floor.\nFrank Waller painted this view in 1881. The museum had occupied a house at 128 West 14th Street in New York from 1873 until it moved to its present building in Central Park in 1880, and Waller recorded the earlier galleries, with their crowded hang, soon after the move.',
  [sp(0.62, 0.47, 0.09, 'Display case', 'The glass case in the back room probably holds the Cypriot antiquities from the Cesnola Collection, one of the first major acquisitions for the young museum.'),
   sp(0.9, 0.2, 0.1, 'Floor-to-ceiling hang', 'Pictures were hung frame to frame up to the ceiling, the usual way in nineteenth-century galleries. The effect is quite unlike the sparse displays of today.')])

A('MET13180', 'The Factory Village',
  'A great leafy tree frames a view over a Connecticut valley, where white mill buildings, church steeples and rooftops cluster beside a river, and a tall brick chimney sends a plume of smoke into a bright blue sky.\nJulian Alden Weir, an American Impressionist, painted it in 1897. The mill town is commonly identified as Willimantic, near his Connecticut farm, and he blends a view of industry with soft light and fresh colour, instead of treating the factory as an intrusion on nature.',
  [sp(0.82, 0.62, 0.07, 'Mill chimney', 'The smoking chimney belongs to a textile mill. Weir does not hide the industry of the valley but places it peacefully among trees and lawns.'),
   sp(0.4, 0.25, 0.15, 'Framing elm', 'The great tree arching across the picture is a device borrowed from older landscape painting, which makes the village seem to lie in a sheltered, green space.')])

A('MET12846', 'Glass Blowers of Murano',
  'In a dim workshop, a glowing furnace lights glassblowers shaping a molten bubble at the end of a pipe, while women sit nearby in the shadows, one working at a bench. A green jug and a straw-covered flask stand in the foreground.\nCharles Frederick Ulrich, an American painter who lived in Venice and Munich, painted it in 1886, and it entered the museum as a gift that same year. Murano has been Venice\u2019s glassmaking island since 1291, when the city moved the furnaces there to reduce the risk of fire.',
  [sp(0.55, 0.5, 0.06, 'Furnace glow', 'The hot furnace mouth is the only strong light, and Ulrich uses it to silhouette the glassmakers. His interior scenes of workshops often focus on one such blaze.'),
   sp(0.85, 0.88, 0.08, 'Green jug', 'The green earthenware jug in the corner was a common household container in Italy. It shows how much attention Ulrich paid to everyday objects in the workshop.')])

A('MET437345', 'Cider',
  'Men and women work together in a sunny farmyard, pressing apples in a wooden frame, carrying baskets of fruit and resting, while a family group sits at the right and sheep graze under a rough shelter. The figures are set along the picture like a frieze.\nPierre Puvis de Chavannes, best known for huge murals, made this oil around 1864. Its pale, flattened colours and calm, rhythmic poses give a timeless character to a scene of harvest and country labour.',
  [sp(0.47, 0.55, 0.06, 'The press', 'A heavy wooden screw press squeezes the apples. Puvis shows country work as a shared and orderly activity, without anecdotes or any sign of toil.'),
   sp(0.75, 0.8, 0.07, 'Family group', 'A mother with a baby and another woman sit at the edge. Puvis often placed such quiet figures at the edge of his compositions as a pause in the rhythm.')])

A('MET436163', 'Three Dancers Preparing for Class',
  'Three dancers in blue-tinted tutus lean, stretch and adjust their costumes in a room with pale windows. Their skirts are drawn in layers of soft chalk, and the floor behind them is crossed with hard diagonal shadows.\nEdgar Degas made this pastel after 1878, when he turned more and more to pastel for his dance subjects. He built the colour in layers, fixed some of them and then worked over them, and the technique gives the tulle its misty, transparent quality.',
  [sp(0.28, 0.55, 0.15, 'Layered tulle', 'Degas laid blue, white and grey chalk over one another and sometimes fixed an early layer before adding another, so that the skirts seem filmy and translucent.'),
   sp(0.2, 0.12, 0.1, 'Rehearsal room windows', 'The pale grey light from tall windows is typical of the rehearsal rooms Degas drew, where dancers practised away from the stage glare.')])

A('MET438123', 'A Man Leaning on a Parapet',
  'A dark, solitary figure in a long coat leans on a low wall in front of a pale building, with a slim tree trunk rising at the left and bands of grey, brown and gold stretching across the small panel. Short strokes of paint form the texture of the wall.\nGeorges Seurat painted it around 1881, when he was in his early twenties and still developing the technique of dots and tiny strokes of colour for which he later became famous. The Met received it as a bequest from Mrs Charles Wrightsman in 2019.',
  [sp(0.5, 0.58, 0.1, 'Silhouette', 'The man is a plain dark shape without any detail. Seurat reduced figures to simple silhouettes, a habit that continued into his famous Parisian park scenes.'),
   sp(0.15, 0.5, 0.1, 'Slender tree', 'The tree\u2019s dark trunk divides the panel and anchors the left side. Seurat made many small oil sketches like this one on wood, to study light and composition before larger paintings.')])

A('MET439631', 'Ovid among the Scythians',
  'A pale, draped poet lies at the left on a grassy slope, surrounded by nomads with horses, dogs and children, while a dark horse stands in the centre and mountains and a lake stretch behind them. The colours are earthy and rich.\nEug\u00e8ne Delacroix painted a larger version of the subject in 1859, and this smaller oil on paper laid on wood dates from 1862. The Roman poet Ovid was banished to the Black Sea shore in AD 8, and the Scythians, in Delacroix\u2019s telling, welcome him with gifts of fruit and milk.',
  [sp(0.27, 0.65, 0.07, 'The exiled poet', 'Ovid, banished by the emperor Augustus, lies in a blue robe, a pensive figure among the nomads. Some critics have read the subject as a reflection on the artist\u2019s own sense of isolation.'),
   sp(0.72, 0.62, 0.09, 'Dark horse', 'The Scythians were horsemen who lived on mares\u2019 milk. Delacroix, who adored painting horses, places this handsome animal at the centre of the scene.')])

A('MET435752', 'Young Mother Gazing at Her Child',
  'A young mother in a white blouse and embroidered skirt holds her bare, blond child on her lap in a dim rustic interior with a hearth and cooking pot behind. She looks down at him, and he looks directly out at the viewer.\nWilliam Bouguereau painted it in 1871. He was one of the most successful academic painters of his time, and made many pictures of mothers and children dressed in Italian peasant costume, rendered with a very smooth, polished surface.',
  [sp(0.33, 0.58, 0.12, 'Embroidered lap cloth', 'The colourful woven apron over the dark skirt is painted with careful detail. Bouguereau liked to add folk costume to his scenes of Italian country life.'),
   sp(0.9, 0.42, 0.08, 'Hearth and pot', 'The iron pot and tools by the fire make the setting a simple kitchen. Bouguereau\u2019s peasant settings were studio inventions designed to appeal to prosperous buyers, not records of real poverty.')])

A('MET437512', 'The Banks of the Bi\u00e8vre near Bic\u00eatre',
  'Tall slender trees arch overhead in a stylised pattern, their pinnate leaves repeated like lace against a pale sky. A fenced path runs through a park, with two tiny figures walking toward the viewer and a pink-roofed arcaded structure peeping through the trees.\nHenri Rousseau, nicknamed Le Douanier, worked as a customs clerk and taught himself to paint. He made this picture around 1908 or 1909 in the Paris suburbs, giving ordinary scenery the same dreamlike clarity as his jungle paintings.',
  [sp(0.78, 0.46, 0.1, 'Arched structure', 'The row of arches in the background resembles an aqueduct, a feature of the Bi\u00e8vre valley south of Paris. Rousseau would paint such local landmarks into his suburban pictures.'),
   sp(0.4, 0.25, 0.14, 'Feathery leaves', 'Each leaf is drawn carefully and repeated in a regular pattern. The same habit appears in Rousseau\u2019s jungle pictures, where plants form patterned screens.')])

A('MET437383', 'Pandora',
  'A slender, softly lit nude figure stands in a haze of floating flowers, pinks and oranges, with a bare branch rising against a turquoise sky. The blossoms drift across the tall narrow canvas without any visible ground.\nOdilon Redon painted it around 1914. In Greek myth, Pandora was the first woman, who opened a jar that released the world\u2019s troubles. Redon omits the jar and the story\u2019s warning, turning her into a delicate figure of beauty among imaginary flowers.',
  [sp(0.58, 0.72, 0.1, 'Missing jar', 'In the myth Pandora is identified by a jar or box. Redon leaves it out and gives us only a figure in a garden, a change that shifts the mood from warning to pure imagination.'),
   sp(0.4, 0.93, 0.12, 'Dreamed flowers', 'The blossoms at the bottom are invented, not botanical studies. After 1900 Redon concentrated on bright colour and made flowers one of his main subjects in oil and pastel.')])

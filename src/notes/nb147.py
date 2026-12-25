# Batch 147: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q119059512', 'Mendicants of the Roman Campagna', 'Two women and a child rest among old Roman stones, with the open countryside around Rome stretching away behind them.\nEdward Villiers Rippingille painted this in Rome and signed it in 1840. When it reached the Royal Academy in 1844 he was angry that it hung near the floor, but the collector John Sheepshanks found it there and bought it.', [
    sp(0.442, 0.419, 0.09, 'Red headcloth', 'Propped on one elbow, a woman looks out with a tired and thoughtful gaze.'),
    sp(0.61, 0.54, 0.09, 'Asleep', 'A second woman rests her head on her arm beside the drowsy child.'),
    sp(0.702, 0.102, 0.08, 'The stone basin', 'A great carved vessel stands on broken masonry, a leftover of ancient grandeur.'),
], 'https://en.wikipedia.org/wiki/Mendicants_of_the_Roman_Campagna')
A('Q119063033', 'Curtius Leaping into the Gulf', 'A Roman soldier in armour drives his white horse over the edge of a chasm and into the dark below.\nBenjamin Haydon painted this huge canvas in 1842. The story, told by Livy, is of Marcus Curtius, who gave his life to close a pit that had opened in the Forum. Haydon gave the hero his own face.', [
    sp(0.432, 0.104, 0.09, 'The hero', 'Helmeted and calm, the rider has the features of the painter himself.'),
    sp(0.268, 0.522, 0.12, 'The horse', 'Its head plunges downward, modelled on the sculpture Haydon admired at the British Museum.'),
    sp(0.074, 0.428, 0.06, 'The spear', 'The point of the weapon juts out over the empty drop.'),
], 'https://en.wikipedia.org/wiki/Curtius_Leaping_into_the_Gulf')
A('Q119063728', 'Jerusalem from the Mount of Olives', 'Jerusalem spreads along a ridge under a wide pale sky, seen across a deep valley.\nDavid Roberts travelled through the Middle East and turned his drawings into large views like this one of 1842. Pilgrims coming from the River Jordan gather in the foreground, while the city, then under Ottoman rule, glows in the distance.', [
    sp(0.572, 0.39, 0.05, 'The dome', 'A great dome rises above the walls and marks the centre of the view.'),
    sp(0.681, 0.862, 0.07, 'Pilgrims', 'A small group of travellers rests on the slope after the long road.'),
    sp(0.224, 0.706, 0.1, 'The valley', 'Deep folds of bare hillside separate the watchers from the city.'),
], 'https://en.wikipedia.org/wiki/Pilgrims_Approaching_Jerusalem')
A('Q119065270', 'The Battle of Waterloo', 'Smoke drifts across a vast plain packed with soldiers, riders and guns under a stormy sky.\nWilliam Allan finished this very wide picture in 1843. It shows the climax of the battle, as the French Imperial Guard attacks the ridge and Wellington, with his staff beside a gun battery, orders a general advance.', [
    sp(0.844, 0.641, 0.14, 'The commanders', 'A knot of officers on horseback watches the fighting from the right.'),
    sp(0.559, 0.759, 0.1, 'The guns', 'Gunners work their cannon close beside the officers, firing into the smoke.'),
    sp(0.203, 0.769, 0.14, 'The crush', 'Ranks of men blur into one dense, struggling mass across the field.'),
], 'https://en.wikipedia.org/wiki/The_Battle_of_Waterloo_(Allan)')
A('Q119065529', 'John Knox Reproving Mary, Queen of Scots', 'A tall man in black stands stiffly before a young queen in white, while another man kneels to plead with her.\nWilliam Powell Frith painted this in 1844. It shows one of the meetings in which the reformer John Knox challenged Mary over her plan to marry Lord Darnley. Sir John Erskine tries more gently to change her mind.', [
    sp(0.22, 0.221, 0.07, 'John Knox', 'Upright and unbending, the preacher delivers his rebuke to the queen.'),
    sp(0.681, 0.512, 0.08, 'The queen', 'Mary turns her eyes upward, appearing upset and close to tears.'),
    sp(0.783, 0.553, 0.07, 'Erskine', 'He bends low at her side, offering softer words than Knox.'),
], 'https://en.wikipedia.org/wiki/John_Knox_Reproving_Mary,_Queen_of_Scots')
A('Q119077053', 'Mr Honeywood Introduces the Bailiffs', "A young man in a gold coat presents two rough-looking guests to a lady in a lace gown.\nWilliam Powell Frith painted this scene from Oliver Goldsmith's comedy The Good-Natur'd Man in 1850. The debt-ridden Honeywood has dressed the bailiffs who came for his goods in his own clothes, and is passing them off as friends.", [
    sp(0.275, 0.386, 0.07, 'Miss Richland', 'She stands politely, waiting to meet the strange pair of visitors.'),
    sp(0.712, 0.324, 0.08, 'A borrowed coat', 'The first bailiff throws back his head, ill at ease in fine dress.'),
    sp(0.864, 0.663, 0.09, 'An awkward bow', 'The second man bends so low that his long coat flaps outward.'),
], 'https://en.wikipedia.org/wiki/Mr_Honeywood_Introduces_the_Bailiffs_to_Miss_Richland_as_His_Friends')
A('Q119078572', 'King James Receiving News of the Landing of William', 'A seated king looks stunned as courtiers crowd round a red-draped table in a richly hung room.\nEdward Matthew Ward painted this subject in 1850, and this smaller version followed in 1851. James II hears at Whitehall that his nephew William of Orange has landed in Devon with an army. The news marked the collapse of his rule, and he soon fled to France.', [
    sp(0.623, 0.513, 0.07, 'The king', 'Slumped in his chair, James absorbs the blow with a fixed stare.'),
    sp(0.702, 0.421, 0.06, 'The queen', 'Mary of Modena, in white, leans toward him with concern.'),
    sp(0.183, 0.647, 0.09, 'Behind the screen', 'A figure hangs back at the edge, listening and adding an air of plotting.'),
], 'https://en.wikipedia.org/wiki/King_James_Receiving_News_of_the_Landing_of_William_of_Orange')
A('Q119081115', "The 'Victory' Towed into Gibraltar", 'A battered warship is hauled through rough seas beneath the great Rock of Gibraltar.\nClarkson Stanfield painted this in 1853, looking back half a century. A week after the Battle of Trafalgar, and after a violent storm, HMS Victory reaches port with the body of Admiral Nelson on board.', [
    sp(0.308, 0.522, 0.09, 'HMS Victory', 'Her broken masts and torn rigging show what the ship has been through.'),
    sp(0.62, 0.389, 0.11, 'The Rock', 'The towering cliff gives the scene a solemn and solid backdrop.'),
    sp(0.58, 0.833, 0.08, 'Boats', 'People in small craft ride the swell to watch the ship pass.'),
], 'https://en.wikipedia.org/wiki/The_Victory_Towed_into_Gibraltar')
A('Q119083482', 'Claude Duval', 'A highwayman in a scarlet coat watches as a lady in a pale gown dances beside a stopped coach.\nWilliam Powell Frith painted this for the Royal Academy in 1860. The story, taken from Macaulay, is that the French robber Claude Duval asked a lady to dance with him on the heath instead of taking all her money.', [
    sp(0.692, 0.603, 0.08, 'Duval', 'The gallant thief bows toward his partner with a flourish of his hand.'),
    sp(0.427, 0.675, 0.09, 'The dancer', 'In pale silk, the lady steps carefully with her eyes lowered.'),
    sp(0.163, 0.617, 0.1, 'The gang', 'Armed companions lounge and sort through the loot beside the road.'),
], 'https://en.wikipedia.org/wiki/Claude_Duval_(painting)')
A('Q119139350', 'An Idyll of 1745', "A young drummer in a red coat plays his fife to three girls huddled on the grass.\nJohn Everett Millais painted this imagined pause in the Jacobite rising of 1745 in 1884. The soldier belongs to the army sent against the rebels, yet for a moment the music holds his enemies' children. The Pettigrew sisters posed for the girls.", [
    sp(0.183, 0.49, 0.1, 'The fife player', 'Intent on his tune, the young soldier sits against a tree.'),
    sp(0.742, 0.505, 0.11, 'The listeners', 'The sisters press close together, wary and fascinated at once.'),
    sp(0.055, 0.857, 0.06, 'The drum', 'His painted drum rests on the ground beside him while he plays.'),
], 'https://en.wikipedia.org/wiki/An_Idyll_of_1745')
A('Q119187546', 'The Van Dyck Room, Wilton', 'Light falls across a grand gilded drawing room where a few small figures sit reading among red chairs.\nJohn Lavery painted it while staying at Wilton House as a guest of the Earl of Pembroke, and dated it 1920. The room, designed by Inigo Jones, is named for the portraits by Anthony van Dyck that fill its walls.', [
    sp(0.275, 0.355, 0.12, 'The great portrait', 'A very large family group by van Dyck spreads across the end wall.'),
    sp(0.783, 0.527, 0.09, 'The fireplace', 'A tall white chimneypiece rises up to another framed picture above.'),
    sp(0.529, 0.624, 0.07, 'A reader', 'Someone sits absorbed in a paper, hardly noticing the splendour around them.'),
], 'https://en.wikipedia.org/wiki/The_Van_Dyck_Room,_Wilton')
A('Q119717619', 'Game of Skittles', 'Well-dressed young people gather to play skittles on a garden path, with a house rising behind clipped hedges.\nPieter de Hooch painted this around 1665 to 1668. He took the elegant company of his interiors outdoors, in a tradition running from medieval gardens of love to later garden parties. He returned to the subject more than once.', [
    sp(0.582, 0.73, 0.09, 'The couple', 'A lady in yellow silk talks with a gentleman in a slouch hat.'),
    sp(0.399, 0.939, 0.06, 'The skittles', 'The wooden pins stand ready on the bare earth of the path.'),
    sp(0.719, 0.699, 0.05, 'Stone cupid', 'A little statue of the god of love hints at flirtation.'),
], 'https://en.wikipedia.org/wiki/Game_of_Skittles')
A('Q119763382', 'The Death of Romeo and Juliet', "In a dim vault, a crowd bends over two young people lying dead on the floor.\nJohn Everett Millais painted this small study around 1848, when he was about nineteen. It shows the last act of Shakespeare's play, with the lovers found in the Capulet tomb and their families arriving too late.", [
    sp(0.413, 0.783, 0.09, 'The lovers', 'Juliet lies in pale yellow across the floor, surrounded by mourners.'),
    sp(0.651, 0.465, 0.08, 'Raising an alarm', 'A kneeling figure holds something up and turns to the newcomers.'),
    sp(0.224, 0.416, 0.09, 'Green cloak', 'A tall man with red stockings stands with his back to us.'),
], 'https://en.wikipedia.org/wiki/The_Death_of_Romeo_and_Juliet')
A('Q120497813', 'Customers Conversing in a Tavern', 'Men sit drinking and talking in a high, shadowy tavern, while others gather by the bright window.\nAdriaen van Ostade painted this in 1671. It was looted under the Nazis, recovered from the salt mine at Altaussee, and after a settlement with the heirs of its Jewish former owners went to the Museum of Fine Arts in Boston.', [
    sp(0.398, 0.501, 0.1, 'The talkers', 'One drinker leans back while a standing companion bends in to speak.'),
    sp(0.349, 0.23, 0.09, 'The curtain', 'A heavy blue cloth hangs from the beams and divides the room.'),
    sp(0.743, 0.513, 0.07, 'By the window', 'Further figures sit in the daylight, busy with their own affairs.'),
], 'https://en.wikipedia.org/wiki/Customers_Conversing_in_a_Tavern')
A('Q104155887', 'Grotto Landscape with a Hermitage', 'A huge rocky arch frames a green valley and a distant church, with walkers passing through.\nJan Brueghel the Younger worked with Joos de Momper on this around 1625. An old hermit reads beside a small shrine, while well-dressed couples stroll past carrying baskets, looking more like day-trippers than pilgrims.', [
    sp(0.169, 0.867, 0.07, 'The hermit', 'He stands absorbed in his book outside a rough wooden shelter.'),
    sp(0.437, 0.831, 0.08, 'The walkers', 'Couples in fine clothes cross the floor of the cave.'),
    sp(0.864, 0.47, 0.08, 'Waterfall', 'A thin stream drops down the rocks while birds circle nearby.'),
], 'https://en.wikipedia.org/wiki/Grotto_Landscape_with_a_Hermitage')
A('Q132180701', 'Henley-on-Thames from the Wargrave Road', 'The Thames winds through patchwork fields toward a small town with a church tower.\nJan Siberechts, a Flemish painter working in England, made this view in 1698. It records river trade, farming and the layers of society, yet the town is still recognisable today.', [
    sp(0.559, 0.394, 0.06, 'Henley', 'The church tower and old wooden bridge stand out beyond the river.'),
    sp(0.188, 0.662, 0.09, 'The river lock', 'A flash lock lets boats pass where the water drops.'),
    sp(0.429, 0.782, 0.08, 'Haymaking', 'A heavily loaded cart and its team of horses climb the road.'),
], 'https://en.wikipedia.org/wiki/Henley_from_the_Wargrave_Road')
A('Q136894027', 'Helvoetsluys', 'Sailing ships ride a choppy grey sea under a sky full of pale, shifting light.\nJ. M. W. Turner showed this view of the Dutch port at the Royal Academy in 1832, where it hung beside a much brighter picture by Constable. Turner answered on varnishing day by adding a single spot of red, a floating buoy.', [
    sp(0.545, 0.554, 0.09, 'Ship of the line', 'A tall Dutch warship heads through the swell with sails partly set.'),
    sp(0.626, 0.838, 0.04, 'The buoy', "The small red shape was Turner's last-minute reply to his rival."),
    sp(0.275, 0.649, 0.08, 'Fishing boat', 'A dark hull with a tan sail leans into the wind.'),
], 'https://en.wikipedia.org/wiki/Helvoetsluys_(painting)')
A('Q137460694', 'The Waterfall', 'A woman in red sits on a rock sewing while a stream tumbles past her in a wooded glen.\nJohn Everett Millais painted this outdoors in Glen Finglas in 1853, on holiday with the critic John Ruskin and his wife Effie, the sitter. Effie later had that marriage annulled and married Millais.', [
    sp(0.854, 0.545, 0.1, 'Effie', 'Bent over her needlework, she pays no attention to the rushing water.'),
    sp(0.59, 0.617, 0.09, 'Falling stream', 'Painted in swift pale strokes, it spills between the dark, wet boulders beside her.'),
    sp(0.325, 0.718, 0.12, 'Rock study', 'Every layer and crack in the stone is painted with close attention.'),
], 'https://en.wikipedia.org/wiki/The_Waterfall_(Millais_painting)')
A('Q125959589', 'The Waterloo Banquet', 'A long white table glows in a gilded gallery, lined with old soldiers in red and black.\nWilliam Salter painted this between 1836 and 1841, showing the yearly dinner the Duke of Wellington gave to mark Waterloo. He arranged the guests in talking groups so that most face the viewer, and included a few who had since died.', [
    sp(0.608, 0.512, 0.07, 'The Duke', 'Wellington stands at the middle of the table to address the company.'),
    sp(0.539, 0.544, 0.06, 'Centrepiece', 'A silver ornament, a gift from Portugal, stretches along the table.'),
    sp(0.224, 0.474, 0.09, 'Candlelight', 'A tall candelabrum from Russia throws warm light over the diners.'),
], 'https://en.wikipedia.org/wiki/The_Waterloo_Banquet_(painting)')
A('Q17142039', 'The Officers of the St Adrian Militia Company', 'Officers in black coats and broad white ruffs crowd together on the steps of their hall.\nHendrik Gerritsz Pot painted these members of a Haarlem civic guard in 1630, as they finished three years of service. Their sashes and weapons show their ranks, and the standard bearer holds the company flag.', [
    sp(0.736, 0.427, 0.07, 'The ensign', 'With his wide hat and richly worked jacket, he holds the flag.'),
    sp(0.224, 0.48, 0.09, 'White ruffs', 'Stiff pleated collars set off a row of individual, attentive faces.'),
    sp(0.256, 0.717, 0.08, 'Sash', "A bright officer's sash hangs in heavy folds against the dark clothes."),
], 'https://en.wikipedia.org/wiki/The_Officers_of_the_St_Adrian_Militia_Company_in_1630')
A('Q124485363', 'A School', 'Five boys and a cat gather round an old schoolmistress as one of them reads aloud in the gloom.\nJohn Opie showed this at the Royal Academy in 1784, and it was soon copied as a print. Opie also painted a lighter version with the cat on the other side.', [
    sp(0.736, 0.356, 0.08, 'The teacher', 'She watches from her book with a patient, weathered face.'),
    sp(0.529, 0.585, 0.09, 'The reader', 'A red-haired boy puts a finger to his chin over his lesson.'),
    sp(0.085, 0.707, 0.06, 'The cat', 'A tabby is held close by one of the less attentive pupils.'),
], 'https://en.wikipedia.org/wiki/The_Schoolmistress_(painting)')
A('Q129485409', 'The Banquet of Jupille', 'A bishop points angrily across a feast table at a woman in white and gold, as the guests react.\nAuguste Chauvin finished this large canvas in 1861. Saint Lambert rebukes Pepin of Herstal for seating Alpaida where his lawful wife should be. Lambert was later killed by men acting for her brother.', [
    sp(0.742, 0.399, 0.08, 'Lambert', 'The bishop flings out his arm and denounces the couple.'),
    sp(0.305, 0.413, 0.08, 'Alpaida', 'Richly dressed, she holds a child close as the rebuke falls.'),
    sp(0.336, 0.143, 0.07, 'Pepin', 'The ruler rises behind the table, caught between wife and bishop.'),
], 'https://en.wikipedia.org/wiki/The_Banquet_of_Jupille')
A('Q18674639', 'The Fountain of Vaucluse', 'Castle ruins crown a towering crag above a green river, under piled clouds.\nThomas Cole painted this in 1841 after his second trip to Europe. The spring at Vaucluse in France was where the poet Petrarch made his home, and Cole narrowed the gorge to make the place feel more dramatic.', [
    sp(0.764, 0.334, 0.07, 'The ruins', 'Broken walls and towers cling to the top of the rock.'),
    sp(0.231, 0.73, 0.1, 'The stream', 'Bright green water rushes out from the foot of the cliffs.'),
    sp(0.5, 0.765, 0.07, 'Twisted tree', 'A gnarled trunk stands on the near bank and frames the view.'),
], 'https://en.wikipedia.org/wiki/The_Fountain_of_Vaucluse')
A('Q17325449', 'Neubrandenburg in the Morning Mist', 'A town with a slender spire rises from a dark plain against a blazing yellow sky.\nCaspar David Friedrich painted it around 1816. Both of his parents came from Neubrandenburg, and he returned to it often in his art. The picture stayed with a relative of the artist until 1900.', [
    sp(0.566, 0.616, 0.06, 'The spire', 'A single church tower stands out sharply against the glow.'),
    sp(0.707, 0.783, 0.07, 'Two figures', 'A pair of small silhouettes pause to look toward the town.'),
    sp(0.499, 0.397, 0.16, 'Morning glow', 'Bands of cloud turn from grey green to gold near the horizon.'),
], 'https://en.wikipedia.org/wiki/Neubrandenburg_(painting)')
A('Q17422064', 'Ruins of Eldena in the Riesengebirge', 'A ruined abbey stands on a dark plain beneath blue mountains and a streaked evening sky.\nCaspar David Friedrich painted this in the early 1830s. He moved the ruins of Eldena, near his home town on the Baltic coast, into the mountains of the Riesengebirge, joining two places that mattered to him.', [
    sp(0.508, 0.61, 0.07, 'The abbey', 'The tall empty arches stand alone against the foot of the range.'),
    sp(0.513, 0.745, 0.05, 'Travellers', 'Tiny figures make their way along the track across the heath.'),
    sp(0.641, 0.516, 0.11, 'The mountains', 'Smooth blue ridges rise and fade softly into the pale sky.'),
], 'https://en.wikipedia.org/wiki/Ruins_of_Eldena_Abbey_in_the_Riesengebirge')
A('Q18918226', 'A Youth with a Jug', 'A boy in a red cap peers with a grin into an empty earthenware tankard.\nJudith Leyster painted this small panel in the early 1630s. Such drinkers were a popular subject, and it may once have belonged to a set on the five senses. It was only given to Leyster in 1991.', [
    sp(0.531, 0.556, 0.09, 'The grin', 'He squints and smiles as if hoping more drink will appear.'),
    sp(0.623, 0.393, 0.09, 'The red cap', 'A feathered cap with a metal button sits jauntily on his head.'),
    sp(0.29, 0.867, 0.09, 'The jug', 'The big brown tankard tilts toward him, apparently quite empty.'),
], 'https://en.wikipedia.org/wiki/A_Youth_with_a_Jug')
A('Q17854669', 'Fisher Boy with Basket', 'A boy in a red cap laughs out of the picture, leaning on a big wicker basket.\nFrans Hals painted him around 1630, one of several lively pictures of fisher children against the dunes. Quick, loose strokes catch the open mouth and the shine on his face.', [
    sp(0.4, 0.344, 0.09, 'Laughter', 'His open grin shows his teeth and draws the viewer in.'),
    sp(0.526, 0.73, 0.14, 'The basket', 'Rough woven willow fills the bottom of the picture.'),
    sp(0.855, 0.428, 0.07, 'The catch', 'He holds up a pale fish high in his left hand.'),
], 'https://en.wikipedia.org/wiki/Fisher_Boy_with_Basket')
A('Q17646765', 'Portrait of a Man Holding a Skull', "A bearded man in black and a broad white ruff holds a human skull in one hand.\nFrans Hals painted this in about the 1610s. The inscription gives the sitter's age as sixty and a Latin motto about death. A portrait at Chatsworth is probably his wife's, the other half of a pair.", [
    sp(0.774, 0.689, 0.08, 'The skull', 'It reminds the viewer, and the sitter, that life ends.'),
    sp(0.377, 0.296, 0.1, 'The ruff', 'Layers of stiff white linen frame his steady, lined face.'),
    sp(0.858, 0.182, 0.05, 'The inscription', 'A small hanging banner records his age and a motto.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Man_Holding_a_Skull_(Hals;_Birmingham)')
A('Q17525914', 'Mother with a Child and a Chambermaid', 'A mother sits with a small child on her knee while a maid sweeps by the fireplace.\nPieter de Hooch painted this around 1665 to 1668. Sunlight pours through a high window onto the tiled floor, and an open door leads the eye out to a canal, a bridge and a bright house.', [
    sp(0.409, 0.688, 0.1, 'Mother and child', 'She holds the baby upright beside the round wicker cradle.'),
    sp(0.282, 0.527, 0.06, 'The open door', 'A glimpse of the street and canal opens up the room.'),
    sp(0.889, 0.65, 0.07, 'The maid', 'Broom in hand, she carries on with her work in the shadows.'),
], 'https://en.wikipedia.org/wiki/Mother_with_a_Child_and_a_Chambermaid')
A('Q3842661', 'Madonna of the Basket', 'The Virgin, Saint Elizabeth and Joseph lean over two small children in a wicker cradle.\nPeter Paul Rubens painted this around 1615. The infant Jesus reaches to touch the face of John the Baptist. French forces carried the panel away to Dijon, and it returned home to Florence in 1816.', [
    sp(0.47, 0.271, 0.1, 'Mary', 'Her downcast eyes and smooth features give her a serene grace.'),
    sp(0.484, 0.543, 0.11, 'The two boys', 'The children look closely at each other as their hands meet.'),
    sp(0.346, 0.918, 0.1, 'The cradle', 'A woven basket and a patterned cloth make a snug bed.'),
], 'https://en.wikipedia.org/wiki/Madonna_of_the_Basket_(Rubens)')
A('Q38403891', 'The Visitation', 'Two expectant women meet and clasp hands on a stair, with their husbands behind them.\nPeter Paul Rubens made this small oil sketch in the 1610s. It is linked to the wing of his great altarpiece in Antwerp Cathedral, and shows Mary arriving at the house to greet her older cousin Elizabeth.', [
    sp(0.329, 0.271, 0.14, 'Mary', 'Wearing a wide hat, she bows her head in greeting.'),
    sp(0.637, 0.334, 0.14, 'Elizabeth', 'The older woman looks up into the face of her young cousin.'),
    sp(0.39, 0.511, 0.1, 'Clasped hands', 'Their joined hands form the still centre of the meeting.'),
], 'https://en.wikipedia.org/wiki/Visitation_(Rubens)')
A('Q29654516', 'A Girl Receiving a Letter', 'A young woman sitting under an arch with a book takes a letter from a boy messenger.\nGabriel Metsu painted this small panel around 1658. Who wrote is not told, though a lover seems likely. It may be the companion to a picture of a man writing, now in Montpellier.', [
    sp(0.433, 0.543, 0.07, 'The letter', 'The folded note passes between their fingers at the centre.'),
    sp(0.729, 0.313, 0.09, 'White hood', 'Bright linen frames her attentive face and catches the light.'),
    sp(0.146, 0.501, 0.09, 'The urn', 'The flowers in the carved vase may be a hint at love.'),
], 'https://en.wikipedia.org/wiki/A_Girl_Receiving_a_Letter')
A('Q30150849', 'A Cavalier', 'A young man in a plumed hat and striped sleeves turns to look straight out of the picture.\nFrans van Mieris painted this around 1657 to 1658, and it is thought to be a self-portrait. The painter presents himself in the dashing costume of an earlier soldier, one hand resting on a ledge.', [
    sp(0.349, 0.323, 0.09, 'The gaze', 'His direct, appraising look meets the viewer over his shoulder.'),
    sp(0.194, 0.157, 0.09, 'The plume', 'A tall orange feather curls above the crown of the broad black hat.'),
    sp(0.362, 0.689, 0.11, 'Striped sleeve', "Bands of gold and black show off the painter's skill with cloth."),
], 'https://en.wikipedia.org/wiki/A_Cavalier')
A('Q28020334', 'A View of Tangier', 'A walled town lies along the shore of a calm bay under a pink evening sky.\nHendrick Danckerts painted this in 1669, probably for Charles II, who had gained Tangier through his marriage and could study its defences without going there. England gave the town up in 1684 and destroyed the works shown.', [
    sp(0.376, 0.63, 0.1, 'The walls', 'Long lines of stone fortification run all round the English settlement on the shore.'),
    sp(0.58, 0.66, 0.06, 'The harbour', 'Buildings crowd down to the water where ships could shelter.'),
    sp(0.61, 0.87, 0.08, 'Outworks', 'Paths and small forts cross the bare ground in front of the town.'),
], 'https://en.wikipedia.org/wiki/A_View_of_Tangier')
A('Q60022103', 'A Farm', 'Tall trees frame a sunny road winding down to farm buildings and a wide blue distance.\nJan Brueghel the Elder worked with the landscape painter Joos de Momper on this panel in the early seventeenth century. Riders, carts and animals fill the track with all the busy life of the countryside.', [
    sp(0.519, 0.478, 0.09, 'The farm', 'Thatched and timber buildings cluster where people come and go.'),
    sp(0.478, 0.791, 0.09, 'On the road', 'Horses and riders make their slow way up the slope of the road.'),
    sp(0.824, 0.358, 0.11, 'Tall trunks', 'Slender trees rise the height of the picture and frame the view.'),
], 'https://en.wikipedia.org/wiki/A_Farm')
A('Q47482890', 'View of Brussels', 'The whole walled city of Brussels spreads out below a heavy cloudy sky, seen from high in the air.\nJan Baptist Bonnecroy painted this around 1665 from an imagined viewpoint above Molenbeek, working from surveys and maps. Many buildings can still be picked out, among them the Town Hall and the cathedral.', [
    sp(0.462, 0.519, 0.05, 'Town Hall', 'Its slender tower rises above the roofs near the centre.'),
    sp(0.498, 0.792, 0.07, 'The ramparts', 'Walls, gates and a ring of water surround the tightly packed houses.'),
    sp(0.183, 0.154, 0.14, 'Stormy sky', 'Dark clouds roll over, with a break of light above the city.'),
], 'https://en.wikipedia.org/wiki/View_of_Brussels')
A('Q14858463', 'Adoration of the Magi Triptych', 'Three panels tell the start of the story of Jesus: the birth, the visit of the kings and the presentation in the Temple.\nHans Memling painted this triptych around 1479 to 1480. Its calm, clear spaces and careful detail are typical of the painter who became the leading artist of Bruges.', [
    sp(0.504, 0.643, 0.14, 'Mother and child', 'The Virgin holds her son as an old king kneels to greet him.'),
    sp(0.092, 0.673, 0.13, 'The Nativity', 'On the left wing Mary kneels in worship beside small angels.'),
    sp(0.932, 0.551, 0.13, 'The Temple', 'On the right the child is presented to the aged Simeon.'),
], 'https://en.wikipedia.org/wiki/Adoration_of_the_Magi_(Memling)')
A('Q61314861', 'Earthly Vanity and Divine Salvation', 'A nude woman with a mirror stands between a skeleton and a grinning devil.\nHans Memling painted these very small oak panels around 1485. They belonged to a moralising ensemble, now separated, warning the viewer that beauty and pleasure soon pass, that death follows, and that hell or salvation waits beyond.', [
    sp(0.443, 0.175, 0.14, 'The mirror', 'She holds up the glass, the old sign of vanity.'),
    sp(0.183, 0.458, 0.13, 'Death', 'A withered corpse gestures beneath a winding scroll of words.'),
    sp(0.83, 0.438, 0.14, 'The devil', 'A monstrous figure with a second face tramples the damned.'),
], 'https://en.wikipedia.org/wiki/Earthly_Vanity_and_Divine_Salvation_(Memling)')
A('Q12898661', 'Hearing', 'A woman plays the lute in an airy room crowded with instruments, clocks and birds.\nThis is one of five pictures on the senses made in Antwerp in 1617 and 1618, with the setting by Jan Brueghel the Elder and the figure by Peter Paul Rubens. The music shown honours the rulers Albert and Isabella.', [
    sp(0.607, 0.69, 0.09, 'The player', 'Venus-like, she sings to the lute while a small child listens.'),
    sp(0.183, 0.761, 0.1, 'Instruments', 'Viols, horns and keyboard instruments lie scattered all across the floor.'),
    sp(0.488, 0.237, 0.14, 'The view', 'Arches open onto a wide park and a distant palace.'),
], 'https://en.wikipedia.org/wiki/The_Five_Senses_(series)')
A('Q18353368', 'Landscape with Obelisk', 'A great gnarled tree and a tall stone obelisk stand out against a brooding sky.\nGovert Flinck painted this in 1638, and it was long taken for a Rembrandt. It hung in the Isabella Stewart Gardner Museum in Boston until thieves took it on 18 March 1990. It has not been recovered.', [
    sp(0.199, 0.619, 0.05, 'The obelisk', 'The slim stone shaft catches the light in the middle distance.'),
    sp(0.702, 0.511, 0.14, 'The old tree', 'Split and twisted, it looks battered by many storms yet still carries leaves.'),
    sp(0.203, 0.861, 0.09, 'The bridge', 'An arched crossing spans the water below the ancient marker.'),
], 'https://en.wikipedia.org/wiki/Landscape_with_Obelisk')
A('Q50820439', 'The Twins, Kate and Grace Hoare', 'Two young women in matching dark dresses stand side by side and look out calmly.\nJohn Everett Millais painted the sisters in 1876, commissioned by their parents to mark their twentieth birthday. A large dog stands close by, and riding gear suggests an outing is about to begin or has just ended.', [
    sp(0.328, 0.209, 0.08, 'First sister', 'Wearing a grey hat, she meets the viewer with a level gaze.'),
    sp(0.713, 0.219, 0.08, 'Second sister', 'Bareheaded, she is alike in face yet slightly different in mood.'),
    sp(0.114, 0.772, 0.11, 'The dog', 'A shaggy grey hound raises its head close beside the two sisters.'),
], 'https://en.wikipedia.org/wiki/The_Twins_(Millais)')
A('Q67174410', 'Boy and Rabbit', "A boy in a loose white shirt sits with his arm round a rabbit, against a cloudy sky.\nHenry Raeburn painted this in 1814. The sitter is Henry Raeburn Inglis, the son of the painter's stepdaughter. The boy feeds his pet on dandelion leaves and keeps a protective arm around it.", [
    sp(0.522, 0.261, 0.08, 'Calm eyes', 'He looks out quietly at the viewer, without any forced or posed smile.'),
    sp(0.286, 0.417, 0.08, 'The rabbit', 'His pet nestles under his hand as it nibbles the leaves.'),
    sp(0.585, 0.605, 0.1, 'Soft light', 'Broad warm strokes of paint model the folds of the shirt and breeches.'),
], 'https://en.wikipedia.org/wiki/Boy_and_Rabbit')
A('Q6630951', 'Vanessa', 'A woman in a richly flowered gown holds a letter and looks down sadly.\nJohn Everett Millais painted this in 1868. It imagines Esther Vanhomrigh, whom Jonathan Swift called Vanessa, of whom no likeness survives. By this time Millais had traded his early fine detail for bold, clearly visible brushwork.', [
    sp(0.556, 0.198, 0.08, 'Her face', 'Her lowered eyes suggest all the pain of a troubled attachment.'),
    sp(0.22, 0.689, 0.08, 'The letter', 'A sheet of paper hangs from her hand, perhaps from Swift.'),
    sp(0.582, 0.543, 0.14, 'Flowered silk', 'Thick dabs of colour build the blossoms on her dress.'),
], 'https://en.wikipedia.org/wiki/Vanessa_(Millais)')

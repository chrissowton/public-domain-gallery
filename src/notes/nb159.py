# Batch 159: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA147017', 'Branch Hill Pond, Hampstead', "Heaped clouds sweep over a rough sandy hill, with the heath falling away to a distant plain.\nJohn Constable rented a summer house at Hampstead and studied its skies with an amateur weather-watcher's care. He believed that faithfully recording the changing light and clouds would convey the vitality of the English countryside.", [
    sp(0.661, 0.855, 0.1, 'Cart and horses', 'A cart with its pale horses waits at the foot of the bank.'),
    sp(0.305, 0.732, 0.08, 'The pond', 'A small pool catches the light in the hollow below the hill.'),
    sp(0.834, 0.175, 0.17, 'Storm clouds', 'Towering white and grey clouds take up much of the canvas.'),
], ['Cleveland Museum of Art: Branch Hill Pond, Hampstead', 'https://clevelandart.org/art/1972.48'])
A('CMA150083', 'Seaside (July: Specimen of a Portrait)', "A woman in a frilled white dress leans back on a flowered couch, with the beach glimpsed behind her.\nJames Tissot's model was Kathleen Newton, his companion in London. Rather than telling a clear story, the picture conjures the drowsy mood of a summer afternoon, with light filtering through the striped awning.", [
    sp(0.355, 0.309, 0.11, 'Languid pose', 'She rests her head on one hand and gazes out half-absently.'),
    sp(0.065, 0.255, 0.06, 'Beach view', 'Tiny figures on the sand appear through the window at the left.'),
    sp(0.602, 0.814, 0.14, 'Ruffles', 'Tier upon tier of pleated white frills is trimmed with yellow ribbon.'),
], ['Cleveland Museum of Art: Seaside (July: Specimen of a Portrait)', 'https://clevelandart.org/art/1980.288'])
A('CMA125234', 'Low Tide at Pourville, near Dieppe', 'Sunlight shimmers on shallow water below a pale chalk cliff on the Normandy coast.\nClaude Monet stayed in the fishing village of Pourville in 1882, lodging so close to the beach that the waves broke at the foot of the house. Short level strokes of blue, green and gold capture the stillness of the ebb tide.', [
    sp(0.61, 0.455, 0.12, 'Chalk cliff', 'The sunlit headland rises steeply at the right of the bay.'),
    sp(0.58, 0.703, 0.13, 'Reflections', 'Broken touches of pale paint mirror the cliff in the water.'),
    sp(0.59, 0.56, 0.06, 'Figures on the sand', 'A few dark dots suggest people out on the exposed beach.'),
], ['Cleveland Museum of Art: Low Tide at Pourville, near Dieppe', 'https://clevelandart.org/art/1947.196'])
A('CMA147020', 'Samson', "The biblical strongman sits wearily, his chin on his hand and a red cloak over his shoulder.\nValentin de Boulogne, a Frenchman in Rome who followed Caravaggio, painted this for the Barberini family, whose bees form the clasp on Samson's armour. The lion's pelt and a jawbone recall his feats of strength.", [
    sp(0.43, 0.17, 0.11, 'Brooding face', "His steady, melancholy gaze is very unlike a triumphant hero's."),
    sp(0.248, 0.547, 0.1, 'Jawbone', 'The bone recalls the weapon with which he struck down the Philistines.'),
    sp(0.716, 0.417, 0.13, 'Red cloak', 'A great fold of crimson cloth blazes against the dark ground.'),
], ['Cleveland Museum of Art: Samson', 'https://clevelandart.org/art/1972.50'])
A('CMA115405', 'The Pigeon Tower at Bellevue', 'A round pale tower and farm buildings stand among dark trees under a clear blue sky.\nPaul Cezanne built the view in three level bands: blue sky, green trees and pale walls, and the iron-rich orange earth of Provence. Everything is pared down to firm, simple shapes made of small patches of colour.', [
    sp(0.417, 0.38, 0.11, 'Pigeon tower', 'The rounded tower with its tiled cap is the centre of the view.'),
    sp(0.789, 0.405, 0.09, 'Cypress', 'A slim dark tree rises sharply beside the farm buildings.'),
    sp(0.305, 0.855, 0.14, 'Orange earth', 'Broad warm strokes give the foreground the colour of Provençal soil.'),
], ['Cleveland Museum of Art: The Pigeon Tower at Bellevue', 'https://clevelandart.org/art/1936.19'])
A('CMA167142', 'Portrait of a Man', "A man in a dark suit sits in a red armchair, gazing in profile out of a tall window.\nThe sitter was Albert Courtier, a friend of Gustave Caillebotte, shown in the painter's Paris apartment on the boulevard Haussmann. His unguarded, thoughtful pose suggests an easy closeness between the two men.", [
    sp(0.61, 0.292, 0.11, 'Profile', 'He looks away from us, absorbed in the view or his thoughts.'),
    sp(0.125, 0.397, 0.12, 'Balcony railing', 'Curling ironwork and green leaves show beyond the lace curtain.'),
    sp(0.905, 0.397, 0.09, 'Red armchair', 'The plush chair adds a strong note of colour behind him.'),
], ['Cleveland Museum of Art: Portrait of a Man', 'https://clevelandart.org/art/2009.157'])
A('CMA141641', 'Memento Mori, "To This Favour"', 'A skull rests on old books beside an hourglass and a burnt-out candle.\nWilliam Harnett revived the traditional reminder of death with startling realism. The words written inside a tattered book cover come from the graveyard scene of Hamlet, where the prince contemplates a skull and thinks on where all beauty ends.', [
    sp(0.647, 0.396, 0.11, 'Skull', 'The grinning skull sits squarely on a thick red volume.'),
    sp(0.325, 0.806, 0.11, 'Quotation', "Handwritten lines from Shakespeare's play hang over the table's edge."),
    sp(0.301, 0.383, 0.08, 'Hourglass', 'Its sand has run through, marking that time is spent.'),
], ['Cleveland Museum of Art: Memento Mori, "To This Favour"', 'https://clevelandart.org/art/1965.235'])
A('CMA130391', 'Spring Flowers', 'Peonies, lilacs, hydrangeas and geraniums tumble forward out of the darkness.\nClaude Monet painted this at the start of his career, years before Impressionism had even been given a name. The precise, fresh handling already shows his interest in fleeting effects, as light catches petals at the very height of their bloom.', [
    sp(0.644, 0.877, 0.12, 'Peonies', 'Large white blooms spill out of the basket at the lower right.'),
    sp(0.301, 0.188, 0.11, 'Geraniums', 'Small red heads rise at the back above the other flowers.'),
    sp(0.548, 0.48, 0.1, 'Hydrangea', 'A rounded cluster of pale pink blossom catches the light.'),
], ['Cleveland Museum of Art: Spring Flowers', 'https://clevelandart.org/art/1953.155'])
A('CMA141168', 'Panoramic View of the Alps, Les Dents du Midi', 'Snow-streaked peaks rise beyond a dark lake, with goats resting on a rocky meadow in front.\nGustave Courbet painted this in exile in Switzerland, where he fled after the Paris Commune. It was meant for the 1878 Universal Exposition, and he was still working on it when he died in December 1877.', [
    sp(0.62, 0.385, 0.12, 'Peaks', 'Rugged summits patched with snow are built up in thick paint.'),
    sp(0.203, 0.812, 0.1, 'Goats and herder', 'A figure rests among the animals on the foreground slope.'),
    sp(0.732, 0.145, 0.14, 'Cloud-filled sky', 'White clouds dabbed on with vigour crowd around the mountain tops.'),
], ['Cleveland Museum of Art: Panoramic View of the Alps, Les Dents du Midi', 'https://clevelandart.org/art/1964.420'])
A('CMA160885', 'Portrait of Tieleman Roosterman', "A man in black with a broad white collar stands with a hand on his hip and a confident look.\nTieleman Roosterman was a rich Haarlem merchant of linen and silk, aged thirty-six. Frans Hals conveys his vitality with bold, visible brushwork, while the costume's braid and rosettes show wealth of a restrained kind.", [
    sp(0.493, 0.129, 0.09, 'Ruddy face', 'His lively eyes and upturned moustache give him a self-assured air.'),
    sp(0.505, 0.309, 0.11, 'White collar', 'The broad pleated linen is a showpiece for a cloth merchant.'),
    sp(0.603, 0.532, 0.08, 'Gloved hand', 'A pale glove stands out against the dense black clothing.'),
], ['Cleveland Museum of Art: Portrait of Tieleman Roosterman', 'https://clevelandart.org/art/1999.173'])
A('CMA149410', 'In the Waves', 'A red-haired figure, seen from behind, plunges into a swirling green sea.\nPaul Gauguin painted this at Pont-Aven in Brittany. The bold flat outlines and invented colour may suggest a modern woman casting off civilisation and giving herself up to instinct, a theme that would soon draw him to Tahiti.', [
    sp(0.327, 0.094, 0.11, 'Red hair', 'A flat blaze of orange sets off the deep green water.'),
    sp(0.71, 0.417, 0.12, 'Wave crests', 'Foam curls in stylised white shapes like feathers across the sea.'),
    sp(0.085, 0.094, 0.08, 'Raised hand', 'An open hand reaches up at the upper left corner.'),
], ['Cleveland Museum of Art: In the Waves', 'https://clevelandart.org/art/1978.63'])
A('CMA135512', 'Study for "Bathers at Asnières"', 'A man in a dark hat sits on a grassy bank beside the Seine, with a bridge and factories beyond.\nGeorges Seurat made many small oil sketches for his great canvas of men bathing near an industrial suburb of Paris. He took bright colour from the Impressionists but gave the forms firmer, simpler shapes.', [
    sp(0.712, 0.516, 0.13, 'Seated man', 'His rounded back and hat form a simple, solid silhouette.'),
    sp(0.366, 0.323, 0.09, 'Railway bridge', 'The arches of a bridge span the river in the distance.'),
    sp(0.142, 0.613, 0.12, 'Riverbank', 'Criss-crossed dabs of pale and dark green describe the sloping grass of the bank.'),
], ['Cleveland Museum of Art: Study for "Bathers at Asnières"', 'https://clevelandart.org/art/1958.51'])
A('CMA139816', 'Wooded and Hilly Landscape', 'Dunes and dark trees crowd around a pool beneath a great sky of moving clouds.\nJacob van Ruisdael was famous for brooding woodland views in which nature dwarfs the people in it. Here a few tiny figures make their way along a worn track, while a fallen trunk lies bleached in the water.', [
    sp(0.525, 0.817, 0.07, 'Walkers', 'A small figure crosses the path, easy to miss among the trees.'),
    sp(0.732, 0.845, 0.1, 'Fallen trunk', 'A pale dead log lies across the pool in the foreground.'),
    sp(0.712, 0.444, 0.11, 'Oaks', 'Twisted, leafy trees stand silhouetted against the bright part of the sky.'),
], ['Cleveland Museum of Art: Wooded and Hilly Landscape', 'https://clevelandart.org/art/1963.575'])
A('CMA143803', 'Samson and Delilah', "By the light of a single candle, a woman cuts the hair of a man sleeping in her lap.\nSamson's strength lay in his uncut hair, and the Philistines paid Delilah to learn his secret. Gerrit van Honthorst, who had absorbed Caravaggio's lessons in Rome, packs three figures close and lets one flame create the suspense.", [
    sp(0.418, 0.574, 0.09, 'Candle', 'The hidden flame lights all three faces from within the group.'),
    sp(0.519, 0.48, 0.09, 'Scissors at work', "Delilah's careful fingers lift a lock of hair to cut it."),
    sp(0.202, 0.344, 0.09, 'Hushing gesture', 'An old woman raises a finger to her lips for silence.'),
], ['Cleveland Museum of Art: Samson and Delilah', 'https://clevelandart.org/art/1968.23'])
A('CMA143602', 'Low Waterfall in a Wooded Landscape', 'A silvery dead beech leans over a rushing stream, leading the eye to sunlit fields.\nFor Jacob van Ruisdael, fallen trees, falling water and ruined buildings spoke of the passage of time. A broken tower among the trees turns gold in the sun, while travellers and a dog follow a sandy path.', [
    sp(0.407, 0.572, 0.11, 'Dead beech', 'The great pale trunk cuts diagonally across the middle of the picture.'),
    sp(0.305, 0.796, 0.1, 'Waterfall', 'White water tumbles over the rocks in the left foreground.'),
    sp(0.681, 0.539, 0.07, 'Ruin', 'The remains of a building glow among the trees at right.'),
], ['Cleveland Museum of Art: Low Waterfall in a Wooded Landscape', 'https://clevelandart.org/art/1967.63'])
A('CMA130392', 'The Return of the Holy Family to Nazareth', "Mary, Joseph and the child Jesus cross a river in a boat as angels appear overhead.\nNicolas Poussin shows the less common subject of the family's return from Egypt, as the child's age suggests. Jesus reaches up towards a cross carried by angels, a sign of what is to come.", [
    sp(0.496, 0.125, 0.11, 'Angels with the cross', 'A swirl of cloud and wings brings the vision above the travellers.'),
    sp(0.298, 0.772, 0.09, 'Christ Child', 'The boy stretches both arms upward, drawn to the sight.'),
    sp(0.709, 0.783, 0.1, 'Boatman', 'A man in red leans on his pole to push off.'),
], ['Cleveland Museum of Art: The Return of the Holy Family to Nazareth', 'https://clevelandart.org/art/1953.156'])
A('CMA130163', 'Young Woman with a Turban', 'A young woman in a white head wrap turns her eyes upward with a troubled look.\nThis is a study of an expressive head, a standard exercise for French painters training to depict history and religion, where faces had to convey feeling. Jacques-Louis David made it around 1780, early in his career.', [
    sp(0.636, 0.344, 0.13, 'Upturned eyes', 'Her raised, moist eyes suggest that she is pleading or grieving.'),
    sp(0.304, 0.209, 0.14, 'Turban', 'Thick folds of white cloth are modelled with crisp light and shadow.'),
    sp(0.349, 0.772, 0.14, 'Grey dress', 'Plain, loose clothing keeps all the attention on the face.'),
], ['Cleveland Museum of Art: Young Woman with a Turban', 'https://clevelandart.org/art/1952.542'])
A('CMA127572', 'The Annunciation', 'The angel Gabriel leans towards Mary as the dove of the Holy Spirit blazes above.\nPaolo Veronese, known for huge pageant scenes, here presses the figures close together for a startling intimacy. Tradition held that Mary was reading the prophets when the angel came with the news that she would bear a son.', [
    sp(0.287, 0.153, 0.1, 'Gabriel', 'The winged angel holds white lilies and points firmly up towards heaven.'),
    sp(0.751, 0.104, 0.11, 'Dove', 'A burst of light surrounds the bird that stands for the Spirit.'),
    sp(0.737, 0.449, 0.11, 'Mary', 'Head bowed and hand to her breast, she receives the message.'),
], ['Cleveland Museum of Art: The Annunciation', 'https://clevelandart.org/art/1950.251'])
A('CMA147607', 'Still Life with Herrings', 'Two herrings hang above a jug, a glass of water, a copper pan and a few cherries on a stone shelf.\nJean-Siméon Chardin turned humble kitchen things into feats of observation. Thin glazes and thick dragged paint, worked in private, give each surface its own weight and texture within the quiet air of the niche.', [
    sp(0.443, 0.23, 0.11, 'Herrings', 'The silvery fish hang by their heads from a straw tie.'),
    sp(0.41, 0.745, 0.07, 'Glass of water', 'A few deft highlights are enough to make the clear glass and water visible.'),
    sp(0.16, 0.616, 0.1, 'Jug', 'A pale stoneware jug with blue decoration stands at the left.'),
], ['Cleveland Museum of Art: Still Life with Herrings', 'https://clevelandart.org/art/1974.1'])
A('CMA150140', 'Still Life with Sweets', 'Blocks of nut sweets, a glass vessel, a dark bottle and a wooden box stand on a stone ledge.\nJuan van der Hamen arranged these turrones, made of honey and nuts, to play shapes, textures and colours against one another. Sharp light and a black background give each object an almost solemn presence.', [
    sp(0.142, 0.514, 0.13, 'Turrón', 'A stack of honey and nut confections sits on a metal stand.'),
    sp(0.553, 0.257, 0.1, 'Venetian glass', 'An elaborate stemmed vessel of fine glass holds a glowing reddish liquid.'),
    sp(0.254, 0.83, 0.07, 'Walnuts', 'Cracked and whole nuts are scattered along the front of the ledge.'),
], ['Cleveland Museum of Art: Still Life with Sweets', 'https://clevelandart.org/art/1980.6'])
A('CMA125895', 'Portrait of a Woman, probably Aeltje Pater', 'A woman in a huge white ruff and lace cap holds her hands quietly before her.\nThe sitter is thought to be Aeltje Pater, wife of a Haarlem brewer. Frans Hals experimented here with painting wet into wet, blending strokes at her hairline, and used bold jagged touches for the dress and lace.', [
    sp(0.514, 0.271, 0.09, 'Face', 'Rosy cheeks and a direct look give her a warm presence.'),
    sp(0.541, 0.417, 0.15, 'Ruff', 'The wide millstone collar of starched white linen dominates the whole composition.'),
    sp(0.311, 0.835, 0.11, 'Hands and rings', 'Gold bracelets, rings and lace cuffs signal her comfortable means.'),
], ['Cleveland Museum of Art: Portrait of a Woman, probably Aeltje Pater', 'https://clevelandart.org/art/1948.137'])
A('CMA147520', 'Card Rack with a Jack of Hearts', 'Envelopes, cards and scraps are tucked into tape tacked on a dark wooden door.\nJohn Peto painted card racks, the bulletin boards of the day, so deceptively that the items seem ready to be pulled out. The frayed edges and torn corners give the collection a mood of memory and loss.', [
    sp(0.59, 0.24, 0.08, 'Jack of hearts', 'The playing card peeps from behind the envelopes at the top.'),
    sp(0.427, 0.678, 0.09, 'Lincoln portrait', 'A small photograph of the president is slipped under the tape.'),
    sp(0.115, 0.877, 0.11, 'Torn paper', 'A ragged scrap with large printed letters seems to stick out.'),
], ['Cleveland Museum of Art: Card Rack with a Jack of Hearts', 'https://clevelandart.org/art/1973.30'])
A('CMA155626', 'The Lock at Pontoise', 'Water spills over a weir beside a row of houses and tall poplars under a clouded sky.\nCamille Pissarro lived at Pontoise, north-west of Paris, and painted its river outdoors. Quick, broken strokes of clear colour catch the rush of water and the shifting weather, part of the new manner he helped to create.', [
    sp(0.742, 0.32, 0.11, 'Poplars', 'Two tall dark trees rise at the right of the lock.'),
    sp(0.712, 0.88, 0.09, 'Weir', 'Foaming water pours past the stone wall of the lock.'),
    sp(0.407, 0.624, 0.09, 'Village', 'Red roofs and pale walls of houses line the far bank of the river.'),
], ['Cleveland Museum of Art: The Lock at Pontoise', 'https://clevelandart.org/art/1990.7'])
A('CMA140161', "A Woman's Work", 'A woman standing on a fire escape pegs out washing among the brick walls of New York tenements.\nJohn Sloan, who began as a newspaper illustrator, watched this from a rear window of his own apartment. He took the everyday labour of working people as a subject worth painting with warmth.', [
    sp(0.631, 0.522, 0.11, 'Laundress', 'She reaches up to the line from her narrow iron perch.'),
    sp(0.335, 0.49, 0.16, 'Washing', 'White shirts and sheets sway across the narrow courtyard in the bright sunlight.'),
    sp(0.458, 0.303, 0.07, 'Window', 'A potted plant sits in a window high on the facing wall.'),
], ["Cleveland Museum of Art: A Woman's Work", 'https://clevelandart.org/art/1964.160'])
A('CMA135875', 'Portrait of King Charles II of England', "A young man in black armour holds a commander's baton, with a fleet on the sea behind him.\nCharles II commissioned this from Philippe de Champaigne in France, after fleeing England during the civil war. He gestures towards the cliffs of Dover and his waiting ships, declaring his intention to return, which he did in 1660.", [
    sp(0.586, 0.209, 0.09, 'The exiled king', 'Long dark curls frame a face turned calmly towards the viewer.'),
    sp(0.166, 0.877, 0.11, 'Fleet', 'Ships and pale cliffs in the distance stand for the lost kingdom.'),
    sp(0.249, 0.72, 0.09, 'Baton', 'The short staff of command in his hand asserts his right to lead.'),
], ['Cleveland Museum of Art: Portrait of King Charles II of England', 'https://clevelandart.org/art/1959.38'])
A('CMA359246', 'Feige Waterfall, Lysterfjord, Norway', "A thin white torrent drops from a cliff into a rocky valley under heavy clouds.\nJohan Christian Dahl, the leading Norwegian painter of his day, showed one of his homeland's great natural sights at a time when Norwegians were seeking a distinct national identity. Goats and a herder give the wild place its scale.", [
    sp(0.248, 0.365, 0.11, 'The fall', 'The white ribbon of water plunges from high on the left.'),
    sp(0.533, 0.66, 0.09, 'Goats', 'A small flock picks its way among the mossy boulders.'),
    sp(0.569, 0.169, 0.15, 'Brooding sky', 'Dark violet clouds hang over the mountains at the head of the valley.'),
], ['Cleveland Museum of Art: Feige Waterfall, Lysterfjord, Norway', 'https://clevelandart.org/art/2019.76'])
A('CMA141166', 'Herengracht, Amsterdam', "Trees and houses line a broad Amsterdam canal crossed by a stone bridge.\nThis is described as the first view of the city to give a canal pride of place. Jan Wijnants records the Herengracht, one of Amsterdam's grandest waterways, with a care for topography that shows the district still being built up.", [
    sp(0.783, 0.758, 0.1, 'Bridge', 'A many-arched stone bridge spans the dark water at the right.'),
    sp(0.722, 0.865, 0.06, 'Swans', 'Two white birds glide on the still canal water in the foreground.'),
    sp(0.264, 0.832, 0.11, 'Moored barge', 'A long flat boat lies against the quay at left.'),
], ['Cleveland Museum of Art: Herengracht, Amsterdam', 'https://clevelandart.org/art/1964.419'])
A('CMA153724', 'Gooseberries on a Table', 'A single branch of gooseberries lies on a stone ledge, lit against darkness.\nAdriaen Coorte worked in Middelburg and specialised in very small, quiet and intense still lifes. Gooseberries were a modest local pleasure, but strong light turns each translucent fruit and leaf into something grand and worth close study.', [
    sp(0.422, 0.559, 0.13, 'Ripe berries', 'Light seems to pass right through the thin striped red skins of the fruit.'),
    sp(0.517, 0.292, 0.12, 'Leaves', 'Crinkled leaves fan out on the upright stem above the fruit.'),
    sp(0.245, 0.814, 0.09, 'Signature stone', "The painter's name appears carved into the front of the ledge."),
], ['Cleveland Museum of Art: Gooseberries on a Table', 'https://clevelandart.org/art/1987.32'])
A('CMA135310', 'Two Poplars in the Alpilles near Saint-Rémy', 'Two golden poplars flame upward before blue hills and a sky alive with brushstrokes.\nVincent van Gogh painted this in the autumn of 1889, while a patient at the asylum near Saint-Rémy. Once allowed to work outdoors again, he loaded the canvas with charged strokes of intense colour that carry his feeling for the place.', [
    sp(0.46, 0.25, 0.11, 'Poplars', 'Tall trunks twist upward in curls of yellow and green.'),
    sp(0.251, 0.094, 0.11, 'Restless sky', 'Short streaks of blue and white rush across the top.'),
    sp(0.251, 0.866, 0.09, 'Rocks', 'Angular blue and white blocks lie along the slope below.'),
], ['Cleveland Museum of Art: Two Poplars in the Alpilles near Saint-Rémy', 'https://clevelandart.org/art/1958.32'])
A('CMA106088', 'Early Morning After a Storm at Sea', 'A great wave rears and breaks on a rocky shore beneath a silvery dawn sky.\nWinslow Homer spent his last decades painting the Atlantic surf at Prouts Neck in Maine. He waited patiently for the right conditions to finish this canvas, and called it the best picture of the sea he had painted.', [
    sp(0.407, 0.472, 0.13, 'Breaking wave', 'Spray flies up as the green-grey wall of water curls over.'),
    sp(0.386, 0.303, 0.09, 'Dawn light', 'A band of cold brightness gleams along the far horizon below the clouds.'),
    sp(0.142, 0.876, 0.11, 'Dark ledges', 'Black rocks in the foreground take the force of the sea.'),
], ['Cleveland Museum of Art: Early Morning After a Storm at Sea', 'https://clevelandart.org/art/1924.195'])
A('CMA444535', 'Portrait of Renoir', 'A young man with dark hair and a blue cravat sits sideways and looks straight out.\nFrédéric Bazille painted his friend Pierre-Auguste Renoir when the two shared a studio with Claude Monet. Bazille helped to shape early Impressionism, but he was tragically killed at only twenty-eight in the Franco-Prussian War.', [
    sp(0.436, 0.334, 0.13, 'Direct look', 'His alert dark eyes meet the viewer with a steady gaze.'),
    sp(0.636, 0.657, 0.09, 'Blue cravat', 'A loose bow of bright blue silk enlivens the dark grey jacket.'),
    sp(0.125, 0.313, 0.12, 'Red chair back', "A chair back in warm, roughly brushed red sets off the young man's head."),
], ['Cleveland Museum of Art: Portrait of Renoir', 'https://clevelandart.org/art/2021.134'])
A('CMA170741', 'Cordelia Parting from her Sisters', 'A young queen in white turns to look back at her sisters as a crowned king leads her away.\nFord Madox Brown sketched this moment from King Lear for a project never carried out. Cordelia, disowned by her father, leaves with the King of France, and the crowded, vivid scene sets the sisters apart.', [
    sp(0.68, 0.31, 0.12, 'Cordelia', 'In pale robes, she holds back and turns her head.'),
    sp(0.122, 0.308, 0.1, 'A sister in red', 'A scarlet cloak trails across the floor at the left.'),
    sp(0.78, 0.14, 0.09, 'King of France', 'His gold crown marks the husband who takes her without dowry.'),
], ['Cleveland Museum of Art: Cordelia Parting from her Sisters', 'https://clevelandart.org/art/2013.261'])
A('CMA145960', 'Terminus, the Device of Erasmus', 'A stone bust with living features and a golden disc rises from the ground within a painted circle.\nHolbein gives the Roman god of boundaries the face of the scholar Erasmus. Terminus refused to move even for Jupiter, and Erasmus took him as his personal emblem, with the motto that he yielded to no one.', [
    sp(0.503, 0.25, 0.12, 'Face of Erasmus', "The god's stern profile carries the features of the humanist."),
    sp(0.39, 0.209, 0.09, 'Golden disc', 'A flat halo of gold sets the head apart from the sky.'),
    sp(0.185, 0.428, 0.09, 'Latin motto', 'Lettering across the background declares that the figure gives way to none.'),
], ['Cleveland Museum of Art: Terminus, the Device of Erasmus', 'https://clevelandart.org/art/1971.166'])
A('CMA128391', 'Portrait of a Family Playing Music', 'A family in silk make music in a grand hall with a marble floor and a carved cabinet.\nPieter de Hooch records their wealth in the Turkish carpet on the table and the Asian porcelain and lacquer on the chest. Music at home suggested harmony within the household, as well as refinement.', [
    sp(0.366, 0.723, 0.11, 'Seated woman', 'Her red jacket and satin skirt form the centre of the group.'),
    sp(0.464, 0.518, 0.1, 'Violinist', 'A standing man in black draws his bow behind the table.'),
    sp(0.651, 0.627, 0.09, 'Doorway', 'A view through the passage shows children and a further room.'),
], ['Cleveland Museum of Art: Portrait of a Family Playing Music', 'https://clevelandart.org/art/1951.355'])
A('CMA144756', 'Madame Lerolle', 'A woman in white stands quietly beside a table with a glass of roses.\nHenri Fantin-Latour, who was as well known for flower pieces as for portraits, combines both here. His sitter, Madeleine Lerolle, was the wife of the painter Henry Lerolle, and the roses lift an otherwise restrained range of colour.', [
    sp(0.55, 0.18, 0.11, 'Calm face', 'She looks out with a composed and slightly reserved expression.'),
    sp(0.198, 0.73, 0.12, 'Roses', 'Pink and white blooms stand and lie on the table.'),
    sp(0.452, 0.522, 0.1, 'Held flower', 'She holds a small bloom against the front of her dress.'),
], ['Cleveland Museum of Art: Madame Lerolle', 'https://clevelandart.org/art/1969.54'])
A('CMA140152', 'Esther, Ahasuerus, and Haman', 'At a banquet table the Persian king rises in anger while his minister recoils.\nEsther has revealed that she is Jewish and that Haman plotted to destroy her people. Jan Steen stages the turning point like a scene from the theatre, with the queen composed, the ruler furious and Haman suddenly aware that he is lost.', [
    sp(0.305, 0.445, 0.1, 'Esther', 'The queen sits in yellow and blue, a hand to her breast.'),
    sp(0.488, 0.283, 0.1, 'The king', 'His raised arm and fierce look turn on the guilty man.'),
    sp(0.783, 0.539, 0.11, 'Haman', 'Slumped and clutching his head, the minister sees his fall.'),
], ['Cleveland Museum of Art: Esther, Ahasuerus, and Haman', 'https://clevelandart.org/art/1964.153'])
A('CMA135840', 'View of Emmerich', 'Church towers and roofs of a town rise across a calm, wide river under a huge cloudy sky.\nJan van Goyen often travelled the Rhine with a sketchbook and drew the German town of Emmerich there. With swift strokes and a few greys, browns and blues he conveys damp air, space and reflected light.', [
    sp(0.275, 0.648, 0.09, 'Great church', 'The bulk of a church stands tallest on the left of the town.'),
    sp(0.565, 0.618, 0.08, 'Slender spire', 'A tall pointed steeple pierces the pale sky to the right of the church.'),
    sp(0.498, 0.889, 0.1, 'Ferry', 'A crowded flat boat carries people and animals across the water.'),
], ['Cleveland Museum of Art: View of Emmerich', 'https://clevelandart.org/art/1959.351'])
A('CMA543981', 'The Dutton Family', 'A family plays cards and talks in an elegant blue drawing room hung with paintings.\nJohann Zoffany painted this conversation piece, an informal kind of family portrait popular in England. The parents wear black and their grown children paler colours of lesser mourning, for a recent death in the family.', [
    sp(0.224, 0.613, 0.1, 'Card players', 'The daughter and her father confer closely across the green card table.'),
    sp(0.692, 0.562, 0.11, 'Mother and son', 'The son studies his hand of cards while his mother holds a book beside him.'),
    sp(0.923, 0.6, 0.09, 'Fireplace', 'A lively fire burns in the grate beneath a carved white marble mantel.'),
], ['Cleveland Museum of Art: The Dutton Family', 'https://clevelandart.org/art/2023.122'])
A('CMA129386', 'Christ on the Cross', 'A pale, elongated Christ hangs against a storm-torn sky above a dim landscape.\nEl Greco trained as an icon painter on Crete, worked in Venice and Rome, and settled in Toledo. The stretched proportions and flickering light owe something to Tintoretto, while the intensity suits the devotional mood of Counter-Reformation Spain.', [
    sp(0.523, 0.157, 0.1, 'Upward gaze', 'Christ lifts his eyes towards heaven beneath the crown of thorns.'),
    sp(0.515, 0.046, 0.07, 'Inscription', 'A board above his head names him in three languages.'),
    sp(0.216, 0.897, 0.11, 'Dim landscape', 'A shadowy glimpse of land lies far below the cross.'),
], ['Cleveland Museum of Art: Christ on the Cross', 'https://clevelandart.org/art/1952.222'])
A('CMA149074', 'Saint Jerome', 'An old man rests his head on his hand and points to a skull beside an open book.\nHendrick ter Brugghen shows the scholar saint who translated the Bible into Latin, brooding on death. The figure was long taken for the weeping philosopher Heraclitus, but the book and skull point to Jerome.', [
    sp(0.504, 0.397, 0.11, 'Weary head', 'Closed eyes and wrinkled skin convey age and deep thought.'),
    sp(0.272, 0.72, 0.1, 'Skull', 'His pointing finger draws attention to the brown skull, a reminder of mortality.'),
    sp(0.31, 0.824, 0.11, 'Open book', 'The worn, curling pages of a large book lie spread across the table.'),
], ['Cleveland Museum of Art: Saint Jerome', 'https://clevelandart.org/art/1977.2'])
A('CMA136207', 'Flowers in a Glass', 'Tulips, roses, an iris and other blooms fill a knobbed green glass on a stone ledge.\nAmbrosius Bosschaert was among the first painters to specialise in flowers. Many of these were then costly rarities that bloomed in different seasons, and snails, butterflies and other small creatures add life to the arrangement.', [
    sp(0.362, 0.125, 0.11, 'Tulips', 'Flamed petals, prized by collectors, crown the top of the bouquet.'),
    sp(0.449, 0.897, 0.06, 'Snail', 'A tiny striped shell rests on the ledge below the glass.'),
    sp(0.711, 0.887, 0.09, 'Fallen anemone', 'A single red flower with a dark centre lies loose at the front right.'),
], ['Cleveland Museum of Art: Flowers in a Glass', 'https://clevelandart.org/art/1960.108'])
A('CMA143772', 'Trees on a Rocky Hillside', 'Slender trees cling to a jutting ledge of layered rock among thick undergrowth.\nAsher Durand was one of the first American painters to take his canvas outdoors rather than compose only in the studio. This study of an ordinary corner of the woods is small in scale, close in view and unusually cropped.', [
    sp(0.692, 0.297, 0.14, 'Overhanging ledge', 'A broad shelf of layered grey rock projects boldly out from the hillside.'),
    sp(0.559, 0.594, 0.1, 'Leaning trunk', 'A reddish, broken tree twists up from among the stones.'),
    sp(0.142, 0.356, 0.14, 'Woodland', 'Thin pale trunks and fine sprays of foliage crowd the left side of the study.'),
], ['Cleveland Museum of Art: Trees on a Rocky Hillside', 'https://clevelandart.org/art/1968.21'])
A('CMA173180', 'The Monastery of San Pedro', 'A monastery on a cliff glows in evening light above a shadowed mountain path.\nFrederic Edwin Church probably drew on his memories of the Ecuadorean Andes from travels long before. The scene reads as an allegory: a lone traveller follows a rough road through darkness towards the shining refuge above.', [
    sp(0.58, 0.269, 0.1, 'Monastery', 'Towers catch the last sun at the top of the crag.'),
    sp(0.199, 0.823, 0.07, 'Lone figure', 'A tiny dark walker makes their way alone along the rough winding track.'),
    sp(0.407, 0.222, 0.11, 'Snow peaks', 'Far mountain summits are suffused with warm golden light from the setting sun.'),
], ['Cleveland Museum of Art: The Monastery of San Pedro', 'https://clevelandart.org/art/1915.684'])
A('CMA311773', 'Violin Player with a Wine Glass', "A grinning musician in a feathered cap raises a glass of wine while holding his violin.\nDirck van Baburen was among the first to bring Caravaggio's manner to Utrecht. Placing the half-length figure close to us, with a slipping striped shirt and a bold stare, he creates a sense of rowdy, spontaneous life.", [
    sp(0.4, 0.43, 0.13, 'Broken grin', 'His cheeky smile and frank gaze invite us to join in.'),
    sp(0.224, 0.605, 0.09, 'Wine glass', 'A green glass with a knobbed stem is held aloft.'),
    sp(0.497, 0.71, 0.13, 'Violin', 'The pale wooden instrument is tilted towards us across the front of the picture.'),
], ['Cleveland Museum of Art: Violin Player with a Wine Glass', 'https://clevelandart.org/art/2018.25'])
A('CMA136509', 'Silver Wine Jug, Ham, and Fruit', 'A tall silver jug, a ham, fruit and porcelain are piled on a dark velvet cloth.\nAbraham van Beyeren painted opulent still lifes on a large scale, to be seen from a little distance. Up close the silver dissolves into rough strokes; step back and it becomes a solid vessel full of reflections.', [
    sp(0.321, 0.386, 0.12, 'Silver jug', 'Loose dabs of light paint build up the gleaming curved surface of the jug.'),
    sp(0.727, 0.459, 0.1, 'Ham', 'The cut joint sits on a platter behind the porcelain.'),
    sp(0.764, 0.595, 0.09, 'Porcelain bowl', 'A blue and white Chinese porcelain dish holds a bright orange and other fruit.'),
], ['Cleveland Museum of Art: Silver Wine Jug, Ham, and Fruit', 'https://clevelandart.org/art/1960.80'])
A('CMA142298', 'Antiochus and Stratonice', "A young man lies sick in a painted and columned chamber while a woman in white stands apart.\nAntiochus is dying of hidden love for Stratonice, his father's young wife. A doctor notices his pulse race when she passes, and the king gives her up to save him. Ingres reconstructs the antique setting minutely.", [
    sp(0.203, 0.367, 0.09, 'Stratonice', 'Eyes lowered and hand to chin, she stands quite still.'),
    sp(0.549, 0.76, 0.13, 'Grieving father', 'A figure in red flings himself down beside the bed.'),
    sp(0.651, 0.597, 0.1, 'Sickbed', 'The invalid lies in shadow, scarcely visible against the pillows.'),
], ['Cleveland Museum of Art: Antiochus and Stratonice', 'https://clevelandart.org/art/1966.13'])
A('CMA128364', 'Young Woman Arranging Her Earring', "A woman in a blue-green veil, a rose in her hair, fastens an earring with both hands.\nIn his later years Pierre-Auguste Renoir turned from pure Impressionism to solid, rounded, monumental figures. This one may have been inspired by a figure in Delacroix's Women of Algiers, seen through soft, warm colour.", [
    sp(0.45, 0.38, 0.11, 'Profile', 'Her lowered lids and rosy cheeks suggest a moment of quiet concentration.'),
    sp(0.6, 0.35, 0.08, 'Rose', 'A soft pink rose in full bloom is tucked into her dark hair.'),
    sp(0.55, 0.5, 0.1, 'Hands', 'Her raised fingers meet at the earring in the middle.'),
], ['Cleveland Museum of Art: Young Woman Arranging Her Earring', 'https://clevelandart.org/art/1951.324'])
A('CMA95259', 'Greek Cavalry Men Resting in Forest', 'Horsemen in Greek dress pause and stretch out to rest in the gloom of tall trees.\nThe Greek war of independence from the Ottoman Empire stirred French artists, who linked it to their own revolution. Eugène Delacroix returned to such themes years later, here letting a deep forest dominate the small figures.', [
    sp(0.397, 0.704, 0.09, 'Mounted man', 'A rider on a white horse keeps watch over the others.'),
    sp(0.61, 0.827, 0.12, 'Resting soldiers', 'Figures in red and white lie along the fallen timber.'),
    sp(0.305, 0.222, 0.17, 'Dense canopy', 'A thick canopy of dark leaves closes over the clearing and nearly hides the sky.'),
], ['Cleveland Museum of Art: Greek Cavalry Men Resting in Forest', 'https://clevelandart.org/art/1916.1032'])
A('CMA155783', 'The Power of Music', 'A Black labourer stands outside a barn door, listening intently to a fiddler playing within.\nWilliam Sidney Mount set the scene on rural Long Island before the Civil War. Music joins the figures in a shared feeling, yet the door keeps the listener apart, a quiet image of the divisions in American life.', [
    sp(0.712, 0.429, 0.12, 'Listener', 'Head bowed and hat in hand, he is absorbed in the tune.'),
    sp(0.295, 0.416, 0.1, 'Fiddler', 'A young man sits on a stool and draws his bow.'),
    sp(0.858, 0.845, 0.07, 'Jug and axe', 'A stoneware jug and an axe have been set aside beside the barn door.'),
], ['Cleveland Museum of Art: The Power of Music', 'https://clevelandart.org/art/1991.110'])
A('CMA125247', 'Portrait of Isabella Brant', 'A woman in black turns towards us with a knowing half smile, her hand resting on her breast.\nPeter Paul Rubens painted his first wife many times. This intimate likeness, made some years before her early death, suggests their closeness in its warm colour, fluent brushwork and her lively expression.', [
    sp(0.456, 0.313, 0.11, 'Lively expression', 'Bright eyes and a slight smile seem on the point of speaking.'),
    sp(0.444, 0.86, 0.1, 'Hand', 'Her long fingers are laid lightly across the dark fabric over her breast.'),
    sp(0.53, 0.146, 0.08, 'Hair ornament', 'A golden band holds her hair drawn back, and a pearl hangs at her ear.'),
], ['Cleveland Museum of Art: Portrait of Isabella Brant', 'https://clevelandart.org/art/1947.207'])
A('CMA124084', 'Declaration of Love', 'In a leafy glade a man leans earnestly towards a young woman in pale silk.\nNicolas Lancret worked in the French fashion for the fête galante, garden parties that hover between real life and theatre. Costumes borrowed from the stage, soft trees and hovering companions turn courtship into an elegant performance.', [
    sp(0.341, 0.637, 0.09, 'Suitor', "He presses close on the grass, one hand reaching towards the young woman's arm."),
    sp(0.524, 0.626, 0.1, 'Young woman', 'She sits in shining blue and pink, considering his words.'),
    sp(0.314, 0.25, 0.14, 'Great tree', 'Broad spreading branches form a sheltering arch high above the little company.'),
], ['Cleveland Museum of Art: Declaration of Love', 'https://clevelandart.org/art/1944.86'])
A('CMA110180', 'The Race Track (Death on a Pale Horse)', 'A skeleton with a scythe rides a pale horse around an empty racetrack under a murky sky.\nAlbert Pinkham Ryder was moved by the fate of an acquaintance who staked his savings on a horse race in 1888 and did not survive the loss. A snake, a sign of evil, slithers across the foreground.', [
    sp(0.447, 0.579, 0.11, 'Death riding', 'The bony rider swings a scythe as the horse gallops.'),
    sp(0.234, 0.876, 0.09, 'Snake', 'A serpent coils along the ground at the lower left.'),
    sp(0.864, 0.412, 0.09, 'Bare tree', 'A dead, stripped trunk stands upright beside the fence at the right of the track.'),
], ['Cleveland Museum of Art: The Race Track (Death on a Pale Horse)', 'https://clevelandart.org/art/1928.8'])
A('CMA83462', 'Corn Fields', 'Bands of pale grain and clumps of round trees curve across flat green land under a mauve sky.\nFélix Vallotton, a member of the circle known as the Nabis, had made his name with bold woodcuts. Around 1900 he turned more to painting, simplifying the countryside into flat shapes that look both real and dreamlike.', [
    sp(0.173, 0.376, 0.09, 'Pale fields', 'Ribbons of cream colour wind between the broad flat areas of green.'),
    sp(0.712, 0.412, 0.11, 'Clumped woods', 'Rounded dark green masses of foliage gather like shapes cut from paper.'),
    sp(0.508, 0.145, 0.14, 'Streaked sky', 'Small strokes of pink drift in rows across the blue-violet sky.'),
], ['Cleveland Museum of Art: Corn Fields', 'https://clevelandart.org/art/2020.115'])

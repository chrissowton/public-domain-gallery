# Batch 140: paintings from the National Gallery, London.
M = 'https://www.nationalgallery.org.uk/paintings/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['National Gallery: ' + title, M + slug]])

A('Q26504592', 'possibly-by-pieter-van-den-bosch-a-woman-scouring-a-pot', 'A Woman Scouring a Pot', 'In a dim kitchen a maid scrubs pots over a tub, with copper pans and pewter plates scattered around her. She glances up, her face catching the light, as if something has distracted her, but her hands keep working.\nPictures like this praised honest household labour and probably hung in a hall or parlour. It is thought to be by Pieter van den Bosch and was painted around the 1650s.', [
    sp(0.62, 0.33, 0.09, 'The upward glance', 'Lit against the dark hearth, her face is the focus, turned towards something beyond the edge of the picture.'),
    sp(0.42, 0.82, 0.11, 'Gleaming copper', "The tipped pan catches the light and shows the painter's pleasure in reflective metal."),
])
A('Q26511429', 'cornelis-van-der-schalcke-an-extensive-river-landscape', 'An Extensive River Landscape', 'A broad plain stretches to a far horizon under a cloudy sky, threaded by a silvery river. In the foreground sportsmen rest with their greyhounds, and a coach and six horses emerges from the woods.\nVan der Schalcke worked in Haarlem, and the view is probably based on the dunes west of the town. A tiny building on the horizon was once taken for Antwerp Cathedral.', [
    sp(0.34, 0.83, 0.1, 'Sportsmen and greyhounds', 'The small figures and slim dogs give a measure of the great space opening behind them.'),
    sp(0.62, 0.2, 0.13, 'Breaking clouds', 'A gap in the cloud spreads soft light across parts of the land, leading the eye into the distance.'),
])
A('Q26691833', 'sir-martin-archer-shee-mr-lewis-as-the-marquis-in-the-midnight-hour', 'The Actor Lewis as the Marquis', 'A man in rich black satin stands before a red curtain and a great column, turning to us with a sly, lively expression.\nThis is the comic actor William Thomas Lewis, a long-serving favourite at Covent Garden, in costume for the comedy The Midnight Hour. The young Shee painted it for himself, showed it at the Royal Academy in 1792 and still displayed it in his gallery decades later.', [
    sp(0.46, 0.23, 0.13, "The actor's expression", "Narrowed eyes and a half-open smile capture something of Lewis's stage manner."),
    sp(0.64, 0.55, 0.11, 'Black satin', 'The dark costume, set off by a lace collar, was chosen for the role; its paint has since cracked badly.'),
])
A('Q26691860', 'willem-duyster-soldiers-fighting-over-booty-in-a-barn', 'Soldiers Fighting over Booty in a Barn', 'Soldiers billeted in a barn quarrel over stolen goods, and the argument erupts into a brawl, with swords drawn and muskets raised among heaps of fine cloth.\nDuyster was one of the Amsterdam painters who pioneered scenes of soldiers off duty. The brilliant satins and silks would never have survived a real campaign, so this reads like a piece of theatre rather than a record of an actual event.', [
    sp(0.4, 0.7, 0.12, 'The disputed loot', 'Rich garments and fabrics spill from the table, the cause of all the trouble.'),
    sp(0.57, 0.5, 0.11, 'A figure in white', 'His pale satin and broad hat make him the most striking player in the struggle.'),
])
A('Q26692495', 'style-of-anthony-van-dyck-the-horses-of-achilles', 'The Horses of Achilles', 'Two wild horses toss their manes on an earthy plain beneath a glowing sunset sky, while a winged head blows from the clouds.\nThey are Xanthus and Balius, the immortal horses of the Greek hero Achilles, born of the west wind Zephyrus. Long thought to be by Van Dyck, the picture was shown by cleaning in the 1960s to be probably a later work in his manner.', [
    sp(0.52, 0.3, 0.12, 'The leading horse', 'Its arched neck and flying mane give the white horse a restless, spirited energy.'),
    sp(0.89, 0.08, 0.06, 'The wind god', 'A puffing winged head, probably Zephyrus, father of the two horses, breathes down from the corner.'),
])
A('Q26689520', 'caspar-netscher-portrait-of-a-lady-and-a-girl', 'Portrait of a Lady and a Girl', "A woman and a young girl sit close together in satin and pearls. The hand on the girl's shoulder and the likeness between their faces suggest a mother and daughter.\nBoth hold oranges, and more lie in the woman's lap. They may signal support for the House of Orange. Netscher was admired for painting rich fabrics, which here have darkened with age.", [
    sp(0.56, 0.29, 0.12, "The mother's face", 'Her calm, direct look and pearl necklace convey quiet refinement.'),
    sp(0.39, 0.88, 0.08, 'Oranges', 'The bright fruit stands out against the dark gowns and may carry a political meaning.'),
])
A('Q26692073', 'jan-wijnants-a-track-by-a-dune-with-peasants-and-a-horseman', 'A Track by a Dune', 'A cart track curves round a sandy dune, where a couple rest in summer sunlight and a horseman passes. Woods, blue hills and piled clouds lie beyond, and a puddle hints at recent rain.\nWijnants based such views on the dunes near Haarlem, exaggerating their scale. The small figures are probably by Jan Lingelbach, who often worked with him.', [
    sp(0.54, 0.73, 0.09, 'Resting travellers', 'The seated pair make a bright point of life beside the winding track.'),
    sp(0.17, 0.6, 0.13, 'The sandy bank', 'Sunlight on the broken face of the dune gives the landscape its height and texture.'),
])
A('Q26692491', 'aert-van-der-neer-an-evening-view-near-a-village', 'An Evening View near a Village', 'Tall trees frame a path and creek as the sun sinks, with a town and church to the right and a moated house to the left. A milkmaid in red and a man carrying buckets stand in a gateway.\nThe long shadows and glowing clouds suggest a summer evening. The scene was probably composed in the studio, and once carried a false signature of Aelbert Cuyp.', [
    sp(0.56, 0.75, 0.09, 'Couple in the gateway', 'Her red dress against the deep green draws the eye into the heart of the picture.'),
    sp(0.19, 0.28, 0.14, 'Dark foliage', 'The great crowns stand out in silhouette against the luminous sky.'),
])
A('Q26692622', 'barent-fabritius-the-naming-of-saint-john-the-baptist', 'The Naming of Saint John the Baptist', 'Women gather round a child on a bed, one holding out an apple, while his father Zachariah writes on a tablet. In the Gospel he writes the name John and at once regains his speech.\nFabritius dresses the story in Dutch clothes and gives the baby a padded safety cap. The deep shadows and soft glow show the influence of Rembrandt.', [
    sp(0.5, 0.52, 0.1, 'The child', "Already looking more like a toddler than a newborn, he is the centre of everyone's attention."),
    sp(0.8, 0.5, 0.11, 'Zachariah', "Bent over his tablet on the right, the father silently records the child's name."),
])
A('Q26693092', 'jan-wijnants-a-landscape-with-two-dead-trees', 'A Landscape with Two Dead Trees', 'Two blasted trunks loom over a sandy road where greyhounds race and a horseman chats with a companion. Leafy woodland, a village church and blue hills lie beyond.\nWijnants painted an idealised view of the country around Haarlem. The broken, mossy trunks frame the bright summer scene and may also serve as a reminder that life passes.', [
    sp(0.24, 0.22, 0.14, 'The dead tree', 'Its jagged branches and peeling bark are painted in close detail against the sky.'),
    sp(0.54, 0.72, 0.08, 'Travellers and dogs', 'Small figures and hounds bring movement to the sunlit track.'),
])
A('Q26708400', 'georgius-jacobus-johannes-van-os-fruit-flowers-and-game', 'Fruit, Flowers and Game', 'Grapes, peaches, pomegranates, flowers and game birds are piled on two marble levels before a carved ancient tablet, with a bronze relief of cupids below.\nVan Os, son of the flower painter Jan van Os, worked in Haarlem and Paris and for the Sèvres porcelain factory. The autumn produce and Bacchic carvings may make this around 1820 picture an allegory of the season.', [
    sp(0.4, 0.43, 0.12, 'Hanging partridge', 'Suspended from a gun barrel, the bird links the upper and lower shelves of the display.'),
    sp(0.41, 0.75, 0.09, 'Split pomegranate', 'Its glistening seeds are one of the richest touches among the fruit.'),
])
A('Q26708433', 'pieter-codde-portrait-of-a-man-a-woman-and-a-boy-in-a-room', 'A Family in a Room', "A father gestures in welcome, a mother rises holding her skirt and their son takes off his hat, as though a visitor has just walked in.\nPainted in 1640, the portrait displays the family's comfort through fine clothes, bed hangings, a painting over the fireplace and a carpet on the table. The sitters are not known for certain. Codde, from Amsterdam, favoured muted brown and grey colours.", [
    sp(0.22, 0.52, 0.11, "The boy's greeting", 'With his hat in his hand, the child politely acknowledges the visitor.'),
    sp(0.74, 0.39, 0.1, 'The mother', 'Her white collar and cap stand out crisply against the dark fireplace.'),
])
A('Q26708437', 'nicolaes-maes-portrait-of-jan-de-reus', 'Jan de Reus', 'An old man looks out from a dark background, his lined face framed by long curls. His deep-set eyes are alert and shrewd.\nDe Reus was a leading citizen of Rotterdam, several times its mayor and for some years a director of the Dutch East India Company. Maes combines frank observation learned from Rembrandt with an easy elegance that recalls Van Dyck.', [
    sp(0.49, 0.27, 0.13, 'The aged face', 'Every wrinkle is recorded with care, making old age something to honour.'),
    sp(0.63, 0.85, 0.09, 'The hand', 'Smoother and younger-looking than the face, it follows the graceful manner of fashionable portraits.'),
])
A('Q26713421', 'karel-dujardin-farm-animals-with-a-boy-and-herdswoman', 'Farm Animals with a Boy and a Sleeping Herdswoman', 'Cattle, sheep and a donkey doze in the shade of a tree on a hot day. A herdswoman has fallen asleep over her spinning, while a small boy quietly gets a dog to sit up and beg.\nPainted in 1656, this Italian scene was imagined from sketches made around Rome, with a ruined castle on the hill and a clear, silvery sky.', [
    sp(0.79, 0.76, 0.1, 'Boy and sleeper', 'The little game carries on in hushed secrecy beside the dozing woman.'),
    sp(0.42, 0.82, 0.09, 'Resting sheep', 'Sunlight through the leaves catches the fleece of the animals lying in the shade.'),
])
A('Q26713428', 'karel-dujardin-a-woman-with-cattle-and-sheep-in-an-italian-landscape', 'A Woman Spinning among Cattle and Sheep', 'A young woman sits on a grassy bank, intent on the wool she is spinning, while sheep and cattle rest nearby. An Italian villa and distant mountains lie beyond under a crisp evening sky.\nDujardin painted this small picture on copper early in the 1650s, soon after returning from Rome, blending golden Italian light with a cooler northern clarity.', [
    sp(0.72, 0.74, 0.1, 'The spinner', 'With distaff and spindle, she concentrates on teasing out a lump of wool.'),
    sp(0.1, 0.65, 0.1, 'The dark bull', 'Seen from behind, it stands in bold silhouette and gazes into the distance.'),
])
A('Q26713522', 'caspar-netscher-portrait-of-a-lady', 'Portrait of a Seated Lady', 'A young woman sits very upright on a garden bench, her elbow on a plinth, in a russet gown with a blue sash. Carved cherubs and a heavy curtain surround her.\nHer name is unknown. The orange blossom on her knee may point to marriage or to loyalty to the House of Orange, and the slender hands show the influence of Van Dyck.', [
    sp(0.56, 0.29, 0.11, 'The alert gaze', 'Auburn curls and pearls frame a face that seems to be waiting for someone.'),
    sp(0.42, 0.66, 0.08, 'Orange blossom', 'The little sprig held in her lap was a symbol of purity, marriage and fertility.'),
])
A('Q26713638', 'gerrit-dou-portrait-of-a-man', 'A Man with a Pipe', 'A young man in a dark hat and cloak turns towards us, resting his arm on a chair back and pausing with his pipe.\nOnce thought to be a self-portrait, it is now seen as more likely a study of a character type. Dou, who trained with Rembrandt and founded the Leiden school of fine painting, packs great detail into a panel smaller than a sheet of paper.', [
    sp(0.46, 0.38, 0.13, 'The face', 'Reflections in the eyes and soft skin show the minute finish for which Dou was famous.'),
    sp(0.43, 0.71, 0.11, 'Hand and pipe', 'The glowing tobacco and fine fingers are painted with delicate precision.'),
])
A('Q26713768', 'frederick-de-moucheron-a-landscape-with-classical-ruins', 'A Landscape with Classical Ruins', "Three ancient columns support heavy, precarious blocks of stone. Beneath them a peasant woman sits with her baby among sheep, goats and cattle, while a man points to a tower across the valley.\nMoucheron probably never saw Italy and built such views from other artists' drawings. The slightly leaning columns add unease: a lost civilisation looms over everyday life.", [
    sp(0.19, 0.26, 0.14, 'The ruined columns', 'The tall remains tower over the scene, their load looking far from secure.'),
    sp(0.3, 0.8, 0.11, 'Herd at rest', 'The animals and their keepers go quietly about their day, unconcerned by the ruins.'),
])
A('Q26708389', 'hendrick-pot-a-merry-company-at-table', 'A Merry Company at Table', 'Young women and their gallants lounge around a table with wine, while an older woman in the middle keeps an eye on everyone.\nThis is a brothel scene, a popular Dutch subject known politely as a merry company. The distracted men do not notice who is in control. Painted in 1630, it entertains while warning against over-indulgence, setting youthful faces against a lined one.', [
    sp(0.54, 0.52, 0.1, 'The older woman', 'Watchful and wrinkled, she manages the house and hints that youth and beauty pass.'),
    sp(0.93, 0.88, 0.06, 'The little dog', "Licking a man's fingers, it adds to the air of loose living."),
])
A('Q26713997', 'quiringh-van-brekelenkam-interior-of-a-tailor-s-shop', "A Tailor's Shop", 'A tailor sits cross-legged on his bench by the window with two assistants, and looks up as if greeting a customer. By the fireplace his wife nurses their baby.\nBrekelenkam worked in Leiden, then a great centre of cloth production, and repeated this kind of workshop many times. The tools and threads are realistic, though the room is a generic one.', [
    sp(0.43, 0.37, 0.1, 'The master tailor', 'His raised hand holds the thread as he turns from his sewing towards us.'),
    sp(0.84, 0.58, 0.1, 'Mother and child', 'Seated apart by the hearth, they bring home life into the working day.'),
])

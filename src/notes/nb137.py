# Batch 137: paintings from the National Gallery, London.
M = 'https://www.nationalgallery.org.uk/paintings/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['National Gallery: ' + title, M + slug]])

A('Q11926784', 'pieter-saenredam-the-interior-of-the-buurkerk-at-utrecht', 'The Interior of the Buurkerk at Utrecht', 'Tall whitewashed columns and vaults rise through pale sunlight. Small figures, two boys and a dog are almost lost at the foot of the building.\nPieter Saenredam painted this in 1644. He made careful drawings on the spot and worked them up later, here stretching the columns and arches to heighten the sense of space. The church had been stripped of its altars and images for Protestant worship.', [
    sp(0.83, 0.79, 0.09, 'Graffiti on the wall', "A child's drawing scratched on the pier shows the four sons of Aymon on their horse, heroes of an old tale."),
    sp(0.64, 0.9, 0.08, 'Boys and a dog', 'One boy trains the dog, an image of obedience. These figures were probably added by another painter.'),
])
A('Q21121928', 'ludolf-bakhuizen-dutch-men-of-war-entering-a-mediterranean-port', 'Dutch Men-of-war entering a Mediterranean Port', 'Great warships ride a choppy sea under a golden sky, while small boats pull towards them. The Dutch flag flies prominently on the left.\nLudolf Bakhuizen painted this in 1681. He probably never saw the Mediterranean, and the harbour is likely imaginary. The picture is a patriotic one, showing Dutch sea power reaching far from home, with rigging drawn accurately and crews busy but orderly.', [
    sp(0.23, 0.52, 0.09, 'The Dutch flag', 'The red, white and blue stripes announce whose ships command these waters.'),
    sp(0.83, 0.53, 0.11, 'Sails and rigging', 'Every mast and line is described with care. Such knowledge pleased buyers who knew ships well.'),
])
A('Q26705878', 'bartholomeus-breenbergh-the-finding-of-the-infant-moses-by-pharaoh-s-daughter', 'The Finding of the Infant Moses', "A richly dressed princess under a parasol comes upon a baby by the water. Behind her stretches a wide land of ruins, obelisks, a pyramid and a bridge.\nBartholomeus Breenbergh painted this small panel in 1636. In the Bible story, Pharaoh's daughter rescues Moses from the reeds, and his sister brings their own mother to nurse him. The Egypt here is invented, with a grey northern sky.", [
    sp(0.78, 0.84, 0.09, 'The princess', 'A parasol and a servant holding her train mark her rank among the women.'),
    sp(0.22, 0.52, 0.08, 'Monuments', 'Obelisks and ancient stones are meant to suggest Egypt, though many owe more to Rome, where the painter had worked.'),
])
A('Q26706173', 'paulus-constantijn-la-fargue-the-grote-markt-at-the-hague', 'The Grote Markt at The Hague', 'A crowd packs a market square under leafy trees, with stalls, baskets and awnings everywhere and a church tower rising behind.\nPaulus Constantijn la Fargue painted this in 1760. It shows second-hand clothes and household linen on sale, and is full of little incidents: people drinking and smoking, a dog begging, a hand straying towards a pocket. The humour is gentler than that of Hogarth.', [
    sp(0.54, 0.33, 0.09, 'The church tower', 'The Grote Kerk of Saint James stands at the centre and fixes the place for anyone who knew the city.'),
    sp(0.3, 0.8, 0.11, 'The crowd', 'Dozens of tiny figures reward slow looking, each busy with some bargain or gossip.'),
])
A('Q26706179', 'jan-weenix-an-italian-courtyard', 'An Italian Courtyard', 'Young lovers lounge on the steps of an inn among drinkers and musicians. Above them rise a great arch and a column against a cloudy sky.\nJan Weenix painted this probably between 1660 and 1665, while still working alongside his father, Jan Baptist Weenix. The Italian setting and graceful figures make a far more elegant kind of tavern scene than the rowdy ones of Jan Steen.', [
    sp(0.25, 0.74, 0.1, 'The lovers', "The woman dips a sweet into the young man's wine, a playful and flirtatious gesture."),
    sp(0.93, 0.55, 0.05, 'The statue', 'The figure on the terrace is inspired by a famous sculpture of a struggling captive by Michelangelo.'),
])
A('Q26706624', 'salomon-van-ruysdael-a-landscape-with-a-carriage-and-horsemen-at-a-pool', 'A Landscape with a Carriage and Horsemen at a Pool', 'Riders and a carriage pause at a pool as the light fades. Tall slender trees lean against a wide evening sky.\nSalomon van Ruysdael painted this in 1659. The travellers are prosperous townspeople, and dead rabbits hanging from a saddle suggest they have been hunting. In old age his drivers may doze and his horses drink, and the whole scene is as much about atmosphere as about any one place.', [
    sp(0.66, 0.8, 0.1, 'The halt', 'The driver slumps over the reins while horses drink, figures almost in silhouette against the last light.'),
    sp(0.25, 0.3, 0.12, 'Slender trees', 'The leaning trunks and thinning leaves rise in a tall screen that sets off the open distance.'),
])
A('Q26706631', 'caspar-netscher-a-lady-at-a-spinning-wheel', 'A Lady at a Spinning-wheel', 'A young woman pauses over her spinning and looks straight out from the darkness, as though someone had just come in.\nCaspar Netscher painted this tiny panel in 1665. Its pleasure lies in the textures: a satin skirt, a velvet jacket trimmed with fur, a pearl and carefully dressed hair. So fine a costume is unlikely for real work and may have been kept as a studio prop.', [
    sp(0.46, 0.46, 0.09, 'The thread at her lips', 'She touches the wool to her mouth while meeting our eyes, a small and slightly flirtatious gesture.'),
    sp(0.16, 0.73, 0.1, 'The wheel', 'Spinning was an old emblem of womanly industry. Here it sinks into shadow while the sitter takes all the light.'),
])
A('Q26706649', 'frans-van-mieris-the-elder-self-portrait-of-the-artist-with-a-cittern', 'Self Portrait with a Cittern', 'A man in gleaming silk turns over his shoulder with a lively look, a stringed instrument in his arms.\nFrans van Mieris painted himself in 1674, just before his thirty-ninth birthday, in the costume of Ottavio, a lover from Italian comedy. The picture is tiny, about 17 centimetres high, and finished so finely that the brushwork almost disappears. He was one of the most successful painters in Leiden.', [
    sp(0.3, 0.69, 0.09, 'Hat and glass', 'A feathered hat and a half-full glass rest on the ledge, the glass perhaps a joke about his own fondness for drink.'),
    sp(0.51, 0.28, 0.1, 'An ageing face', 'The painter does not flatter himself, yet invites us to share his enjoyment.'),
])
A('Q26707773', 'richard-wilson-holt-bridge-on-the-river-dee', 'Holt Bridge on the River Dee', 'A stone bridge crosses a river below a rocky bluff, while young people rest beneath a tall leaning tree.\nRichard Wilson painted this before 1762, as one of a pair of views of the Dee, where the river divides Wales from England. He followed the manner of Claude more than strict fact, inventing hills and foreground to turn a local spot into something grand and calm.', [
    sp(0.43, 0.87, 0.08, 'Figures at rest', 'One young man plays a flute while a woman beside him shades her eyes from the sun.'),
    sp(0.2, 0.3, 0.12, 'The leaning tree', 'Its dark crown frames the bright sky, a device borrowed from classical landscape painting.'),
])
A('Q26707997', 'jacob-van-ruisdael-a-pool-surrounded-by-trees', 'A Pool surrounded by Trees', 'Dark oaks close around still water under heavy, motionless clouds. Young birches glow faintly and a silvery dead tree stands at the right.\nJacob van Ruisdael painted this around 1665. Hidden in the gloom, two sportsmen course a hare while a white dog splashes after it, so small that they are easy to miss. The stillness of the wood is the true subject.', [
    sp(0.83, 0.58, 0.09, 'The dead tree', 'The bare pale trunk stands out sharply against the dark foliage and suggests age and decay.'),
    sp(0.53, 0.74, 0.09, 'Birches in the water', 'The slim trunks rise from the pool and catch what little light there is.'),
])
A('Q26708032', 'dirck-hals-a-party-at-table', 'A Party at Table', 'Fashionable young people gather round a table with oysters and bread in a bright room hung with a map. A waiter seems to be reckoning up what they have had.\nDirck Hals, younger brother of Frans Hals, painted this in 1626. Merry companies like this were popular, and often carried a quiet warning against excess and wasted time.', [
    sp(0.5, 0.54, 0.09, 'Oysters', 'Oysters were a luxury and widely taken to stir desire, a hint at what else is going on at this table.'),
    sp(0.17, 0.22, 0.1, 'The wall map', 'A large map decorates the wall, as in many well-off Dutch homes of the time.'),
])
A('Q26505179', 'jacob-van-ruisdael-a-ruined-castle-gateway', 'A Ruined Castle Gateway', 'A broken brick gatehouse stands close before us under a calm, thinly painted sky. Its archway leads through to trees beyond.\nJacob van Ruisdael painted this around 1650 to 1655. The building may be the ruined Huis ter Kleef near Haarlem, though he may also have altered it freely. The mood is uneasy: something about the arch seems both to invite and to warn.', [
    sp(0.45, 0.7, 0.1, 'Under the arch', 'The dog is reluctant and a little girl looks up as if asking why they are going in, where a shadowy figure waits.'),
    sp(0.2, 0.48, 0.1, 'Old brickwork', 'Rough, quick strokes convey crumbling plaster and brick, while the ribs of the vault are carefully drawn.'),
])
A('Q26692519', 'aert-van-der-neer-a-view-along-a-river-near-a-village-at-evening', 'A View along a River near a Village at Evening', 'The last light lies on a river running between houses and trees. A bare tree stands against the dull gold sky, and people linger on the banks.\nAert van der Neer painted this probably around 1660 to 1665. He was a specialist in evenings and moonlight. The place may be Maarssen on the Vecht, though the view is likely idealised, with rich and working folk sharing the scene.', [
    sp(0.44, 0.35, 0.11, 'The bare tree', 'Its twisting branches form the boldest shape in the picture against the fading sky.'),
    sp(0.13, 0.8, 0.1, 'People on the bank', 'Well-dressed strollers gather on one side, while boatmen and a milkmaid carry on with their work.'),
])
A('Q26513081', 'jan-van-de-cappelle-a-coast-scene', 'A Coast Scene', 'Grey clouds pile above a calm sea that shines where the light breaks through. Small sailing boats put out and return, and a flat shore lies far off.\nJan van de Cappelle painted this around 1650 to 1655. He was a wealthy Amsterdam merchant who painted in his spare time, and became a master of still water and silvery, cloud-filtered light.', [
    sp(0.17, 0.66, 0.11, 'The sailing boat', 'Its brown sail and flags make the strongest accent in a picture of soft greys.'),
    sp(0.66, 0.85, 0.07, 'Channel posts', 'Posts in the shallows mark a safe way for boats at low tide.'),
])
A('Q26693405', 'jan-victors-a-village-scene-with-a-cobbler', 'A Village Scene with a Cobbler', 'Outside his stall an old cobbler holds a shoe while a woman leans in to show him what is wrong. A grinning boy rolls a barrel past and a dog trots by.\nJan Victors painted this around 1650. Far off, a quack doctor sells medicines from under an umbrella. The woman wears the dress of West Friesland in this lively picture of village life.', [
    sp(0.41, 0.61, 0.09, 'A worn shoe', 'The woman jabs a finger into the damage, and the cobbler answers with a slight smile.'),
    sp(0.87, 0.75, 0.09, 'The boy with a barrel', 'He looks out and grins, drawing the viewer into the village street.'),
])
A('Q26713959', 'meindert-hobbema-a-road-winding-past-cottages', 'A Road winding past Cottages', 'A sandy track bends past cottages half hidden among wind-blown trees. Patches of sunlight lead the eye into the distance under fast-moving clouds.\nMeindert Hobbema painted this around 1667 to 1668. A few small figures walk and talk along the way, giving scale to the woods. The scene is like the pleasant wooded walks that lay outside many Dutch towns.', [
    sp(0.54, 0.85, 0.07, 'Walkers', 'A couple on the road invite us to imagine taking the same stroll.'),
    sp(0.29, 0.69, 0.09, 'Cottages in the trees', 'The low roofs almost vanish into the leaves, so that people seem at home in nature.'),
])
A('Q23901170', 'jan-van-huysum-flowers-in-a-terracotta-vase', 'Flowers in a Terracotta Vase', "Roses, poppies, tulips and irises spill from a tall vase set in a stone niche, with fruit, insects and a bird's nest around its foot.\nJan van Huysum painted this large still life in 1736 and 1737, showing more than thirty kinds of flower. They do not all bloom together, so the bouquet could never have existed. Seen from below, it was made to dazzle.", [
    sp(0.45, 0.62, 0.09, 'The vase', 'Small cherubs are modelled on the terracotta, warm in colour against the cool leaves.'),
    sp(0.33, 0.91, 0.07, 'The nest', 'A nest of eggs sits on the ledge. With the ripe fruit, it speaks of the short round of life.'),
])
A('Q26699534', 'jacob-maris-a-drawbridge-in-a-dutch-town', 'A Drawbridge in a Dutch Town', 'A wooden drawbridge stands tall against a cloudy sky, with a horse and cart crossing and dark water beneath.\nJacob Maris painted this around 1875. He was a leading painter of the Hague School, known for grey skies and broad, fluent brushwork. He seems to have lowered the houses beside the bridge so that its simple frame would stand out all the more.', [
    sp(0.45, 0.39, 0.12, 'The lifting frame', 'The great beams are the real subject, plain working timber given the weight of a monument.'),
    sp(0.25, 0.63, 0.07, 'Horse and cart', 'The small load crossing gives the bridge its scale and a sense of everyday use.'),
])
A('Q26693269', 'jan-van-der-heyden-a-square-before-a-church', 'A Square before a Church', 'A church tower glows in low sunlight across a quiet square where a few people stroll.\nJan van der Heyden painted this very small panel in 1678. The place is probably imagined, joining buildings he had seen in Germany and Holland. He is famous for minute detail, with single leaves and fine lines marking out tiles, all without losing the calm of the whole.', [
    sp(0.49, 0.28, 0.1, 'The church', 'Its ornate style belongs to northern Germany, while the plainer brick building beside it looks Dutch.'),
    sp(0.65, 0.87, 0.07, 'Mother and child', 'Tiny figures give scale to the square and add a gentle human note.'),
])

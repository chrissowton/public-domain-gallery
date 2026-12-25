# Batch 127: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17276279', '1117-view-of-beverwijk-from-the-wijkermeer', 'View of Beverwijk from the Wijkermeer', 'Small boats with full sails move across a wide lake towards a low shore, where a village and its church stand on the horizon. Great clouds fill most of the picture.\nSalomon van Ruysdael painted this around 1661. He was the leading painter of Dutch water landscapes and worked quickly and economically, giving a small upright panel a remarkable sense of distance.', [
    sp(0.38, 0.2, 0.14, 'A fresh breeze', 'The billowing sails and heaped clouds make the wind almost visible. Sky and water are the true subjects of the picture.'),
    sp(0.75, 0.76, 0.09, 'Bare ground', 'Ruysdael left the brown ground of the panel showing in places, so that it works as part of the image, above all in the water.'),
])
A('Q17276282', '1124-mountainous-landscape-with-waterfall', 'Mountainous Landscape with Waterfall', "A stream tumbles over rocks into a calmer river. A lone man crosses a small bridge, a tree stands up against a pink evening sky and, to one side, the land falls away into the distance.\nRoelant Roghman of Amsterdam painted this around 1660 to 1670. A lesser known pupil of Rembrandt, he followed his master's manner of painting landscape.", [
    sp(0.19, 0.81, 0.07, 'Once a Rembrandt', 'The back of the picture carries an old label naming Rembrandt, and it may have been sold in London under his name.'),
    sp(0.61, 0.35, 0.1, 'Imagined heights', 'The Republic had no mountains. Painters invented such views, or borrowed them from travels and prints, to give collectors something grander than home.'),
])
A('Q28113753', '1155-seascape-with-ships', 'Seascape with Ships', 'Groups of boats rest on glassy water beneath a silver-grey sky. There is hardly a breath of wind, the sails hang limp and their reflections reach down towards the viewer.\nJan van de Cappelle of Amsterdam painted this around 1660. It is one of his larger works, and its size and depth give a quiet scene real grandeur.', [
    sp(0.84, 0.55, 0.1, 'Waiting for wind', 'Without a breeze, sailing vessels could do little but wait. The stillness gave Van de Cappelle the chance to study reflections.'),
    sp(0.45, 0.25, 0.14, 'A moved support', 'The picture was painted on wood and later transferred to canvas, a delicate operation in which the paint layer is moved to a new support.'),
])
A('Q28113758', '1156-river-landscape-seen-through-the-trees', 'River Landscape, seen through the Trees', "From a wooded slope the eye looks out over a broad river plain under a grey sky. Dark trees frame the view, and hunters with a dog make their way below.\nCornelis Vroom of Haarlem painted this around 1638. He had many commissions from the stadholder's court and is seen as a forerunner of Jacob van Ruisdael.", [
    sp(0.22, 0.73, 0.11, 'Blue distance', 'Pale greens and blues carry the eye far across the plain, while the dark outlines of the trees in front make it seem deeper still.'),
    sp(0.78, 0.85, 0.09, 'Hunters', 'The small figures and their sniffing dog give the landscape its scale, and a sense of an ordinary day out of doors.'),
])
A('Q28113678', '1212-narcissi-periwinkle-and-violets-in-a-ewer', 'Narcissi, Periwinkle and Violets in a Ewer', 'A tall white jug holds a small posy of narcissi, violets and periwinkle against a black ground. Loose blooms and a sprig of rue lie on the wooden table.\nLudger tom Ring the Younger painted this around 1562. He belonged to a family of painters in Münster and worked mainly on portraits. Pictures of flowers alone were very rare before 1600.', [
    sp(0.72, 0.92, 0.07, 'Faded blue', 'The periwinkle was once purple-blue. The blue pigment has faded over the centuries and the orange-brown paint underneath now shows.'),
    sp(0.55, 0.64, 0.12, 'A signed jug', 'The painter worked his name into the belly of the ewer, where it can still be partly read. He later settled in Braunschweig.'),
])
A('Q28113126', '199-merry-company-in-a-park', 'Merry Company in a Park', 'Young people in rich clothes and broad lace collars sit at a table laid with pies in a formal garden, showing off and flirting.\nEsaias van de Velde dated this 1614. It is his earliest known merry company, a subject that was then new in Dutch art and of which he was one of the pioneers.', [
    sp(0.59, 0.52, 0.08, 'Ostrich feathers', 'The fan of ostrich plumes was a costly, fashionable accessory, part of the display of wealth that runs through the whole party.'),
    sp(0.06, 0.55, 0.06, 'A change of mind', 'X-rays show that the old procuress at the edge was first painted as a fashionable young woman, a sign that the painter was still working out his subject.'),
])
A('Q17275803', '118-self-portrait', 'Self-Portrait', 'An elderly man with grey hair and a long beard turns from his chair, wearing a dark coat and a white pleated collar, and holds up a blank sheet of paper.\nPaulus Moreelse of Utrecht painted this around 1634 to 1635, when he was in his early sixties. It is one of four self-portraits by him that are known.', [
    sp(0.8, 0.66, 0.11, 'A blank sheet', "The empty paper suggests an artist's power to make something from nothing. It also honours drawing, which Moreelse saw as the foundation of a painter's training."),
    sp(0.28, 0.37, 0.1, 'Old-fashioned dress', 'Both the tabard and the pleated ruff were already out of date by the 1630s. Recent cleaning brought out much more detail in the collar.'),
])
A('Q17275732', '21-italian-landscape', 'Italian Landscape', 'Golden light spills across a hilly landscape. Travellers and their animals follow a narrow path between tall trees and a rocky bank, with blue hills beyond.\nJan Both painted this on copper around 1645. As a young man he lived in Italy for several years with his brother Andries, and he went on painting its countryside and light after returning to Utrecht.', [
    sp(0.61, 0.75, 0.09, 'Passing on the road', 'Groups of travellers meet and pass on the narrow track, while another approaches. The movement leads the eye into the scene.'),
    sp(0.2, 0.55, 0.1, 'Painted on copper', 'A copper plate gives a very smooth surface that does not soak up paint, which suits fine detail and glowing colour.'),
])
A('Q17275886', '218-the-hay-wagon', 'The Hay Wagon', "Riders and country folk pause at the water's edge beside a loaded hay wagon, while more hay is moved into boats. A dog wades in the shallows under a wide, pale sky.\nPhilips Wouwerman of Haarlem painted this after about 1650. He was famous for landscapes full of people and, above all, horses.", [
    sp(0.77, 0.54, 0.09, 'Royal favourite', 'In the eighteenth century no princely collection seemed complete without Wouwerman. Prince William V of Orange owned nine of his paintings.'),
    sp(0.59, 0.73, 0.1, 'A painter of horses', 'Wouwerman handled horses with unusual skill, and grey or white ones often serve him as bright points in a composition.'),
])
A('Q83645625', '1223-still-life-with-chinese-vase-hazelnuts-and-orange', 'Still Life with Chinese Vase, Hazelnuts and Orange', 'A blue and white covered jar, a knobbly orange and a scatter of hazelnuts sit on a stone tabletop against a dark ground.\nSimon Luttichuys painted this around 1650 to 1660. Born in London, he settled in Amsterdam, where he became known for portraits of the English elite and for still lifes. This is one of his more restrained pieces.', [
    sp(0.45, 0.3, 0.12, 'Ming porcelain', 'The jar is Chinese porcelain of the Ming period. Trade with Asia made such wares familiar luxuries in Amsterdam.'),
    sp(0.76, 0.66, 0.11, 'A horned orange', 'The fruit is a horned sour orange, a variety used in making liqueur. Like the porcelain, it came from far away.'),
])

# Batch 138: paintings from the National Gallery, London.
M = 'https://www.nationalgallery.org.uk/paintings/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['National Gallery: ' + title, M + slug]])

A('Q119932732', 'richard-parkes-bonington-on-the-seine-morning', 'On the Seine, Morning', 'Two boats lie moored against the right bank of the Seine, which runs calmly between slender trees under a pale, pearly sky. A small seated figure in red gives the view its scale, and a few ducks glide across the still water towards the silvery trees.\nBonington, born to English parents, spent much of his life in France. This is one of several river views he made after a visit to London in 1825, and it may be an imagined scene rather than one painted outdoors.', [
    sp(0.76, 0.87, 0.08, 'The moored boats', 'The boats and the seated figure in red are painted more solidly than the hazy trees behind, drawing the eye to this corner of the bank.'),
    sp(0.25, 0.37, 0.13, 'Trees in the mist', 'Loose, thin strokes of grey-green let the tall trees melt into the bright sky, catching the softness of early morning light on the river.'),
])
A('Q119032717', 'sir-david-wilkie-a-young-woman-kneeling-at-a-prayer-desk', 'A Young Woman Kneeling at a Prayer Desk', "A girl kneels at night before an altar, her hands on an open Bible and two candles burning beside her. She turns her head to meet our eyes. Above the altar, Gothic lettering gives the opening of the Lord's Prayer.\nThe sitter is believed to be Lady Augusta Phipps, daughter of the Earl of Mulgrave, who died at twelve in 1813, the year of the painting. It may have been made in her memory. The glowing colour and small scale recall the Dutch masters.", [
    sp(0.1, 0.3, 0.09, 'The candles', "Two candles in silver holders light the scene, picking out the pages of the Bible and the girl's white sleeves against the surrounding dark."),
    sp(0.52, 0.33, 0.1, 'The turned face', 'She looks up from her devotions directly outwards, a quiet moment of attention that gives the small picture its strong sense of presence.'),
])
A('Q119001185', 'franz-anton-maulbertsch-allegory-of-the-continent-of-asia', 'Allegory of the Continent of Asia', "A woman in a turban holds a pole topped with a crescent moon and star, beside a man in an embroidered costume with a curved sword. A camel waits in the shadows, a man pours coffee, and Venus flies overhead as the morning star.\nThis oil sketch personifies Asia as eighteenth-century Europe imagined it. A jewelled turban, arrows and a shield lie on a fountain, hinting at conquest. Maulbertsch's swirling curves and loose, spotlit brushwork may have belonged to a set of the four continents.", [
    sp(0.41, 0.08, 0.07, 'Venus as morning star', 'High in the clouds, the goddess carries a flaming torch, standing for the morning star that rises in the east.'),
    sp(0.27, 0.32, 0.09, 'The turbaned figure', 'The richly dressed figure and the crescent emblem borrowed from Ottoman flags stand for the lands of the East.'),
    sp(0.79, 0.73, 0.09, 'Pouring coffee', 'A crouching man pours coffee, a drink Europeans linked with the Ottoman world. His hairstyle may mark him as a captive.'),
])
A('Q1910985', 'thomas-jones-a-wall-in-naples', 'A Wall in Naples', 'A plain wall fills the picture, with shuttered windows, holes left by scaffolding, patched cement and washing hung on a small balcony. Above it runs a strip of intensely blue sky.\nThe painting is hardly larger than a postcard. Jones painted it on paper in Naples around 1782, probably from his roof terrace during a very hot summer. His small studies of ordinary buildings, seen close up, are now regarded as the most original work of his career.', [
    sp(0.44, 0.47, 0.11, 'The balcony washing', 'Cloths hung out to dry give small touches of white, blue and green, and are the clearest sign of people living behind the shutters.'),
    sp(0.62, 0.07, 0.06, 'Strip of sky', 'The deep, flat blue at the top sets off the dusty surface below and conveys the heat of a Neapolitan summer.'),
])
A('Q21121981', 'ludolf-bakhuizen-an-english-vessel-and-a-man-of-war-in-a-rough-sea', 'An English Vessel and a Man-of-war in a Rough Sea', 'A gale whips the sea into high waves beneath a threatening sky. An English vessel, its sails full and straining, leans hard as it is driven towards tall cliffs, with a warship further off to the left.\nBakhuizen was one of the leading Dutch marine painters of the later seventeenth century and was drawn to rough weather. Here the drama rests on whether the crew can hold their course or be thrown against the rocks.', [
    sp(0.52, 0.55, 0.09, 'The English flag', 'The red ensign streaming at the stern identifies the ship as English and marks the strength of the wind.'),
    sp(0.9, 0.6, 0.09, 'The cliffs', 'The pale rock face looming in the distance is the real danger: the gale is pushing the ship towards it.'),
])
A('Q22337531', 'nicolaes-berchem-a-peasant-playing-a-hurdy-gurdy-to-a-woman-and-child', 'A Peasant Playing a Hurdy-Gurdy to a Woman and Child', "A sleepy toddler lies in his mother's lap in soft evening light, while a man in a broad hat leans in and plays a hurdy-gurdy to lull him. Cattle, sheep, goats and a dog rest around them among the trees.\nThe player is probably a travelling musician. Painted in 1658, this calm pastoral scene may have reminded some viewers of the Holy Family resting on the flight into Egypt.", [
    sp(0.32, 0.6, 0.09, 'The hurdy-gurdy player', 'Bending forward in a red shirt and sturdy shoes, the man turns the handle of his instrument to soothe the child.'),
    sp(0.56, 0.74, 0.11, 'Mother and child', 'Her white shawl and deep blue skirt catch the light, making the pair the brightest and most restful part of the scene.'),
])
A('Q22337550', 'nicolaes-berchem-a-man-and-a-youth-ploughing-with-oxen', 'A Man and a Youth Ploughing with Oxen', 'A sunburnt peasant strains to push his plough through stony ground, while a ragged boy with a whip urges on two muscular oxen. Beyond them rise scrubby slopes, a bare chalky cliff and banks of heaped cloud.\nThe hard labour may have struck a chord in the young Dutch Republic, where land was being won from the sea. The sturdy ploughman looks ahead to the heroic peasants of nineteenth-century painters such as Millet.', [
    sp(0.54, 0.68, 0.1, 'The ploughman', 'His white shirt gleams in the sun as he leans his whole weight on the plough to keep it in the poor soil.'),
    sp(0.28, 0.17, 0.14, 'Piled clouds', 'Great white clouds build over the valley, lit with a cool northern clarity rather than the golden glow of Italy.'),
])
A('Q20021852', 'pieter-de-hooch-a-man-with-dead-birds-and-other-figures-in-a-stable', 'A Man with Dead Birds in a Stable', 'A man kneels over a heap of dead birds as a dog sniffs at them, and a young woman holding a baby looks down with a guarded expression. Another man watches from the doorway behind.\nThe birds are a nineteenth-century addition, painted over an earlier figure of a wounded man, probably a soldier. De Hooch builds the stable from rectangles of open and closed space, showing the interest in perspective that marks his later interiors.', [
    sp(0.62, 0.88, 0.08, 'The heap of birds', "These birds were added long after de Hooch's time, covering a figure of a wounded man that lay here before."),
    sp(0.49, 0.46, 0.09, 'Mother with her baby', 'Her red bodice is the warmest note among muted browns and ochres, and leads the eye towards the open doorway behind.'),
])
A('Q21121983', 'ludolf-bakhuizen-a-view-across-a-river-near-dordrecht', 'A View across a River near Dordrecht', 'Boats run before a stiff wind on choppy water under heavy clouds. A fast dispatch boat heads towards a Dutch man-of-war at anchor, towing a small craft, while men handle a sail beside a wooden pier on the left.\nThe town low on the horizon appears to be Dordrecht, though the identification is not certain. Bakhuizen rarely painted calm or sunny seas, and even this river view is full of movement.', [
    sp(0.75, 0.66, 0.1, 'The dispatch boat', 'This quick messenger craft flies the blue flag of Leeuwarden and leans into the wind on its way to the anchored warship.'),
    sp(0.12, 0.66, 0.1, 'The pier', 'A shed for gutting fish and figures busy with a sail show the everyday work that carries on despite the rough weather.'),
])
A('Q26705553', 'jan-wijnants-a-landscape-with-a-dead-tree', 'A Landscape with a Dead Tree', 'A broken, leafless tree and a fallen birch trunk stand in morning light beside a sandy track that winds over a dune into woodland. A herdsman drives oxen and sheep along the road, and a man rests with his dog.\nWijnants painted the dunes around his native Haarlem, probably as an idealised view. The figures and animals are thought to be by Jan Lingelbach, a specialist who often added them for landscape painters.', [
    sp(0.19, 0.47, 0.1, 'The dead tree', 'Its twisted, broken trunk catches the early sun and makes a strong shape against the clear sky.'),
    sp(0.26, 0.9, 0.07, 'The fallen birch', 'The pale log lying across the foreground leads the eye in towards the fence and the winding track.'),
])
A('Q26706278', 'herman-saftleven-christ-teaching-from-saint-peter-s-boat', "Christ Teaching from Saint Peter's Boat", "Crowds throng the shore of a lake beneath steep, pine-covered cliffs, with blue mountains and towering clouds beyond. From a boat at the water's edge, the small figure of Christ preaches to them.\nThe story comes from Luke's Gospel: after the sermon Christ tells Simon to let down his nets, which fill with fish, and Simon and his companions become apostles. Saftleven's sweeping scenery draws on his travels in the Rhineland.", [
    sp(0.69, 0.87, 0.09, 'The boats at the shore', 'Christ, dressed in blue with a faint halo, sits in the larger boat and raises his arm as he speaks.'),
    sp(0.31, 0.08, 0.07, 'Break in the clouds', 'A warm patch of sunlight glows through the heavy sky above the cliffs, lighting the vast setting of the sermon.'),
])
A('Q26706541', 'aelbert-cuyp-portrait-of-a-bearded-man', 'Portrait of Cornelis van Someren', 'A man with a grizzled beard and moustache turns towards us, wearing a black skull cap, dark clothes and a flat white collar. Light from the left models his face and throws a strong shadow behind.\nCuyp is best known for landscapes, and portraits by him are rare. The sitter is believed to be Cornelis van Someren, a Dordrecht doctor aged fifty-six in 1649. The panel appears to have been cut down to its present eight-sided shape.', [
    sp(0.48, 0.36, 0.12, "The doctor's face", 'Close attention to the skin, eyes and whiskers makes the face the clear focus against a plain background.'),
    sp(0.55, 0.55, 0.1, 'The white collar', 'The crisp linen collar and its tassel break up the black costume and frame the lower edge of the beard.'),
])
A('Q26706726', 'frans-van-mieris-the-elder-portrait-of-the-artist-s-wife-cunera-van-der-cock', "Cunera van der Cock, the Artist's Wife", 'A young woman is seen in profile, turning her head slightly towards us, in a white head covering and a dark red velvet jacket trimmed with fur.\nShe is Cunera van der Cock, aged about twenty-seven and newly a mother. Her husband, a pupil of Gerrit Dou, was one of the finest of the Leiden painters known for minute detail. The tiny picture was once oval and was later cut to a rectangle and partly repainted.', [
    sp(0.47, 0.45, 0.13, 'Her gaze', 'The smooth, finely worked face and steady eyes give a serious, modest image of a young wife.'),
    sp(0.45, 0.27, 0.09, 'The white coif', 'The linen covering hides her hair completely, and its hem carries gold embroidery that hints at a prosperous household.'),
])
A('Q26706944', 'jan-miense-molenaer-a-young-man-and-woman-making-music', 'A Young Man and Woman Making Music', 'A young man plays a large theorbo beside a woman with a cittern in a richly furnished, panelled room, while a servant in the shadows brings food to the table. Marble columns frame a doorway behind.\nMolenaer filled the scene with details that can be read in different ways. The small dog may stand for faithfulness and the closed jug for virtue, but the cast-off shoe and red stocking suggest something less proper.', [
    sp(0.22, 0.94, 0.05, 'The discarded shoe', 'Lying on its own on the floor, the shoe was a familiar hint at loose behaviour or a secret meeting.'),
    sp(0.66, 0.78, 0.08, 'The little dog', "Resting at the woman's side, the dog is a traditional sign of fidelity, pulling against the other clues."),
])
A('Q26707732', 'aelbert-cuyp-a-hilly-landscape-with-figures', 'A Hilly River Landscape with a Horseman and Shepherdess', 'A rider in a scarlet coat, seen from behind on a grey horse, stops to talk with a shepherdess and points his whip into the distance. Cattle lie quietly nearby, and still water reflects the golden light.\nCuyp was famous for his cows, and this large canvas reflects the Dutch cattle farming of his day, when drained land became pasture, especially around his home town of Dordrecht.', [
    sp(0.79, 0.43, 0.1, 'The rider in red', 'His bright coat is the strongest colour in the picture, and his whip sends the eye diagonally out across the landscape.'),
    sp(0.49, 0.76, 0.11, 'Resting cattle', 'The cows settle comfortably in the centre, their warm hides catching the low sun.'),
])
A('Q26707736', 'jan-olis-a-musical-party', 'A Musical Party', 'A fair-haired woman in a bright pink dress plays the viola da gamba and seems to sing as she does so. Around the table her companions play lute, flute and violin or study a score, mostly in shadow.\nMusic parties were common in seventeenth-century Holland. They could stand for harmony and love, and sometimes hinted at less respectable pleasures. The plain wall and spare floor give the group a stage of their own.', [
    sp(0.34, 0.63, 0.11, 'The viola da gamba', 'Light falls on the large bowed instrument and the pink skirt, making the player the focus of the group.'),
    sp(0.61, 0.6, 0.11, 'The lute player', 'Seen from behind in a brown cloak, he closes the circle of musicians and draws us towards the table.'),
])
A('Q26707746', 'cornelis-vroom-a-landscape-with-a-river-by-a-wood', 'A River by a Wood', 'A dense, dark wood follows the curve of a quiet river, its leaves backlit by a bright evening sky. A sandy track, sunlit fields and a distant knoll lead the eye into the distance.\nMaking the wood itself the subject, rather than using trees to frame a view, was new when Vroom painted this in 1626. He began as a marine painter like his father before turning to landscape.', [
    sp(0.37, 0.34, 0.15, 'Backlit foliage', 'Light filters through the crowns, giving greens and browns that run from bright to nearly black.'),
    sp(0.94, 0.86, 0.05, 'Figures in a skiff', 'A tiny boat on the river is one of the few signs of people, along with cattle and a fence.'),
])
A('Q26707751', 'joris-van-der-haagen-a-river-landscape', 'A River Landscape', 'A quiet river winds through thinly wooded country towards a misty horizon under cool evening light. Gnarled oaks rise on the near bank, and a group of travellers rests by the water with their donkey.\nVan der Haagen preferred native scenery and northern light to the golden glow of Italian-style landscapes. He composed works like this in the studio from drawings, using a dark, restrained palette close to that of Jacob van Ruisdael.', [
    sp(0.21, 0.45, 0.14, 'The twisted trees', 'Their bent trunks and ragged crowns frame the view, with touches of brown and bare branches marking autumn.'),
    sp(0.78, 0.85, 0.08, 'Resting travellers', "Small figures pause at the water's edge with their goods, easy to miss among the rocks and shadows."),
])
A('Q26707868', 'hendrick-sorgh-two-lovers-at-table', 'Two Lovers at Table', 'A young woman sits on a bench beside a table laid with bread, fruit and a jug. Her smitten companion gazes at her, while she takes hold of his chin and looks out at us with a knowing smile.\nAn old woman lurking in the gloom of the doorway reveals her as a brothel keeper. The picture warns against giving in to temptation and being fleeced for it.', [
    sp(0.37, 0.4, 0.11, 'The knowing look', 'Her glance towards us, as she holds his chin, shows who is really in control of this encounter.'),
    sp(0.14, 0.43, 0.08, 'Figure at the door', 'Barely visible in the shadow, the old woman who runs the house keeps watch on the pair.'),
])

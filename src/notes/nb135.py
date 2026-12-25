# Batch 135: paintings from the National Gallery, London.
M = 'https://www.nationalgallery.org.uk/paintings/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['National Gallery: ' + title, M + slug]])

A('Q26707995', 'jacob-van-ruisdael-a-waterfall-at-the-foot-of-a-hill-near-a-village', 'A Waterfall at the Foot of a Hill, near a Village', 'Water roars over bare rocks while clouds pile up and trees toss on a steep hillside. A flock of sheep crosses a frail wooden bridge, and a church spire shows above the woods.\nJacob van Ruisdael painted this probably between 1665 and 1670. He had turned to wild northern scenery after meeting Allart van Everdingen, who had travelled in Scandinavia and sketched its mountains and falls. Ruisdael himself worked from such examples.', [
    sp(0.61, 0.37, 0.08, 'The church spire', 'Amid the rush of wind and water, the steeple and the distant hill give the only sense of something fixed.'),
    sp(0.65, 0.81, 0.09, 'Falling water', 'The torrent is built up with broken white strokes against dark rock. Its noise and force are almost the subject of the picture.'),
])
A('Q26493058', 'jacob-van-ruisdael-a-road-winding-between-trees-towards-a-distant-cottage', 'A Road winding between Trees towards a Distant Cottage', 'A rutted track curves into a wood and climbs out of sight beneath a great oak. Beyond it, sunlight falls on a small cottage and distant trees under a heavy sky.\nJacob van Ruisdael painted this small panel early in his career, probably between 1645 and 1650. Scenes like this gave town dwellers a calm piece of countryside for their homes. X-rays show that the sunny view beyond the rise was added late.', [
    sp(0.81, 0.67, 0.08, 'The sunlit distance', 'Without this bright glimpse the picture would be far gloomier. It offers the traveller, and the viewer, somewhere to go.'),
    sp(0.49, 0.37, 0.12, 'The oak', 'The dark crown of the oak fills the middle of the panel against the clouds. Ruisdael gave individual trees an unusual amount of character.'),
])
A('Q26705930', 'aelbert-cuyp-a-river-scene-with-distant-windmills', 'A River Scene with Distant Windmills', 'A wide grey sky hangs over a quiet river. Faint windmill sails line the far bank, and a small boat rests among the reeds beside a low sandy shore.\nAelbert Cuyp painted this around 1640 to 1642, when he was about twenty. The narrow range of greys, browns and greens and the low horizon show how closely he was then looking at Jan van Goyen. His later work turned to warm, golden light.', [
    sp(0.22, 0.8, 0.07, 'Windmills', 'The sails are barely sketched, yet they stand clearly against the pale sky and measure out the distance.'),
    sp(0.08, 0.92, 0.06, 'Traps in the water', 'Fishing baskets or eel traps float in the near water, which is almost black. The dark foreground makes the middle distance seem brighter.'),
])
A('Q26706261', 'jan-steen-two-men-and-a-young-woman-making-music-on-a-terrace', 'Two Men and a Young Woman making Music on a Terrace', 'A young woman sits on a tiled terrace and sings from a songbook. One man leans in with a glass of wine, while another squints over the tuning of his lute.\nJan Steen painted this around 1670 to 1675. The men wear old-fashioned clothes like stage costumes of his day. The one with the glass is a familiar comic type, the foolish older suitor, and the young woman clearly pays him no heed.', [
    sp(0.89, 0.48, 0.08, 'The lutenist', 'Wrapped up in his tuning, and it seems the worse for drink, he adds a second comic figure to the scene.'),
    sp(0.81, 0.91, 0.07, 'Wine and oranges', 'A bottle, peel and a basket of fruit lie scattered on the floor. They suggest the party has been going on for a while.'),
])
A('Q26706490', 'jan-both-a-view-on-the-tiber', 'A View on the Tiber', 'Evening sun warms the old walls and houses beside a river. Men gather to play cards on the road, while others work on the roofs or gaze over the hazy landscape.\nJan Both painted this around 1641, probably after returning from Rome to the Netherlands. It seems to show the Ripa Grande, the old river port, mixed from memory and invention. Both became a leading painter of Italian light.', [
    sp(0.39, 0.42, 0.08, 'The tower', 'The tall tower can be recognised as a real Roman landmark, though its windows differ. Much of the building around it is invented.'),
    sp(0.5, 0.77, 0.09, 'Card players', 'The group on the ground gives everyday life to the view. Dutch buyers enjoyed such glimpses of a sunny country many would never see.'),
])
A('Q26707984', 'gerbrand-van-den-eeckhout-rebekah-and-eliezer-at-the-well', 'Rebekah and Eliezer at the Well', "An old man in a rich robe and turban greets a young woman who holds a water jar. Behind him are servants and camels, and behind her sheep, a well and other women.\nGerbrand van den Eeckhout, a pupil of Rembrandt, painted this in 1661. In the Bible story, Abraham's servant Eliezer seeks a wife for Isaac and knows Rebekah is the one when she offers him water unasked.", [
    sp(0.61, 0.55, 0.08, 'The water jar', 'Her simple kindness at the well is the sign Eliezer was looking for. She agrees to travel with him and marry Isaac.'),
    sp(0.19, 0.62, 0.1, 'The retinue', "Camels and servants show the wealth of Abraham's house. The painter balances this crowded side against the plainer world Rebekah is about to leave."),
])
A('Q26708002', 'paulus-potter-a-landscape-with-cows-sheep-and-horses-by-a-barn', 'A Landscape with Cows, Sheep and Horses by a Barn', 'Cows, sheep and horses gather near a thatched barn as late sunlight warms the trees. A wide, clear sky fills the upper half of the panel.\nPaulus Potter painted this in 1651. He was a pioneer of the Dutch picture of farm animals, studied with close attention. The golden light and rolling ground feel Italian, but the cattle are thoroughly Dutch. Potter died in 1654, aged only twenty-nine.', [
    sp(0.65, 0.81, 0.09, 'The cows', 'Potter watched his animals closely, down to one chewing with its eyes shut. Their full udders are ready for the evening milking.'),
    sp(0.27, 0.8, 0.08, 'A full barn', 'Hay fills the barn and cut corn stands in the fields. The signs of plenty speak of the wealth farming brought the country.'),
])
A('Q26708344', 'govert-flinck-self-portrait-aged-24', 'Self-Portrait aged 24', "A young man with reddish curls and a moustache looks out from under a soft dark cap. A gold chain and patterned scarf catch the light against his dark coat.\nGovert Flinck painted himself in 1639, a few years after leaving Rembrandt's studio. The manner is so close to his teacher's that the picture long passed as Rembrandt's own likeness. A false Rembrandt signature had even been painted over Flinck's.", [
    sp(0.9, 0.79, 0.07, 'The hidden signature', "Cleaning in 1926 removed the forged name and uncovered Flinck's signature and the date, low on the background."),
    sp(0.55, 0.62, 0.09, 'Chain and scarf', "These touches of costume are handled in Rembrandt's way. The old-fashioned dress echoes the self-portraits his teacher was then inventing."),
])
A('Q26521214', 'sir-thomas-lawrence-john-julius-angerstein-aged-over-80', 'John Julius Angerstein, aged over 80', "An elderly man with white hair and a ruddy face sits in a fur-collared coat, a sheet of paper under his hand.\nThomas Lawrence painted this in 1824 as his own copy of an earlier portrait, made for George IV. Angerstein was a businessman, philanthropist and collector who had been the painter's friend for over thirty years. After his death, the government bought paintings from his collection to found the National Gallery.", [
    sp(0.28, 0.89, 0.09, 'Pen and paper', 'The hand at work recalls a life spent in finance and public causes, as well as in buying pictures.'),
    sp(0.46, 0.33, 0.1, 'A lively face', 'Lawrence gave the old man bright eyes and fresh colour. The warm, fluid paint made him the most sought-after portraitist of his time.'),
])
A('Q26713464', 'sir-joshua-reynolds-colonel-tarleton', 'Colonel Tarleton', 'A young officer in a green jacket braces one foot on a cannon and fastens his sword, with horses rearing behind him and smoke filling the sky.\nJoshua Reynolds painted this in 1782. Banastre Tarleton, then twenty-seven, had led cavalry in the American War of Independence, where he was known both for daring and for brutality. He later sat in Parliament, where he defended the slave trade.', [
    sp(0.75, 0.78, 0.09, 'The pose', 'The raised foot gives a sense of action caught mid-movement. Reynolds borrowed it from older art, including an ancient statue of Hermes.'),
    sp(0.23, 0.3, 0.1, 'The horses', 'Tarleton has dismounted only for a moment before changing horses. Their tossing heads bring the noise of battle close.'),
])
A('Q26492462', 'adam-elsheimer-the-baptism-of-christ', 'The Baptism of Christ', 'Christ bends in the river as John the Baptist pours water over him. Angels bear a red robe, and overhead the sky opens among cherubs above a deep blue landscape.\nAdam Elsheimer painted this around 1599, probably in Venice, where Tintoretto and Veronese left their mark on him. Though only about 28 centimetres high, the picture has the grandeur of an altarpiece. He painted it on copper.', [
    sp(0.61, 0.45, 0.09, 'The red robe', "An angel holds a cloth whose colour stands for Christ's divine kingship. It is the strongest note of colour in the picture."),
    sp(0.47, 0.09, 0.08, 'Heaven opens', 'God the Father appears among cherubs and the Holy Spirit descends as a dove, as the Gospels describe the moment.'),
])
A('Q26492626', 'dirck-santvoort-portrait-of-geertruyt-spiegel-with-a-finch', 'Geertruyt Spiegel with a Finch', "A small girl with round cheeks looks out in all her finery, while a finch perches on her hand and pecks at her finger.\nDirck Santvoort painted this in 1639, when Geertruyt was about four. It was one of five portraits of the daughters of an Amsterdam family, each standing for one of the senses. Santvoort specialised in portraits of children and moved in Rembrandt's circle.", [
    sp(0.14, 0.44, 0.08, 'The finch', 'The pecking bird makes Geertruyt stand for touch. Her sisters were given fruit, a recorder, a mirror and flowers for the other senses.'),
    sp(0.5, 0.45, 0.09, 'Gold and pearls', "Jewels and rich cloth show the family's wealth. Young children of such households were dressed much like adults for their portraits."),
])
A('Q24953164', 'ferdinand-bol-a-lady-with-a-fan', 'A Lady with a Fan', "A young woman in a dark dress with a broad sheer collar holds a folded fan and rests her other hand on a ledge.\nFerdinand Bol painted this in 1643, soon after leaving Rembrandt's studio. The sitter is unknown. Her fine clothes and large pearl suggest a wealthy Amsterdam family, and the lack of a wedding ring that she was not yet married. The pose follows a self-portrait by Rembrandt.", [
    sp(0.12, 0.77, 0.08, 'The fan', 'Bol changed its angle as he worked, so that it seems to reach out towards the viewer.'),
    sp(0.55, 0.88, 0.08, 'Hand on the ledge', "The hand and arm on the sill help break down the barrier between the sitter's space and ours."),
])
A('Q26692201', 'johann-liss-judith-in-the-tent-of-holofernes', 'Judith in the Tent of Holofernes', 'Judith turns to look over her bare shoulder as she places a severed head in a sack held by her maid. The headless body of the general sprawls towards us.\nJohann Liss painted this in the mid to later 1620s. In the biblical story, Judith saves her besieged town by winning the trust of the enemy commander and killing him after he has drunk heavily. The stark lighting recalls Caravaggio.', [
    sp(0.48, 0.23, 0.09, 'A direct look', 'Judith meets our eyes with flushed cheeks, fresh from the deed. The glance draws the viewer into the tent as a witness.'),
    sp(0.8, 0.6, 0.1, 'Silk and linen', 'The rich folds of white and gold are painted with great relish, in startling contrast to the violence below.'),
])
A('Q119012206', 'thomas-gainsborough-margaret-gainsborough-holding-a-theorbo', 'Margaret Gainsborough holding a Theorbo', 'A young woman with high-piled powdered hair looks aside as she plays a large lute, sketched in loose lines over a warm brown ground.\nThomas Gainsborough painted his younger daughter Margaret around 1777, when she was in her mid-twenties. The picture was left unfinished. Margaret was the more musical of his two daughters. She never married and spent much of her life caring for her sister.', [
    sp(0.72, 0.6, 0.1, 'The theorbo', 'The instrument is only outlined in dark paint. It shows how the painter set down a picture before working it up.'),
    sp(0.53, 0.17, 0.1, 'Hair and face', 'The head is far more finished than the rest, with light, feathery strokes. The effect is intimate and strikingly modern.'),
])
A('Q119019453', 'sir-thomas-lawrence-the-hon-peniston-lamb', 'The Hon. Peniston Lamb', "A young man in a dark red coat turns from deep shadow to look out under a raised eyebrow, his white cravat and powdered hair catching the light.\nThomas Lawrence painted this around 1790, when he was about twenty-one and the sitter about twenty. Lamb, eldest son of the first Viscount Melbourne, became a Member of Parliament and died of tuberculosis in 1805. Lawrence's quick brushwork gives the portrait great dash.", [
    sp(0.45, 0.57, 0.09, 'The cravat', 'Loosely knotted and painted in rapid white strokes, it adds to the air of stylish informality.'),
    sp(0.47, 0.32, 0.11, 'The gaze', 'The head is turned so that one eye falls at the very centre of the canvas, which helps to hold our attention.'),
])
A('Q21265701', 'philips-koninck-an-extensive-landscape-with-a-road-by-a-river', 'An Extensive Landscape with a Road by a River', 'Flat country stretches to a far horizon under banks of white cloud. Bands of hedges, fields and water lead back, and a path winds in past small figures and a ruin.\nPhilips Koninck painted this large canvas in 1655. He was known for sweeping panoramas of this kind, with no upright frame at the sides. The place has not been identified and may well be imaginary.', [
    sp(0.25, 0.8, 0.07, 'The walker', 'The figure on the road is the sharpest point in the landscape, and the ground around him is painted in the most detail, much as the eye would see it.'),
    sp(0.91, 0.81, 0.06, 'The ruin', 'A broken building at the edge gives the eye a place to pause before it travels out across the plain.'),
])
A('Q18685963', 'hans-baldung-grien-portrait-of-a-man', 'Portrait of a Man', 'An older man with a grey beard stands against a strong blue ground, in a fur-collared coat, a jewelled cap and gold chains. The date 1514 is written above his head.\nHans Baldung Grien, a gifted follower of Dürer, painted this. A false Dürer monogram was once added and later removed. The man is unnamed, but his badges show that he belonged to select noble societies.', [
    sp(0.46, 0.83, 0.1, 'Badges on the chain', 'One shows the Virgin and Child on a crescent moon, for the Order of the Swan. Another, a falcon and fish, was the sign of a jousting society in Swabia.'),
    sp(0.29, 0.35, 0.07, 'Cap jewel', 'The ornament pinned by his ear is another mark of rank. Such details told viewers as much as a name would.'),
])
A('Q26700469', 'jozef-israels-fishermen-carrying-a-drowned-man', 'Fishermen carrying a Drowned Man', 'A dark procession crosses the windswept dunes. Fishermen carry a dead man, and ahead of them walks a woman with two children. Behind, the grey sea breaks under a pale sky.\nJozef Israëls painted this probably in 1861, after making studies in the fishing village of Zandvoort. Its great size, usual for scenes from history, and its quiet grief won him a reputation in France and England.', [
    sp(0.46, 0.45, 0.1, 'The body', 'The dead man is half hidden among the bearers. Israëls shows the weight of the loss without theatrical gestures.'),
    sp(0.24, 0.66, 0.11, 'Widow and children', 'The woman, probably his wife, leads her children forward. The girl looks down while the boy turns to meet our eyes.'),
])

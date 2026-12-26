# Batch 149: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q18763358', 'Maritge Claesdr. Vooght', 'An older woman in black, with a broad white ruff and cap, looks calmly out while holding a small bound book.\nFrans Hals painted her in 1639. She was the wife of Pieter Jacobsz Olycan, a leading Haarlem citizen. Her black silk and fur-trimmed cloak are sober, but plainly costly.', [
    sp(0.476, 0.282, 0.11, 'Her face', 'A steady, shrewd gaze meets the viewer from under the white cap.'),
    sp(0.501, 0.449, 0.13, 'The ruff', 'The great pleated collar is painted as a single bright wheel.'),
    sp(0.276, 0.92, 0.075, 'The book', 'Her hand holds a small volume fitted with metal clasps.'),
], 'https://en.wikipedia.org/wiki/Maritge_Claesdr._Voogt')
A('Q19857342', 'Julia, Lady Peel', 'A dark-haired woman in white satin and fur looks out from beneath a huge hat with red plumes.\nThomas Lawrence showed this portrait at the Royal Academy in 1827. Julia Peel was married to Sir Robert Peel, later prime minister, and was in her early thirties when she sat. The effect is bold.', [
    sp(0.504, 0.146, 0.12, 'The hat', 'Red feathers tumble from the dark brim and frame her face.'),
    sp(0.518, 0.303, 0.09, 'Her face', 'Large eyes and red lips stand out against pale skin.'),
    sp(0.504, 0.793, 0.1, 'Bracelets', 'Jewelled gold bands glint on her wrist against the white satin.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Julia,_Lady_Peel')
A('Q17561117', 'Jeremias de Decker', 'A man in a tall black hat and white collar looks out of deep shadow.\nRembrandt painted this small panel in 1655. The sitter was a poet, and the plain dark clothes leave the warm light to fall on his face alone. The painting is very quiet and simple, with almost nothing to distract from the man himself.', [
    sp(0.424, 0.407, 0.11, 'The face', 'Ruddy, thick paint picks out a tired and thoughtful expression.'),
    sp(0.384, 0.543, 0.09, 'The collar', 'One sharp patch of white at the neck breaks the darkness.'),
    sp(0.437, 0.157, 0.12, 'The hat', 'Its tall dark crown almost disappears into the shadowy background.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Jeremias_de_Dekker')
A('Q21518246', 'Head of Christ', 'A bearded man with long dark hair tilts his head and looks down gently.\nRembrandt or his workshop painted this around 1648, one of about a dozen similar heads of Christ, perhaps meant for private devotion. It passed through private hands until Louvre Abu Dhabi bought it in 2019. The mood is hushed.', [
    sp(0.429, 0.397, 0.14, 'The face', 'Soft light models a young, quiet and very human face.'),
    sp(0.584, 0.292, 0.1, 'Long hair', 'Long dark locks of hair fall loosely down to the shoulders.'),
    sp(0.195, 0.845, 0.1, 'His hands', 'Held close to the chest, they seem to suggest quiet prayer.'),
], 'https://en.wikipedia.org/wiki/Head_of_Christ_(Rembrandt,_Abu_Dhabi)')
A('Q21520257', 'Saint Bartholomew', 'A bearded man in a brown robe sits lost in thought, holding a broad knife.\nRembrandt painted this in 1657. The knife identifies him as the apostle Bartholomew, who by tradition was flayed, but he looks like an ordinary man caught in a moment of doubt. The paint is broad and rough.', [
    sp(0.451, 0.23, 0.1, 'The face', 'A furrowed brow and sideways glance suggest a troubled mind.'),
    sp(0.644, 0.647, 0.08, 'The knife', 'The pale blade is the sign of how he would die.'),
    sp(0.412, 0.657, 0.08, 'His hands', 'Roughly painted fingers grip the handle of the blade quite loosely.'),
], 'https://en.wikipedia.org/wiki/Saint_Bartholomew_(Rembrandt)')
A('Q28020627', 'Portsmouth Harbour', 'A ship under sail heads out past a town across a choppy sea.\nClarkson Stanfield painted this in 1831 for King William IV, who had admired his work the year before. It was shown at the Royal Academy in 1832, with the church, towers and batteries of Portsmouth along the shore.', [
    sp(0.203, 0.53, 0.09, 'The frigate', 'Full white sails carry the ship out of the harbour.'),
    sp(0.631, 0.592, 0.08, 'The town', 'A church tower and a dome rise up above the harbour defences.'),
    sp(0.214, 0.779, 0.07, 'A rowing boat', 'People crowd a small boat that pitches in the waves.'),
], 'https://en.wikipedia.org/wiki/Portsmouth_Harbour_(painting)')
A('Q28049840', 'Sidney Herbert', "A young man in a dark coat stands easily in open country, holding a riding crop.\nFrancis Grant painted him in 1847. Herbert was later Secretary at War as the Crimean War began, and became a strong backer of Florence Nightingale's reforms of army medicine. The sky behind is heavy, which makes the face stand out.", [
    sp(0.482, 0.198, 0.11, 'His face', 'He looks aside, calm and self-assured, under a clouded sky.'),
    sp(0.268, 0.803, 0.09, 'Pale glove', 'A light glove and cane add an air of casual elegance.'),
    sp(0.161, 0.835, 0.08, 'Distant hills', 'A low, dim landscape of hills stretches away behind him.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Sidney_Herbert')
A('Q28050123', 'Leopold McClintock', "A man in a pale hooded jacket stands against a polar sea with a gun over his shoulder.\nStephen Pearce painted this in 1859. McClintock, an Irish naval officer, had just led the search that uncovered the fate of John Franklin's lost Arctic expedition. His ship, the Fox, lies behind him.", [
    sp(0.507, 0.261, 0.1, 'The explorer', 'Dark whiskers and a level gaze suggest a life of hard experience.'),
    sp(0.28, 0.48, 0.09, 'The gun', 'He carries it over his shoulder as part of his sledging kit.'),
    sp(0.92, 0.845, 0.07, 'The Fox', 'His small ship waits far off among the floating polar ice.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Leopold_McClintock')
A('Q28048732', 'John Philip Kemble as Cato', "An actor in Roman dress sits in a great chair beneath a looped golden curtain.\nThomas Lawrence painted John Philip Kemble in 1812 as Cato, the stern Roman hero of Joseph Addison's play. The huge canvas turns a stage role into something close to a history painting. He holds himself very still.", [
    sp(0.597, 0.386, 0.09, 'Kemble', 'He stares ahead with the grave resolve of the Roman statesman.'),
    sp(0.566, 0.616, 0.12, 'White robes', 'Broad folds of pale cloth catch the strong light of the stage.'),
    sp(0.413, 0.897, 0.09, 'Sandalled feet', 'His feet rest on a red cushion in front of the great chair.'),
], 'https://en.wikipedia.org/wiki/John_Philip_Kemble_as_Cato')
A('Q28047589', 'Flora MacDonald', 'A young woman in a blue gown sits with folded hands before a rocky shore at sunset.\nRichard Wilson painted this in 1747. Flora MacDonald had helped Charles Edward Stuart escape after the rising of 1745, and sat for the portrait shortly after her release from the Tower of London.', [
    sp(0.497, 0.261, 0.09, 'Her face', 'A composed, direct look gives very little of her feelings away.'),
    sp(0.196, 0.543, 0.08, 'Setting sun', 'The low sun and a boat on the water recall her famous crossing.'),
    sp(0.497, 0.73, 0.09, 'Folded hands', 'They rest quietly in the lap of the blue silk.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Flora_MacDonald')
A('Q28048380', 'Sir Francis Burdett', "A slim young man in black stands full length beside a column under a dark sky.\nThomas Lawrence began this in 1793, around Burdett's marriage to Sophia Coutts, and it was probably finished by another painter. Burdett became a long-serving radical MP who spoke up for traditional British rights. The setting is grand and theatrical.", [
    sp(0.56, 0.22, 0.12, 'The young radical', 'He turns his head toward the viewer with an intent expression.'),
    sp(0.86, 0.323, 0.14, 'Scroll', 'His hand rests on a sheaf of papers spread over the column.'),
    sp(0.9, 0.16, 0.1, 'Carved head', 'A bearded king in stone looks down beside the curtain.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Sir_Francis_Burdett_(Lawrence)')
A('Q28048408', 'Lord Hawkesbury', 'A young man with powdered hair stands before a blazing red curtain.\nThomas Lawrence painted him in 1796, when he was in his mid-twenties. As Earl of Liverpool he later became prime minister. His combative stance may echo the Athenian orator Demosthenes. The colour behind him adds to the sense of energy.', [
    sp(0.494, 0.23, 0.11, 'The stare', 'A hard, direct look suggests a young and very confident debater.'),
    sp(0.184, 0.877, 0.11, 'Writing things', 'Inkwells and rolled papers mark out a man of business.'),
    sp(0.677, 0.866, 0.08, 'His hand', 'It holds a paper as if he has just been reading.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lord_Hawkesbury')
A('Q28048678', 'Lord Castlereagh', 'A man in a fur-collared coat looks steadily out from a dark background.\nThomas Lawrence painted him in 1809, when he was Secretary of War. That year the Walcheren expedition he oversaw failed, he resigned, and he fought a duel with his rival George Canning. A newspaper critic savaged the picture in 1810.', [
    sp(0.477, 0.282, 0.11, 'His face', 'Cool, level eyes reveal very little of what the man is thinking.'),
    sp(0.477, 0.511, 0.1, 'White cravat', 'Crisp white linen at the throat brings light up to the face.'),
    sp(0.402, 0.668, 0.12, 'Fur collar', 'Thick, soft brushwork in the dark fur sets off the pale skin.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lord_Castlereagh')
A('Q28031147', 'Princess Alexandra of Denmark', 'A young woman in a billowing white gown with blue ribbons turns toward the viewer.\nFranz Xaver Winterhalter painted this in 1864 for Queen Victoria, the year after Alexandra came to Britain to marry the future Edward VII. She stands against a plain misty background. The result is light, airy and graceful.', [
    sp(0.504, 0.23, 0.11, 'Her face', 'A wreath of pink roses crowns the long curls of her hair.'),
    sp(0.637, 0.48, 0.1, 'Blue ribbons', 'Bright blue satin bows stand out clearly against the white gown.'),
    sp(0.444, 0.751, 0.14, 'The skirt', 'Clouds of pale fabric fill the lower part of the picture.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Alexandra_of_Denmark_(Winterhalter)')
A('Q28037422', 'George III', 'A young king stands in gold and ermine beside a column and a crimson curtain.\nAllan Ramsay, Principal Painter in Ordinary, finished this state portrait by March 1762. George III wears his coronation robes, and the picture set the official image of the new reign. Every surface speaks of rank.', [
    sp(0.541, 0.25, 0.1, 'The king', 'He turns his head to one side with an easy, youthful dignity.'),
    sp(0.318, 0.47, 0.1, 'Ermine', 'White ermine fur spotted with black covers his shoulders and arms.'),
    sp(0.462, 0.626, 0.1, 'Gold dress', 'Rich embroidered gold catches the light all the way to the knee.'),
], 'https://en.wikipedia.org/wiki/Coronation_portraits_of_George_III_and_Charlotte')
A('Q3842690', 'Madonna della Vallicella', 'Angels and cherubs crowd round an oval picture of the Virgin and Child.\nPeter Paul Rubens made this for the high altar of the Chiesa Nuova in Rome around 1606 to 1608. A first version on canvas caught too much glare, so he painted the altarpiece again on slate. The whole surface glows.', [
    sp(0.512, 0.25, 0.14, 'The image', 'The Virgin and Child appear within a gilded oval frame.'),
    sp(0.318, 0.094, 0.14, 'Cherubs', 'Plump winged children tumble all about the frame in golden light.'),
    sp(0.212, 0.762, 0.16, 'Adoring angels', 'Figures in richly coloured robes gaze upward in wonder from below.'),
], 'https://en.wikipedia.org/wiki/Madonna_della_Vallicella')
A('Q3937596', 'Lucas Cranach the Elder', "An old man with a long white beard frowns slightly from a blue background.\nLucas Cranach the Younger painted his father in 1550, aged seventy-seven according to the lettering. The panel entered the Uffizi as the old painter's self-portrait, and was only later given to his son. The plain ground keeps all attention on him.", [
    sp(0.438, 0.209, 0.1, 'The gaze', 'A sharp, deeply lined face dominates the whole of the picture.'),
    sp(0.438, 0.397, 0.12, 'The beard', 'Fine strokes pick out the white hair almost one by one.'),
    sp(0.74, 0.05, 0.045, 'Lettering', "The painted inscription records the sitter's age and the year."),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lucas_Cranach_the_Elder')
A('Q29654644', 'Louis Philippe I', "A king in uniform stands full length in a splendid palace gallery, one hand on a plan.\nFranz Xaver Winterhalter painted this in 1841 to mark the king's restoration of Versailles as a museum of history. The statuette of Joan of Arc beside him was made by his daughter Marie.", [
    sp(0.532, 0.23, 0.11, 'The king', 'He stands at ease in the uniform of a major general.'),
    sp(0.91, 0.449, 0.08, 'Joan of Arc', 'A small white marble statue honours the work of his daughter.'),
    sp(0.774, 0.689, 0.11, 'The plans', 'His hand rests on large drawings for the new history museum.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Louis_Philippe_I_(Winterhalter)')
A('Q30057367', 'Syon House from Kew', "The Thames curves through parkland under a wide evening sky.\nRichard Wilson painted this around 1761, seen from Kew Gardens, with the Duke of Northumberland's Syon House across the water. The warm light and calm composition owe much to Claude Lorrain and give the river an Italian air. It is a calm scene.", [
    sp(0.854, 0.74, 0.07, 'Syon House', 'The great house sits low and pale among the trees.'),
    sp(0.753, 0.335, 0.18, 'Tall trees', 'A dark group of trunks frames the view on the right.'),
    sp(0.366, 0.865, 0.1, 'Strollers', 'Small figures rest and walk about on the sunny grassy bank.'),
], 'https://en.wikipedia.org/wiki/Syon_House_from_Richmond_Gardens')
A('Q52211632', 'Benjamin Disraeli', 'A dark-haired man with a curl on his forehead looks to one side.\nFrancis Grant painted Disraeli around 1852, the year he became Chancellor of the Exchequer. He later became prime minister. The portrait hangs at Hughenden Manor, which was his home. The plain background and black clothes keep everything on the face.', [
    sp(0.517, 0.282, 0.12, 'His face', 'A thoughtful and rather guarded look is turned away from the viewer.'),
    sp(0.543, 0.157, 0.09, 'The curl', 'A single dark ringlet of hair falls forward on his forehead.'),
    sp(0.491, 0.511, 0.11, 'Black cravat', 'A large, soft black knot sits just above the dark coat.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Benjamin_Disraeli_(Grant)')
A('Q52240025', 'Frances Anne Vane', 'A young woman in white satin sits before a rich red drapery.\nThomas Lawrence painted Frances Vane in 1818, when she was about eighteen and becoming engaged to Sir Charles Stewart, later Marquess of Londonderry. She became a famous political hostess. The paint is quick and fluent, full of the confidence that made the painter famous.', [
    sp(0.499, 0.303, 0.12, 'Her face', 'Dark piled curls frame a clear, fresh and very lively expression.'),
    sp(0.474, 0.699, 0.11, 'White satin', 'Quick white highlights make the folds of the satin fabric shimmer.'),
    sp(0.661, 0.908, 0.09, 'Keys and chain', 'Small keys hang from the end of the long thin gold chain.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Frances_Vane')
A('Q48757613', 'Pauline Hübner', 'A young woman in dark velvet sits beside a table with a small dog at her feet.\nJulius Hübner painted his new wife, born Pauline Bendemann, in 1829, soon after they married. The picture is a fine example of the careful, clear style of the Düsseldorf school. The room is rich and still.', [
    sp(0.489, 0.25, 0.09, 'Pauline', 'She looks up calmly from the small task she has in hand.'),
    sp(0.835, 0.793, 0.09, 'The dog', 'A black and white spaniel gazes up attentively toward its mistress.'),
    sp(0.241, 0.23, 0.08, 'Red lily', 'A bright flower stands in a glass on the table.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Pauline_H%C3%BCbner')
A('Q50328284', 'Princess Amalie Auguste of Bavaria', 'A young woman in a yellow gown stands on a terrace stair above a mountain lake.\nJoseph Karl Stieler painted this in 1823, probably to mark her marriage the previous November to John of Saxony, who later became king. Behind her lie Lake Tegernsee and the Bavarian hills. The colours are clear.', [
    sp(0.564, 0.188, 0.11, 'The princess', 'Her dark curls are pinned high in the fashion of the day.'),
    sp(0.646, 0.605, 0.14, 'Yellow dress', 'The high-waisted gown has a deep, richly embroidered border at the hem.'),
    sp(0.199, 0.417, 0.14, 'The lake', 'Calm water and blue hills open out beyond the stone balustrade.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Amalie_Auguste_of_Bavaria')
A('Q6106766', 'Nicholas Kratzer', 'A man in a black cap works among scientific instruments at his table.\nHans Holbein the Younger painted Kratzer, an astronomer and friend of Thomas More, in 1528. He holds a half-finished sundial with many faces, and more dials hang on the shelves behind. Every object is painted with care.', [
    sp(0.558, 0.25, 0.1, 'Kratzer', 'He pauses and looks aside, as though working something out.'),
    sp(0.757, 0.789, 0.09, 'The sundial', 'Lines for telling the hour are marked on each face.'),
    sp(0.85, 0.146, 0.1, 'Instruments', 'Fine measuring tools hang on the wall, painted with great precision.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Nicolaus_Kratzer')
A('Q6494684', 'Last Supper', "Men in sixteenth-century dress sit round a table in a grand coffered hall.\nLucas Cranach the Younger painted this altarpiece for Dessau in 1565. Christ's apostles are shown as leaders of the Reformation, with Prince Joachim of Anhalt kneeling in front and Judas in yellow on the near side. The hall is drawn in deep perspective.", [
    sp(0.515, 0.543, 0.08, 'Christ', 'He sits at the very centre of the long, crowded supper table.'),
    sp(0.172, 0.835, 0.11, 'The kneeling prince', 'A bearded man in black clothes kneels and prays in the foreground.'),
    sp(0.819, 0.793, 0.09, 'The cup bearer', 'A finely dressed young man pours and serves the wine to guests.'),
], 'https://en.wikipedia.org/wiki/Last_Supper_(Cranach)')

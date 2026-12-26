# Batch 150: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q17343191', 'King William I of the Netherlands', "A king in uniform and an ermine-lined red robe stands full length beside a draped table.\nJoseph Paelinck painted this in Brussels in 1819. William had returned from exile in 1813 and been made king the following year. He points to a map of Java, and the picture was sent to hang in the Governor's Palace there.", [
    sp(0.491, 0.209, 0.12, 'The king', 'He looks out steadily, head held high above a stiff military collar.'),
    sp(0.209, 0.49, 0.09, 'The map', 'His finger rests on the table where the island of Java is shown.'),
    sp(0.813, 0.918, 0.12, 'Ermine', 'The white lining of the robe spills in heavy folds across the carpet.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_William_I_of_the_Netherlands')
A('Q19365078', 'Baertje Martens', 'A woman in a white cap and ruff sits with her hands folded, looking out with a slight smile.\nRembrandt painted her on an oak panel in 1640. The picture is a partner to his portrait of Herman Doomer, now in New York. It was later bought in Paris for Catherine the Great of Russia.', [
    sp(0.516, 0.344, 0.11, 'Her face', 'Soft light models a gentle, alert expression under the close white cap.'),
    sp(0.53, 0.532, 0.12, 'The ruff', 'Fine pleats of linen catch the light and frame her chin.'),
    sp(0.46, 0.92, 0.075, 'Folded hands', 'Her hands rest together quietly at the lower edge of the picture.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Baertje_Martens')
A('Q17854522', 'Smiling Fishergirl', 'A smiling girl sits among the dunes with a wooden tub of herrings on her lap.\nFrans Hals painted this in the early 1630s, one of his lively studies of young people by the shore. She holds a fish in her right hand, with the sea to one side and grey clouds rolling overhead.', [
    sp(0.449, 0.449, 0.11, 'The smile', 'Quick strokes catch her ruddy cheeks and the sideways, friendly glance.'),
    sp(0.611, 0.751, 0.08, 'Herring', 'The silvery fish in her hand is painted with a few flicks.'),
    sp(0.773, 0.136, 0.1, 'Birds', 'Dark shapes wheel across the clouded sky above the dunes.'),
], 'https://en.wikipedia.org/wiki/Smiling_Fishergirl')
A('Q17434116', 'Pieter Tjarck', 'A man in a wide black hat leans over the back of a chair, holding a pink rose.\nFrans Hals painted Pieter Tjarck around 1638, inside a painted oval frame. A companion portrait shows his wife, Maria Larp. The easy, sideways pose was something of a speciality of Hals. He looks relaxed.', [
    sp(0.488, 0.397, 0.1, 'Moustache and beard', 'Fine flicks of paint make the reddish whiskers bristle with life.'),
    sp(0.715, 0.81, 0.08, 'The rose', 'A single soft pink bloom stands out against all the black clothing.'),
    sp(0.283, 0.553, 0.11, 'White collar', 'Broad, loose strokes build up the layers of pleated linen.'),
], 'https://en.wikipedia.org/wiki/Pieter_Tjarck')
A('Q17564400', 'Man in a Yellowish-Grey Jacket', "A young man in a floppy black hat sits turned sideways and looks round with a smile.\nFrans Hals painted this very small oak panel in 1633. The sitter's name is not known, and it was probably made as a pair with a portrait of a man in a black jacket.", [
    sp(0.403, 0.397, 0.11, 'The face', 'A raised eyebrow and curled moustache give him an amused air.'),
    sp(0.338, 0.605, 0.1, 'Lace collar', 'Sharp dabs of white suggest the pattern without drawing every thread.'),
    sp(0.39, 0.814, 0.14, 'The jacket', 'Long, angular strokes of yellow and grey are left boldly visible.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Man_in_a_Yellowish-Gray_Jacket')
A('Q17815340', 'Anna van der Aar', 'An older woman in a white cap and great ruff lays a hand on her breast within a painted oval.\nFrans Hals painted this tiny panel in 1626. Anna van der Aar was about fifty and married to the writer Petrus Scriverius, whose portrait forms the other half of the pair.', [
    sp(0.462, 0.397, 0.11, 'Her face', 'Calm, level eyes look out from under the neat white cap.'),
    sp(0.531, 0.511, 0.1, 'The ruff', 'A broad pleated collar separates her head from the dark dress.'),
    sp(0.35, 0.751, 0.09, 'Her hand', 'A ringed hand rests against the gold embroidery of the black gown.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Anna_van_der_Aar')
A('Q28048798', 'Sir Francis Chantrey', 'A man in a dark cloak sits with one hand on a carved marble head.\nThomas Phillips painted the sculptor Francis Chantrey in 1818. Chantrey holds a modelling tool, the mark of his craft, and a small statue of Lady Louisa Russell, one of his works, stands in the shadows behind.', [
    sp(0.506, 0.24, 0.11, 'Chantrey', 'He turns his eyes aside, as though weighing up a model.'),
    sp(0.745, 0.887, 0.08, 'Modelling tool', "The sculptor's tool is held loosely in his resting right hand."),
    sp(0.11, 0.585, 0.09, 'The statuette', 'A little figure in the dark recalls one of his best loved carvings.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Francis_Leggatt_Chantrey')
A('Q28044997', 'Sir Christopher Wren', "An elderly man in a long wig and dark coat sits beside a table of drawings.\nGodfrey Kneller painted the architect in 1711, when Wren was seventy-nine and his great cathedral of St Paul's was nearly finished. His hand rests on a plan of the building and holds a pair of compasses.", [
    sp(0.5, 0.25, 0.1, 'Wren', 'A long grey wig frames a shrewd and still vigorous face.'),
    sp(0.239, 0.668, 0.09, 'The plan', "His drawing of St Paul's lies ready under his resting hand."),
    sp(0.12, 0.073, 0.08, 'Lettering', "Gold writing in the corner records the sitter's name and office."),
], 'https://en.wikipedia.org/wiki/Portrait_of_Sir_Christopher_Wren')
A('Q28048086', 'Earl Cornwallis', 'A man in a bright red coat looks out from a painted oval.\nThomas Gainsborough painted this in 1783, the year the peace ending the American War was confirmed. Cornwallis had surrendered at Yorktown two years earlier. A second version was later made for the Prince of Wales. He was about forty.', [
    sp(0.483, 0.282, 0.12, 'The face', 'Fresh, feathery brushwork gives the general a ruddy, open look.'),
    sp(0.407, 0.73, 0.14, 'Red coat', 'The scarlet uniform fills the lower half with warm colour.'),
    sp(0.254, 0.045, 0.035, 'Name and date', 'Gold letters along the top identify the sitter and the year.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lord_Cornwallis')
A('Q28017904', 'The Marriage of Princess Louise', "A crowded chapel watches as a bride in white stands before the altar.\nSydney Prior Hall painted this in 1878 and 1879, recording the wedding of Queen Victoria's daughter Louise to the Marquess of Lorne at Windsor in 1871. It was a rare match between a monarch's daughter and a subject.", [
    sp(0.447, 0.459, 0.08, 'The bride', 'Her white gown and veil draw the eye through the dim chapel.'),
    sp(0.427, 0.66, 0.12, 'Bridesmaids', 'A cluster of pale dresses spreads out behind the couple.'),
    sp(0.254, 0.201, 0.12, 'Stained glass', 'Tall windows and carved stonework rise above the whole gathering.'),
], 'https://en.wikipedia.org/wiki/The_Marriage_of_Princess_Louise')
A('Q28028945', 'King William IV', "A white-haired king stands full length in the flowing robes of the Order of the Garter.\nSir Martin Archer Shee painted this in 1833. William's hand rests on a sword beside the crown, and Windsor Castle appears in the distance. It was shown in 1834 and remains in the Royal Collection.", [
    sp(0.503, 0.271, 0.12, 'The king', 'His face is turned slightly aside with a confident expression.'),
    sp(0.255, 0.803, 0.1, 'The sword', 'The long blade and red scabbard lead the eye down the robes.'),
    sp(0.859, 0.616, 0.12, 'Windsor', "The castle's towers stand far off beyond the stone archway."),
], 'https://en.wikipedia.org/wiki/Portrait_of_William_IV_(Archer_Shee)')
A('Q28034895', 'The Wedding of Princess Louise of Wales', 'Guests in their finery fill a chapel hung with palms and flowers for a royal wedding.\nSydney Prior Hall painted this in 1890 for Queen Victoria. It shows her granddaughter Louise marrying Alexander Duff, soon Duke of Fife, in the private chapel at Buckingham Palace in July 1889. Palms frame the scene.', [
    sp(0.498, 0.582, 0.07, 'The Queen', 'Victoria, in black with a white veil, stands among the guests.'),
    sp(0.681, 0.595, 0.07, 'The bride', 'Louise in white is picked out beside the clergy in scarlet.'),
    sp(0.183, 0.84, 0.14, 'Palms and lilies', 'Potted greenery and white flowers crowd the foreground of the chapel.'),
], 'https://en.wikipedia.org/wiki/The_Marriage_of_Princess_Louise_of_Wales_with_the_Duke_of_Fife')
A('Q28048793', 'Sir Stamford Raffles', 'A man in a black coat sits at a table holding a paper, with carved figures behind him.\nGeorge Francis Joseph painted Raffles in 1817, while he was in England publishing his History of Java. A colonial official later credited with founding Singapore, he is surrounded by Javanese objects he had collected.', [
    sp(0.446, 0.261, 0.1, 'Raffles', 'He meets the viewer with a direct and purposeful look.'),
    sp(0.095, 0.37, 0.09, 'Javanese carving', 'A stone figure from Java stands on its plinth in the shadows.'),
    sp(0.527, 0.626, 0.09, 'The papers', 'A sheet in his hand and quills nearby suggest the busy author.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Stamford_Raffles')
A('Q3842768', 'Virgin and Child with Saints Catherine and Barbara', 'The Virgin sits enthroned with her child while two saints kneel and two angels hold a crown.\nThe unknown Antwerp painter called the Master of Hoogstraeten made this around 1520. It borrows its calm, balanced design from Hans Memling, and was once thought to be by Hugo van der Goes.', [
    sp(0.515, 0.48, 0.09, 'Mother and child', 'Mary holds the infant as he reaches toward the saint beside him.'),
    sp(0.85, 0.657, 0.1, 'Saint Barbara', 'She reads quietly from an open book spread across her lap.'),
    sp(0.489, 0.188, 0.14, 'Angels', 'Two winged figures in orange and pink bring the crown from above.'),
], 'https://en.wikipedia.org/wiki/Madonna_and_Child_with_Saint_Catherine_of_Alexandria_and_Saint_Barbara')
A('Q29919892', 'King Ludwig I of Bavaria', 'A king in white and crimson coronation robes stands before a gilded throne.\nJoseph Karl Stieler painted Ludwig I in 1826. Beside him lie the Bavarian crown and a copy of the constitution of 1818, so that the picture speaks of lawful rule as well as splendour. The painting hangs in Munich.', [
    sp(0.545, 0.219, 0.09, 'Ludwig', 'He looks out with a lively face above the deep ermine cape.'),
    sp(0.268, 0.417, 0.08, 'The crown', 'The royal crown rests on a cushion close to his hand.'),
    sp(0.715, 0.73, 0.12, 'Gold embroidery', 'Rich gilt patterns run down the length of the heavy robe.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Ludwig_I_of_Bavaria')
A('Q53628166', 'Portrait of a Young Gentleman', "A young man with long reddish hair wears a wide lace collar and pale gloves.\nPainted around 1635, this was sold in London in 2016 as by someone in Rembrandt's circle. The dealer Jan Six bought it, believing from the lacework that it was Rembrandt's own. It is not yet officially catalogued as his.", [
    sp(0.5, 0.219, 0.11, 'The face', 'Fresh, smooth paint gives him a candid and youthful look.'),
    sp(0.446, 0.417, 0.14, 'The lace', 'Every scalloped edge of the collar is built up with remarkable care.'),
    sp(0.77, 0.856, 0.09, 'The glove', 'A soft leather glove is worn on the hand at his side.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Young_Gentleman')
A('Q49873763', 'Francis Rawdon', 'A young officer in a red coat stands in a wooded landscape, leaning on a cane.\nThomas Gainsborough painted this in 1784. Rawdon, an Anglo-Irish soldier and politician, had it made so that he and Lord Cornwallis could exchange portraits. That year Gainsborough broke with the Royal Academy after a quarrel over hanging.', [
    sp(0.536, 0.24, 0.12, 'His face', 'He lifts his chin and looks off with an assured air.'),
    sp(0.239, 0.626, 0.09, 'The cane', 'His weight rests easily on the slender stick at his side.'),
    sp(0.734, 0.626, 0.14, 'Wooded backdrop', 'Loose, feathery strokes make a dark backdrop for the scarlet coat.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Lord_Rawdon')
A('Q62476202', 'Napoleon III', 'An emperor in uniform stands full length before an ermine mantle and a crown.\nFranz Xaver Winterhalter painted this official portrait in 1853. The original hung in the Tuileries Palace and burned in 1871, but it had been copied hundreds of times, which is how the image survives so widely.', [
    sp(0.494, 0.219, 0.12, 'The emperor', 'A pointed moustache and level gaze made his face widely known.'),
    sp(0.098, 0.48, 0.09, 'The crown', 'The imperial crown waits on the table beside the sceptre.'),
    sp(0.709, 0.386, 0.09, 'Red sash', 'The sash and decorations of the Legion of Honour cross his chest.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_Napoleon_III_(Winterhalter)')
A('Q63345877', 'Man in a Wide-Brimmed Hat', 'A man with a great black hat and white collar turns with a hand to his chest.\nFrans Hals painted this around 1630. It hangs in Gotha, from where it was stolen in 1979. It was recovered forty years later, in 2019, and restored before going back on show. It is a lively portrait.', [
    sp(0.468, 0.355, 0.11, 'The face', 'Warm, ruddy strokes give him a knowing and sociable look.'),
    sp(0.395, 0.157, 0.14, 'The hat', 'Its broad brim makes a bold dark shape against the background.'),
    sp(0.745, 0.72, 0.08, 'His hand', 'The hand on his chest is brushed in with great economy.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Man_in_a_Wide-Brimmed_Hat_(Hals;_Gotha)')
A('Q3937781', 'Portrait of a Woman in a Feathered Hat', 'A young woman in a plumed hat and embroidered gown sits against a black background.\nLucas Cranach the Elder and his workshop painted this panel around 1530, working from his drawing. The sharp outlines, the fashionable dress and the plain dark ground are all typical of his portraits of women.', [
    sp(0.453, 0.125, 0.14, 'The plumes', 'A cloud of white and brown feathers crowns the red headdress.'),
    sp(0.42, 0.49, 0.1, 'Gold chains', 'Heavy chains and a jewelled collar circle her neck and shoulders.'),
    sp(0.469, 0.93, 0.07, 'Clasped hands', 'Her fingers meet quietly at the bottom of the picture.'),
], 'https://en.wikipedia.org/wiki/Female_Portrait_(Cranach)')
A('Q5435853', 'Farmhouses in Loosduinen at Twilight', 'Low farm buildings with red roofs sit along the horizon in fading light.\nVincent van Gogh painted this in 1883, during his years in The Hague, before the bright colour of his French period. Loosduinen was then a village of farms and market gardens just outside the city. The light is soft and warm.', [
    sp(0.783, 0.508, 0.11, 'The farmhouse', 'A tall pointed roof rises above its neighbours against the pale sky.'),
    sp(0.183, 0.477, 0.12, 'Thatched roof', 'A dark, heavy roof crouches among bushes on the left.'),
    sp(0.61, 0.8, 0.14, 'The field', 'Broad flat strokes of green lead the eye toward the buildings.'),
], 'https://en.wikipedia.org/wiki/Farmhouses_in_Loosduinen_near_The_Hague_at_Twilight')
A('Q5466451', 'Footbridge Across a Ditch', 'A simple wooden bridge crosses still water under a heavy evening sky.\nVincent van Gogh painted this in 1883 in the flat Dutch countryside. The dark, earthy colours belong to his early work, when he was teaching himself to paint the land and the people around him. Nobody is in sight.', [
    sp(0.389, 0.643, 0.09, 'The bridge', 'A thin plank walk spans the ditch from bank to bank.'),
    sp(0.528, 0.793, 0.1, 'Reflections', 'The pale sky shows again in the dark water below.'),
    sp(0.389, 0.313, 0.14, 'Evening sky', 'A single band of light breaks under the weight of cloud.'),
], 'https://en.wikipedia.org/wiki/Footbridge_across_a_Ditch')
A('Q6485123', 'Landscape with Dunes', 'A green hollow lies among bushy dunes under a busy, clouded sky.\nVincent van Gogh painted this in August 1883, while he was living in The Hague and often working near the coast. The quick, thick strokes show him painting directly in the open air. Little detail is needed to suggest distance.', [
    sp(0.498, 0.35, 0.14, 'Streaked clouds', 'Streaks of white, grey and blue are dragged across the sky.'),
    sp(0.122, 0.583, 0.12, 'Dark bushes', 'A clump of deep green closes off the left side.'),
    sp(0.559, 0.874, 0.11, 'Grass', 'A bright stretch of turf opens into the middle of the view.'),
], 'https://en.wikipedia.org/wiki/Landscape_with_Dunes')
A('Q6485125', 'Landscape with Pollard Willows', 'A lone figure stands among a row of cut-back willows on bare brown land.\nVincent van Gogh painted this in 1884, when he was living with his parents at Nuenen. Pollarded willows, lopped again and again, were a subject he returned to, seeing something almost human in them. The mood is quiet.', [
    sp(0.529, 0.758, 0.09, 'The figure', 'A small stooped person stands dwarfed by the gnarled trunks.'),
    sp(0.61, 0.379, 0.14, 'The willows', 'Knotted heads throw out thin, twisting shoots against the sky.'),
    sp(0.203, 0.813, 0.1, 'Bare earth', 'Rough dark paint gives the flat ground a wintry weight.'),
], 'https://en.wikipedia.org/wiki/Landscape_with_Pollard_Willows')
A('Q99542712', 'Portrait of a Noble Young Lady', 'A young woman in a black gown with red patterned sleeves stands with her fingers laced.\nPieter Pourbus, the leading painter of Bruges, dated this 1554. Her name is unknown, but the pearl-trimmed hood, the cross and the rich Spanish-influenced dress suggest a person of high rank. She gazes calmly out.', [
    sp(0.515, 0.188, 0.11, 'Her face', 'A smooth, composed face looks directly and calmly at the viewer.'),
    sp(0.487, 0.376, 0.07, 'The cross', 'A jewelled cross hangs just below her crisp white ruff.'),
    sp(0.473, 0.918, 0.09, 'Laced fingers', 'Her hands meet in a poised, careful gesture at her waist.'),
], 'https://en.wikipedia.org/wiki/Portrait_of_a_Noble_Young_Lady_(Pourbus)')
A('Q3555854', 'Pink Peach Tree', 'A young peach tree in full pink blossom stands against a fence and a blue sky.\nVincent van Gogh painted this in Arles in spring 1888. On hearing that the painter Anton Mauve had died, he wrote Souvenir de Mauve on it and sent it to the widow. The pinks have since faded.', [
    sp(0.501, 0.376, 0.14, 'Blossom', 'Flecks of pink and white scatter lightly across the thin branches.'),
    sp(0.514, 0.772, 0.08, 'The trunk', 'A slim, forked stem leans as it rises from the orchard floor.'),
    sp(0.17, 0.9, 0.07, 'The inscription', 'His dedication to Anton Mauve is written in the lower corner.'),
], 'https://en.wikipedia.org/wiki/Flowering_Orchards')
A('Q3694590', 'Garden of the Hospital in Arles', 'A formal garden blooms inside a courtyard ringed by yellow arcades.\nVincent van Gogh painted this in 1889, looking down from his room at the hospital in Arles. Paths divide beds of flowers around a small pond, while bare tree trunks cut across the view. It is full of flowers.', [
    sp(0.305, 0.641, 0.09, 'The pond', 'A round pool with a pale rim sits at the centre of the paths.'),
    sp(0.112, 0.513, 0.14, 'Tree trunk', 'A thick dark trunk rises in front of the whole garden.'),
    sp(0.59, 0.256, 0.12, 'The gallery', 'Figures stand along the yellow arcades that enclose the courtyard.'),
], 'https://en.wikipedia.org/wiki/Hospital_in_Arles')
A('Q3937419', 'The Five Eldest Children of Charles I', 'A boy in red rests his hand on an enormous dog, with his brothers and sisters around him.\nAnthony van Dyck painted this in 1637 for Charles I. The boy is the future Charles II, and with him are Mary, James, Elizabeth and the baby Anne. It now hangs at Windsor Castle.', [
    sp(0.431, 0.312, 0.08, 'Prince Charles', 'The heir to the throne stands calm and upright at the centre.'),
    sp(0.61, 0.699, 0.14, 'The mastiff', "The huge, patient dog sits beneath the prince's resting hand."),
    sp(0.834, 0.424, 0.08, 'Baby Anne', "The youngest child wriggles in her sister's arms with a lively air."),
], 'https://es.wikipedia.org/wiki/Los_cinco_hijos_de_Carlos_I')
A('Q4807462', 'Fishing in Spring, the Pont de Clichy', 'A man sits fishing from a green boat on a bright river, with a bridge behind.\nVincent van Gogh painted this in 1887 at Asnieres, just outside Paris. The short, light strokes and fresh colours show how much he had learned from the Impressionists and their followers since leaving the Netherlands.', [
    sp(0.336, 0.578, 0.09, 'The angler', 'A small figure in a hat bends over his line in the boat.'),
    sp(0.386, 0.289, 0.1, 'The bridge', 'A blue arch carries the road across the river Seine here.'),
    sp(0.183, 0.337, 0.14, 'Willow', 'A leaning trunk and dabs of spring leaves frame the left side.'),
], 'https://en.wikipedia.org/wiki/Asni%C3%A8res_(Van_Gogh_series)')

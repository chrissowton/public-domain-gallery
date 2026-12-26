# Batch 155: well-known paintings not yet in the library.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('Q106687973', 'Portrait of Bonifacius Amerbach', 'A young man with a russet beard looks to the side beside a tablet of Latin verse.\nHans Holbein the Younger painted this in Basel in 1519. Amerbach was a lawyer and scholar in the circle of Erasmus, and the lettering on the tablet boasts that the painted likeness is as good as the living face.', [
    sp(0.418, 0.323, 0.09, 'Profile', 'His sharp gaze is turned towards something beyond the edge of the panel.'),
    sp(0.108, 0.501, 0.105, 'Latin tablet', "Neat capitals record the sitter's name, the painter's and the date of the work."),
    sp(0.889, 0.647, 0.07, 'Fig branch', 'Leaves reach in from the right against a clear blue sky.'),
], ['Wikidata: Portrait of Bonifacius Amerbach', 'https://www.wikidata.org/wiki/Q106687973'])
A('Q107438601', 'Cardinal Albrecht of Brandenburg as Saint Jerome', "A churchman in scarlet writes at a rough table in a wood full of tame animals.\nLucas Cranach the Elder painted this in 1527, casting the powerful Archbishop of Mainz as Saint Jerome, translator of the Bible. The lion, Jerome's traditional companion, sits peacefully at the front with other creatures.", [
    sp(0.475, 0.397, 0.09, 'The cardinal', 'Albrecht glances out from his books, dressed in a bright red robe and cap.'),
    sp(0.417, 0.918, 0.124, 'The lion', "The saint's faithful beast lies at his feet and looks straight at the viewer."),
    sp(0.09, 0.376, 0.08, 'Hanging hat', "A broad red cardinal's hat is hung up on the left beside the trees."),
], ['Wikidata: Cardinal Albrecht of Brandenburg as Saint Jerome', 'https://www.wikidata.org/wiki/Q107438601'])
A('Q106772335', 'The Arab Tent', 'A white mare rests with her foal on a patterned carpet inside a tent.\nEdwin Landseer, the most celebrated British animal painter of his time, made this around 1865. Hounds doze behind and monkeys peer from above, so that the whole household of creatures shares the same calm shade. A metal vessel steams gently at the left.', [
    sp(0.214, 0.411, 0.09, 'Mare', 'She lowers her head protectively over the foal lying beside her body.'),
    sp(0.814, 0.411, 0.09, 'Hounds', 'Long-coated hunting dogs are curled up together in the shadows behind.'),
    sp(0.681, 0.062, 0.059, 'Monkeys', 'Small faces look down from the top of the tent above the horses.'),
], ['Wikidata: The Arab Tent', 'https://www.wikidata.org/wiki/Q106772335'])
A('Q106773614', 'Granada: the Chapel of Ferdinand and Isabella', 'Tiny figures gather below the carved stone front of the royal chapel in Granada.\nDavid Roberts travelled through Spain in the 1830s and painted this in 1838. The chapel holds the tombs of the monarchs Ferdinand and Isabella, and Roberts lets its pinnacles rise in warm sunlight above the street.', [
    sp(0.42, 0.79, 0.08, 'Doorway', 'A dark arched entrance leads into the chapel beneath a sculpted porch.'),
    sp(0.37, 0.397, 0.1, 'Coat of arms', 'Carved heraldry is set high on the wall above the entrance.'),
    sp(0.687, 0.937, 0.075, 'Townspeople', 'Figures in cloaks and hats stop to talk on the pale pavement.'),
], ['Wikidata: Granada: the Chapel of Ferdinand and Isabella', 'https://www.wikidata.org/wiki/Q106773614'])
A('Q109900652', 'Sir John Soane, Aged 76', 'An elderly man in black sits at ease in a red armchair before a crimson curtain.\nThomas Lawrence, president of the Royal Academy, painted this in 1828. Soane was the architect of the Bank of England and a tireless collector whose house in London is now a museum holding this picture.', [
    sp(0.51, 0.24, 0.08, 'His face', 'Dark curls and a lively look make him seem younger than his years.'),
    sp(0.562, 0.689, 0.08, 'Resting hand', 'One hand lies loosely in his lap, bright against the dark clothes.'),
    sp(0.327, 0.657, 0.08, 'Gilded arm', 'The carved chair arm catches the light beside the deep red cloth.'),
], ['Wikidata: Sir John Soane, Aged 76', 'https://www.wikidata.org/wiki/Q109900652'])
A('Q109912415', "Van Tromp's Barge Entering the Texel, 1645", 'Ships ride a choppy sea under a huge, pale sky.\nJ. M. W. Turner exhibited this in 1831, recalling the great age of the Dutch navy and its admiral Van Tromp. Turner admired the Dutch sea painters, and here tries to outdo them with airy light and restless water. Smaller boats are scattered along the horizon.', [
    sp(0.417, 0.608, 0.12, 'The barge', 'A red and gilded vessel catches the sun at the centre of the scene.'),
    sp(0.732, 0.568, 0.11, 'Warship', 'A tall ship with white sails and flags stands further off to the right.'),
    sp(0.325, 0.243, 0.13, 'Dark cloud', 'A grey bank of cloud rolls across the upper left of the sky.'),
], ["Wikidata: Van Tromp's Barge Entering the Texel, 1645", 'https://www.wikidata.org/wiki/Q109912415'])
A('Q106477435', 'Henri IV and the Spanish Ambassador', 'A king crawls on the floor with his children on his back as a visitor arrives.\nRichard Parkes Bonington painted this around 1827. The story goes that Henri IV of France, caught playing horse, asked the Spanish ambassador whether he had children, and on hearing that he did, carried on with the game.', [
    sp(0.275, 0.594, 0.08, 'The king', 'Grey-bearded Henri is down on his hands and knees on the carpet.'),
    sp(0.854, 0.249, 0.08, 'Ambassador', 'In a white ruff, the visitor stands stiffly and takes in the scene.'),
    sp(0.488, 0.677, 0.09, 'Child in orange', 'A small figure in a bright gown joins in the romp.'),
], ['Wikidata: Henri IV and the Spanish Ambassador', 'https://www.wikidata.org/wiki/Q106477435'])
A('Q112056949', 'Moses Presenting the Tablets of the Law', 'A white-bearded Moses points to the commandments written out in French.\nPhilippe de Champaigne painted this around 1663 in his clear, sober manner. Living close to the strict religious circle of Port-Royal, he makes the words themselves as important as the prophet who shows them. A dark cloudy sky closes the space behind him.', [
    sp(0.312, 0.282, 0.09, 'Moses', 'His steady eyes meet the viewer from a face framed by flowing white hair.'),
    sp(0.611, 0.543, 0.08, 'Pointing hand', 'One raised hand directs attention to the text he holds up.'),
    sp(0.896, 0.334, 0.1, 'The tablets', 'The commandments are lettered in two columns that can still be read.'),
], ['Wikidata: Moses Presenting the Tablets of the Law', 'https://www.wikidata.org/wiki/Q112056949'])
A('Q115924268', 'Forest Fire', 'Wild animals are driven to the edge of a cliff as flames sweep the forest behind them.\nRaden Saleh, a Javanese painter trained in Europe, made this in 1849. The tigers and wild cattle are caught between the fire and the drop, in a scene of high Romantic drama. Ferns and tall grass burn along the left side.', [
    sp(0.427, 0.576, 0.12, 'Snarling tiger', 'A crouching tiger bares its teeth at the front of the rock.'),
    sp(0.549, 0.375, 0.14, 'Wild bull', 'The great dark animal rears its head against the glow of the fire.'),
    sp(0.854, 0.094, 0.07, 'Fleeing bird', 'A large bird wheels away through the smoke at the upper right.'),
], ['Wikidata: Forest Fire', 'https://www.wikidata.org/wiki/Q115924268'])
A('Q119033410', 'Humphry Davy', 'A man in a dark coat stands with one hand on a table and the other on his hip.\nThomas Lawrence painted the chemist Humphry Davy around 1821, when he was president of the Royal Society. Davy had discovered several elements and devised a safety lamp for coal miners. A column and a cloudy sky frame him.', [
    sp(0.5, 0.282, 0.08, 'Davy', 'Fresh colour and a direct gaze give the scientist a confident air.'),
    sp(0.056, 0.741, 0.051, 'Safety lamp', "At the left edge stands the miners' lamp that made him famous."),
    sp(0.179, 0.81, 0.06, 'Hand on table', 'His fingers rest beside the lamp, linking the man to his invention.'),
], ['Wikidata: Humphry Davy', 'https://www.wikidata.org/wiki/Q119033410'])
A('Q119031453', "Thomson's Aeolian Harp", 'The Thames winds through a golden valley seen from Richmond Hill.\nJ. M. W. Turner painted this in 1809 as a tribute to the poet James Thomson, who had praised the view and written of the wind harp. Figures in loose robes dance and gather around a memorial in the foreground.', [
    sp(0.264, 0.696, 0.12, 'The river', 'A broad bend of the Thames shines below the hill in the evening light.'),
    sp(0.61, 0.771, 0.08, 'Dancers', 'Pale figures move together on the grass like nymphs from ancient poetry.'),
    sp(0.59, 0.376, 0.15, 'Great trees', 'Dark rounded crowns rise in the middle and balance the open distance.'),
], ["Wikidata: Thomson's Aeolian Harp", 'https://www.wikidata.org/wiki/Q119031453'])
A('Q119033545', 'Bathsheba at the Bath', 'A woman sits on a stone step after bathing while her attendant arranges her hair.\nDavid Wilkie, famous for scenes of village life, turned here to the Old Testament in 1817. The story tells how King David saw Bathsheba bathing, though only the trees and walls seem to watch in this picture.', [
    sp(0.594, 0.262, 0.07, 'Bathsheba', 'She turns her face down and outwards with a thoughtful expression.'),
    sp(0.452, 0.367, 0.09, 'Attendant', 'A companion in a red headdress busies herself with the long dark hair.'),
    sp(0.932, 0.642, 0.06, 'Blue jar', 'A dark blue vessel stands ready on the steps beside the bathers.'),
], ['Wikidata: Bathsheba at the Bath', 'https://www.wikidata.org/wiki/Q119033545'])
A('Q12899451', "Plato's Symposium", "A crowd of revellers bursts in on a quiet gathering of thinkers.\nAnselm Feuerbach painted this in 1869 from Plato's dialogue on love. The young Alcibiades arrives drunk with musicians and companions, while the host Agathon steps forward to welcome him in a cool, stately room. Painted panels decorate the far wall.", [
    sp(0.183, 0.378, 0.1, 'Alcibiades', 'The procession of dancers and players sweeps in from the left side.'),
    sp(0.539, 0.524, 0.09, 'The host', 'A white-robed figure stands alone at the centre holding out a greeting.'),
    sp(0.742, 0.503, 0.1, 'Guests', 'Seated men turn from their talk to see what the noise is about.'),
], ["Wikidata: Plato's Symposium", 'https://www.wikidata.org/wiki/Q12899451'])
A('Q16860460', 'A Monk with a Beguine', 'A friar leans close to a woman in a religious habit and lays his hand on her bare breast.\nCornelis van Haarlem painted this in 1591. It belongs to a Protestant tradition of mocking monks and nuns for breaking their vows, with wine and ripe fruit on the table adding to the sense of temptation.', [
    sp(0.689, 0.237, 0.07, 'The friar', 'He bends towards her ear as though murmuring something persuasive.'),
    sp(0.558, 0.869, 0.06, 'Wine and fruit', 'A glass of red wine and heaped grapes stand ready on the white cloth.'),
    sp(0.166, 0.74, 0.08, 'Rosary', 'A string of large dark prayer beads hangs forgotten beneath her hand.'),
], ['Wikidata: A Monk with a Beguine', 'https://www.wikidata.org/wiki/Q16860460'])
A('Q21614229', 'The Fall of the Rebel Angels', 'Angels in the upper air drive a writhing mass of monsters down into the depths.\nFrans Floris painted this huge altarpiece panel in Antwerp in 1554. Having studied in Italy, he fills it with twisting muscular bodies, and turns the fallen angels into creatures that are part human and part beast.', [
    sp(0.408, 0.323, 0.1, 'Archangel', 'Michael advances with a round shield at the head of the heavenly host.'),
    sp(0.466, 0.647, 0.1, 'Dragon', 'A coiling reddish monster writhes at the centre of the struggle.'),
    sp(0.32, 0.897, 0.14, 'The fallen', 'Bodies with horns, claws and tails tumble over one another at the bottom.'),
], ['Wikidata: The Fall of the Rebel Angels', 'https://www.wikidata.org/wiki/Q21614229'])
A('Q2016399', 'Twelfth-Night Feast', 'A family crowds round the table to celebrate the feast of the Three Kings.\nJan Steen painted this in 1662. On Twelfth Night the Dutch chose a mock king for the evening, and children jumped over candles set on the floor, both of which give Steen a lively, noisy household to enjoy.', [
    sp(0.122, 0.877, 0.08, 'Candle jumping', "Little candles stand on the floorboards ready for the children's game."),
    sp(0.631, 0.363, 0.09, 'The merriment', 'Grown-ups laugh and raise their voices around the far side of the table.'),
    sp(0.844, 0.839, 0.1, 'Pot', 'A large earthenware vessel and scraps show how long the party has run.'),
], ['Wikidata: Twelfth-Night Feast', 'https://www.wikidata.org/wiki/Q2016399'])
A('Q19926067', 'The Empty Glass', 'A seated soldier in a feathered hat looks up as a serving woman holds a jug aloft.\nPieter de Hooch painted this early tavern scene around 1652, before the calm courtyards and sunlit rooms of his Delft years. Broken pipes and cards litter the floor around the drinkers. Other drinkers sit in the gloom behind them.', [
    sp(0.78, 0.41, 0.08, 'The soldier', 'He leans back with a grin under a broad hat topped with plumes.'),
    sp(0.41, 0.32, 0.07, 'The jug', 'The woman lifts the pewter vessel high, teasing him over the drink.'),
    sp(0.227, 0.918, 0.08, 'Litter', 'Playing cards and bits of clay pipe lie scattered on the boards.'),
], ['Wikidata: The Empty Glass', 'https://www.wikidata.org/wiki/Q19926067'])
A('Q19962696', 'Woman Weighing Gold', 'A woman stands at a table by a window, carefully holding a small balance.\nPieter de Hooch painted this around 1664, after moving to Amsterdam. The glowing gilt leather on the wall and the rich carpet show a prosperous home, and the subject is close to a famous picture by Vermeer.', [
    sp(0.501, 0.543, 0.08, 'The scales', 'She raises the tiny balance and watches closely for it to settle.'),
    sp(0.13, 0.292, 0.12, 'Window', 'Light filters through leaded panes and red shutters on the left.'),
    sp(0.177, 0.772, 0.12, 'Carpet', 'A thick patterned rug covers the table and spills over its edge.'),
], ['Wikidata: Woman Weighing Gold', 'https://www.wikidata.org/wiki/Q19962696'])
A('Q19982402', 'Card Players in an Opulent Interior', 'Elegant company gathers round a card game in a tall room with a marble floor.\nPieter de Hooch painted this around 1664, by which time his rooms had grown grander. A great fireplace with dark red columns, high windows and patterned walls frame the players, who seem small within it.', [
    sp(0.376, 0.689, 0.1, 'The hand of cards', 'A woman in a red skirt holds up her cards with a smile.'),
    sp(0.153, 0.523, 0.1, 'Fireplace', 'Marble columns support a heavy mantel on the left side of the room.'),
    sp(0.875, 0.523, 0.07, 'Boy in blue', 'A young servant stands by the doorway holding something on a tray.'),
], ['Wikidata: Card Players in an Opulent Interior', 'https://www.wikidata.org/wiki/Q19982402'])
A('Q23890828', 'Young Lady Playing a Clavichord', "A woman in a green fur-trimmed jacket looks up from her keyboard.\nGerrit Dou, Rembrandt's first pupil, painted this around 1665 with his usual minute finish. A heavy curtain is drawn back as if to reveal the scene, and behind her a second room with more company opens up. Her instrument rests on a richly patterned cloth.", [
    sp(0.523, 0.449, 0.07, 'Her glance', "She turns from the music and meets the viewer's eye directly."),
    sp(0.157, 0.741, 0.09, 'Clavichord', 'A small keyboard instrument rests on a table with its music book open.'),
    sp(0.314, 0.459, 0.09, 'Far room', 'Figures at a distant window are painted in soft, hazy light.'),
], ['Wikidata: Young Lady Playing a Clavichord', 'https://www.wikidata.org/wiki/Q23890828'])
A('Q2488726', 'The Flight into Egypt', 'Mary rides a donkey with her child while Joseph leads the way through the night.\nRembrandt painted this in 1627, when he was about twenty-one and working in Leiden. A strong light from one side picks the travellers out of the darkness, an early sign of the effects that made his name.', [
    sp(0.53, 0.33, 0.07, 'The child', 'The swaddled baby glows with a faint halo against his mother.'),
    sp(0.44, 0.6, 0.09, 'Joseph', 'Barefoot and leaning on a stick, he trudges ahead of the animal.'),
    sp(0.306, 0.511, 0.07, 'Bundles', "The family's few belongings are tied to the side of the donkey."),
], ['Wikidata: The Flight into Egypt', 'https://www.wikidata.org/wiki/Q2488726'])
A('Q9202855', 'Haman Recognizes His Fate', 'A man in a red robe and tall turban lays his hand on his chest and lowers his eyes.\nRembrandt painted this late in life, around 1665. It is usually read as the moment in the Book of Esther when Haman sees he is doomed, though some have taken it to show David and Uriah instead.', [
    sp(0.35, 0.344, 0.09, 'Downcast face', 'His half-closed eyes suggest that the truth is just sinking in.'),
    sp(0.384, 0.668, 0.09, 'Hand on heart', 'The gesture is quiet, yet it carries the whole feeling of the picture.'),
    sp(0.769, 0.386, 0.09, 'The ruler', 'An older man in a jewelled headdress watches from the shadows behind.'),
], ['Wikipedia: David and Uriah', 'https://en.wikipedia.org/wiki/David_and_Uriah'])
A('Q786513', 'The Proscribed Royalist, 1651', 'A young Puritan woman glances round as she brings help to a man hidden in an oak.\nJohn Everett Millais painted this in 1852 and 1853, setting it after the Battle of Worcester, when Royalists were hunted down. The hollow tree recalls how Charles II himself is said to have hidden in an oak.', [
    sp(0.512, 0.209, 0.08, 'Wary look', 'She turns her head to make sure that nobody is watching.'),
    sp(0.651, 0.428, 0.07, 'The fugitive', 'His face can just be made out inside the dark hollow of the trunk.'),
    sp(0.295, 0.699, 0.11, 'Satin skirt', 'The glowing orange fabric is painted with intense Pre-Raphaelite care.'),
], ['Wikipedia: The Proscribed Royalist, 1651', 'https://en.wikipedia.org/wiki/The_Proscribed_Royalist%2C_1651'])
A('Q999836', 'Boats in the Harbour at Evening', 'Masts and sails stand against a violet sky as dusk settles over a quiet harbour.\nCaspar David Friedrich painted this in 1828. Stillness, a low shore and a vast glowing sky are typical of him, and the moored boats have often been read as images of journeys ending. Nets and huts line the shore at the right.', [
    sp(0.183, 0.455, 0.13, 'Sails', 'Tall pale canvases cluster together near the middle of the view.'),
    sp(0.478, 0.18, 0.14, 'Evening sky', 'Bands of purple and yellow cloud stretch above the flat horizon.'),
    sp(0.224, 0.85, 0.12, 'Dark boat', 'A low hull lies in shadow in the foreground at the left.'),
], ['Wikidata: Boats in the Harbour at Evening', 'https://www.wikidata.org/wiki/Q999836'])
A('Q5166162', 'Convent Thoughts', 'A young nun stands in a walled garden, lost in thought over a flower.\nCharles Allston Collins painted this in 1850 and 1851, when he was close to the Pre-Raphaelites. Every leaf and lily is studied minutely, and the gilded frame decorated with lilies was designed to go with the picture.', [
    sp(0.504, 0.321, 0.07, 'The flower', 'She holds a passion flower, long linked with the sufferings of Christ.'),
    sp(0.65, 0.566, 0.07, 'Her book', 'An illuminated prayer book is kept open with one finger.'),
    sp(0.322, 0.833, 0.09, 'Lily pond', 'Water lilies and fish fill the clear pool at her feet.'),
], ['Wikidata: Convent Thoughts', 'https://www.wikidata.org/wiki/Q5166162'])
A('Q7270395', 'Queen Esther', 'A queen sits in a pale gown while her attendants dress her with veil and jewels.\nEdwin Long painted this in 1878. Esther is preparing to go before the king to plead for her people, and Long sets the scene among carved walls based on the ancient monuments that so fascinated Victorians.', [
    sp(0.571, 0.376, 0.07, 'Esther', 'She looks out steadily, serious at the thought of what lies ahead.'),
    sp(0.195, 0.574, 0.09, 'Jewel bearer', 'A kneeling attendant holds a box and looks up at her mistress.'),
    sp(0.753, 0.292, 0.08, 'The veil', 'A second woman lifts a long sheer cloth behind the queen.'),
], ['Wikidata: Queen Esther', 'https://www.wikidata.org/wiki/Q7270395'])
A('Q7232242', 'Margaret Roper', 'A small round portrait shows a grave woman holding a book against a deep blue ground.\nHans Holbein the Younger painted this miniature around 1535. Margaret Roper, the learned eldest daughter of Sir Thomas More, was known as a translator and writer, and gold lettering records that she was thirty.', [
    sp(0.398, 0.323, 0.1, 'Her face', 'A thin, intelligent face is turned a little to one side.'),
    sp(0.367, 0.824, 0.08, 'The book', 'Her hands clasp a small volume, a sign of her learning.'),
    sp(0.214, 0.449, 0.09, 'Gold lettering', 'Latin words across the blue background record that she was thirty.'),
], ['Wikidata: Margaret Roper', 'https://www.wikidata.org/wiki/Q7232242'])
A('Q24183478', 'The Plimpton Sieve Portrait of Queen Elizabeth I', 'Elizabeth I faces out in red and cream satin, holding a sieve in one hand.\nGeorge Gower painted this in 1579. The sieve recalls a Roman virgin who proved her purity by carrying water in one, so it presents the unmarried queen as chaste, while the globe behind hints at wide ambitions.', [
    sp(0.759, 0.897, 0.08, 'Sieve', 'The golden round object she holds is the emblem of her virginity.'),
    sp(0.11, 0.23, 0.08, 'Globe', 'A dim sphere at the left stands for the world and empire.'),
    sp(0.855, 0.167, 0.08, 'Royal arms', 'The crowned coat of arms declares who the sitter is.'),
], ['Wikidata: The Plimpton Sieve Portrait of Queen Elizabeth I', 'https://www.wikidata.org/wiki/Q24183478'])
A('Q88804762', 'Salome with the Head of Saint John the Baptist', "A young woman holds a platter bearing a severed head while an old woman looks on.\nMatthias Stom, a northern painter who spent much of his life in Italy, followed Caravaggio in using strong light against a dark ground. Salome's calm expression makes the grim prize all the more unsettling.", [
    sp(0.542, 0.334, 0.08, 'Salome', 'Her smooth face and pearls are lit brightly against the darkness.'),
    sp(0.268, 0.386, 0.08, 'Old woman', 'Lined skin and a sharp glance contrast with the girl beside her.'),
    sp(0.245, 0.783, 0.1, 'The head', "The Baptist's head lies on the dish with eyes closed."),
], ['Wikipedia: Salome with the Head of John the Baptist (Stom)', 'https://en.wikipedia.org/wiki/Salome_with_the_Head_of_John_the_Baptist_%28Stom%29'])
A('Q7769660', 'The Totteridge XI', 'A team of smooth fox terriers poses in and around a straw-filled stable.\nArthur Wardle painted these show dogs of the breeder Francis Redmond in 1897. The title treats them like a sporting eleven from Totteridge, and each is drawn as an individual show animal with its own markings and stance.', [
    sp(0.183, 0.651, 0.09, 'Alert terrier', 'One dog stands in profile at the front, showing off its shape.'),
    sp(0.498, 0.161, 0.06, 'Lookout', 'A tan-headed dog sits up above the others on the straw.'),
    sp(0.925, 0.833, 0.07, 'Bowl and sponge', 'Washing things on the floor suggest the dogs are being groomed.'),
], ['Wikipedia: The Totteridge XI', 'https://en.wikipedia.org/wiki/The_Totteridge_XI'])
A('Q6803438', 'Meadows near Rijswijk and the Schenkweg', 'Flat green fields run back to a line of thin trees under a pale, heavy sky.\nVincent van Gogh made this watercolour in 1882, while living in The Hague. He was still teaching himself to draw and paint, and the long diagonal of the path shows how hard he worked at perspective.', [
    sp(0.783, 0.407, 0.1, 'Blue roof', 'A building with a bright blue roof stands out on the horizon.'),
    sp(0.565, 0.56, 0.06, 'Figure', 'A small person walks along the path beside the ditch.'),
    sp(0.244, 0.796, 0.14, 'Meadow', 'Broad washes of soft green describe the low wet land.'),
], ['Wikipedia: Meadows near Rijswijk and the Schenkweg', 'https://en.wikipedia.org/wiki/Meadows_near_Rijswijk_and_the_Schenkweg'])

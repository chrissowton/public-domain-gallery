# Batch 200: paintings from the Metropolitan Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('MET442749', 'Saint Silvester Gozzolini', 'A tonsured monk in a brown habit raises his hand and holds a red book against gold.\nSegna di Buonaventura, a follower of Duccio, was a leading painter in Siena in the early fourteenth century. Two smaller saints look out from pointed arches above, showing that this panel once belonged to a larger altarpiece with several figures.', [
    sp(0.425, 0.481, 0.06, 'The abbot', 'His bald head and keen eyes give the monastic founder a strong presence.'),
    sp(0.449, 0.793, 0.05, 'Red book', 'A bright red binding stands out sharply against the dark brown of his habit.'),
    sp(0.240, 0.192, 0.06, 'Upper saints', 'A small figure holding a book looks down from the arch at the top.'),
], ['Metropolitan Museum of Art: Saint Silvester Gozzolini', 'https://www.metmuseum.org/art/collection/search/442749'])
A('MET442750', 'Saint Benedict', 'An old monk with a grey beard holds a red book before a shining gold ground.\nSegna di Buonaventura painted this image of the father of Western monasticism in Siena during the 1320s. The solemn face, dark habit and carved framework show how such panels joined together to form a splendid altarpiece for a church.', [
    sp(0.556, 0.470, 0.06, 'Grey beard', 'A lined face and pale beard convey the age and authority of the saint.'),
    sp(0.681, 0.787, 0.05, 'Red rule book', 'The volume recalls the rule that Benedict wrote to guide the life of monks.'),
    sp(0.829, 0.194, 0.06, 'Upper figure', 'A smaller saint in red holds a book within the pointed arch above.'),
], ['Metropolitan Museum of Art: Saint Benedict', 'https://www.metmuseum.org/art/collection/search/442750'])
A('MET435607', 'Scenes from the Life of Christ', 'Eight small scenes glitter on gold, telling the last events of the story of Christ.\nGiovanni Baronzio worked in Rimini in the middle of the fourteenth century. Crowds of bright figures, tiny buildings and tooled haloes turn the panel into a picture book meant to be read closely, one square at a time.', [
    sp(0.210, 0.118, 0.08, 'Coronation', 'At the upper left a crown is placed upon the head of the Virgin.'),
    sp(0.710, 0.635, 0.08, 'Ascension', 'A crowd of followers gazes up as birds and angels fill the gold sky.'),
    sp(0.248, 0.899, 0.08, 'Pentecost', 'The apostles sit together beneath a row of slender pointed arches.'),
], ['Metropolitan Museum of Art: Scenes from the Life of Christ', 'https://www.metmuseum.org/art/collection/search/435607'])
A('MET435627', 'In the Sun', 'A young couple rests on the grass beside an old stone tomb in a sunny park.\nCharles-Édouard de Beaumont was known for witty scenes of love and fashion. Painted in 1875, the picture sets the carefree pair against carved hooded mourners, contrasting the pleasures of a summer afternoon with a reminder of death.', [
    sp(0.373, 0.716, 0.06, 'Lovers', 'A woman in pink leans against her companion, who stretches out on the lawn.'),
    sp(0.435, 0.533, 0.08, 'Carved mourners', 'Hooded stone figures carry an effigy lying flat above their bowed heads.'),
    sp(0.842, 0.582, 0.05, 'Grazing horse', 'A distant animal feeds quietly at the edge of the sunlit meadow.'),
], ['Metropolitan Museum of Art: In the Sun', 'https://www.metmuseum.org/art/collection/search/435627'])
A('MET435729', 'Three Miracles of Saint Zenobius', 'Three miracles unfold side by side in the streets and squares of Florence.\nSandro Botticelli painted this late panel about 1500, telling the deeds of an early bishop of the city. Crisp architecture frames agitated groups in bright robes, whose dramatic gestures show grief turning into wonder as the saint restores life.', [
    sp(0.123, 0.665, 0.07, 'First miracle', 'At the left a group gathers round a woman who has been healed.'),
    sp(0.552, 0.735, 0.07, 'Mourning crowd', 'People kneel and reach toward a figure lying beside an open wooden chest.'),
    sp(0.741, 0.249, 0.08, 'Palace', 'A tall building with rows of square windows closes the scene at the right.'),
], ['Metropolitan Museum of Art: Three Miracles of Saint Zenobius', 'https://www.metmuseum.org/art/collection/search/435729'])
A('MET435753', 'The Proposal', 'A young man leans close to whisper to a woman who sits with her needlework.\nWilliam Bouguereau was among the most celebrated French painters of his time, admired for flawless finish. Vine leaves, a spinning wheel and a sleeping cat surround the couple, while her lowered eyes leave the answer in doubt.', [
    sp(0.455, 0.310, 0.07, 'Suitor', 'A dark cap shades the face of the young man who speaks softly.'),
    sp(0.594, 0.257, 0.06, 'Downcast eyes', 'The woman keeps her gaze on her hands as she listens to him.'),
    sp(0.717, 0.924, 0.06, 'Sleeping cat', 'A tabby curls peacefully on the patterned rug at the bottom of the picture.'),
], ['Metropolitan Museum of Art: The Proposal', 'https://www.metmuseum.org/art/collection/search/435753'])
A('MET435770', 'The Preaching of John the Baptist', 'A crowd gathers to hear a preacher in a broad valley with Roman ruins.\nBartholomeus Breenbergh spent ten years in Italy and returned to Amsterdam full of memories of its light and ancient stones. Turbaned travellers, soldiers, mothers and children listen as the small figure of John raises his arm from a rock.', [
    sp(0.717, 0.601, 0.05, 'The Baptist', 'A lean figure stands on a rock and lifts an arm as he preaches.'),
    sp(0.393, 0.276, 0.09, 'Ruins', 'Broken arches and walls rise on the hill behind the gathered people.'),
    sp(0.754, 0.798, 0.06, 'Seated family', 'A woman in red rests with a child near the front of the crowd.'),
], ['Metropolitan Museum of Art: The Preaching of John the Baptist', 'https://www.metmuseum.org/art/collection/search/435770'])
A('MET435863', 'Saint Catherine Disputing and Two Donors', 'A crowned saint in a dark patterned gown debates while two small donors kneel.\nCenni di Francesco was a Florentine painter of the later fourteenth century with a taste for rich decoration. Gilded architecture, red-robed young men and the tiny figures at prayer show the gulf in scale between saint and patron.', [
    sp(0.471, 0.217, 0.07, 'Saint Catherine', 'A tall crown and golden halo mark the learned martyr as royal.'),
    sp(0.773, 0.413, 0.07, 'Companions', 'Two youths in scarlet robes stand close together and exchange a glance.'),
    sp(0.182, 0.816, 0.06, 'Donors', 'Two small figures in white kneel in prayer at the foot of the throne.'),
], ['Metropolitan Museum of Art: Saint Catherine Disputing and Two Donors', 'https://www.metmuseum.org/art/collection/search/435863'])
A('MET436068', 'Christ Enthroned with Saints', 'Christ sits on a stone throne above two groups of saints looking upward.\nBernardo Daddi, a pupil in the tradition of Giotto, ran a busy workshop in Florence. This shaped panel holds a round carved ornament at its centre and a long inscription below, which gives the object a ceremonial purpose.', [
    sp(0.498, 0.172, 0.08, 'Christ', 'He raises one hand in blessing while the other holds a closed red book.'),
    sp(0.498, 0.626, 0.07, 'Round ornament', 'A finely pierced disc with a small head fills the middle of the panel.'),
    sp(0.498, 0.908, 0.08, 'Inscription', 'Lines of gold lettering on red record details about the making of the work.'),
], ['Metropolitan Museum of Art: Christ Enthroned with Saints', 'https://www.metmuseum.org/art/collection/search/436068'])
A('MET436069', 'Saint Reparata before the Emperor Decius', 'A young woman stands calmly before an emperor seated on a high throne.\nBernardo Daddi painted this story of the early patron saint of Florence for a panel series around 1340. Armed guards, slender columns and a patterned red hanging set the scene like a stage for her trial. The bright colours remain fresh.', [
    sp(0.354, 0.348, 0.06, 'Saint Reparata', 'A golden halo surrounds the maiden in green as she faces her judge.'),
    sp(0.710, 0.376, 0.07, 'The emperor', 'Dressed in red, the ruler leans forward and points from his throne.'),
    sp(0.246, 0.322, 0.08, 'Red hanging', 'A richly patterned cloth of gold and scarlet covers the wall behind.'),
], ['Metropolitan Museum of Art: Saint Reparata before the Emperor Decius', 'https://www.metmuseum.org/art/collection/search/436069'])
A('MET436199', 'Christ Healing the Sick', 'Sick and lame people crowd around Christ on the steps of a dim building.\nChristian Wilhelm Ernst Dietrich, court painter in Dresden, was admired for imitating the styles of earlier masters. Here he follows Rembrandt closely, picking out a few faces with warm light from a great mass of shadow.', [
    sp(0.642, 0.460, 0.06, 'Christ', 'A figure in a pale robe stretches out his hand toward the sufferers.'),
    sp(0.464, 0.811, 0.07, 'Invalid', 'A sick person lies on a barrow at the front of the waiting crowd.'),
    sp(0.233, 0.226, 0.08, 'Distant ruin', 'A tower against a stormy glow appears beyond the dark archway.'),
], ['Metropolitan Museum of Art: Christ Healing the Sick', 'https://www.metmuseum.org/art/collection/search/436199'])
A('MET436443', 'Saint Nicholas of Tolentino Reviving the Birds', 'A sick friar sits up in bed and brings roast birds back to life.\nBenvenuto Tisi, called Garofalo, led painting in Ferrara for decades. The legend says the saint, who ate no meat, blessed the dish so that the birds flew away, while his brothers watch in a bare and quiet room.', [
    sp(0.583, 0.166, 0.06, 'The saint', 'Sitting up against white pillows, the friar in white reaches to the dish.'),
    sp(0.520, 0.478, 0.07, 'Red bedcover', 'A broad crimson quilt draws the eye to the centre of the room.'),
    sp(0.781, 0.396, 0.07, 'Brothers', 'Friars in black habits lean in quietly to witness the small miracle.'),
], ['Metropolitan Museum of Art: Saint Nicholas of Tolentino Reviving the Birds', 'https://www.metmuseum.org/art/collection/search/436443'])
A('MET436495', 'Saint John the Evangelist Raises Satheus to Life', 'An apostle points toward a young man stretched on a red bier.\nFrancescuccio Ghissi worked in the Marches in the later fourteenth century. This small gold panel once formed part of an altarpiece about Saint John, and its kneeling mourners and bearers convey both grief and astonishment at the miracle.', [
    sp(0.315, 0.36, 0.07, 'Saint John', 'The haloed apostle leans forward and commands with an outstretched hand.'),
    sp(0.519, 0.673, 0.07, 'Red bier', 'The body on its wooden stretcher begins to stir beneath the covering.'),
    sp(0.61, 0.766, 0.07, 'Kneeling woman', 'A veiled figure in pink clasps her hands in hope and amazement.'),
], ['Metropolitan Museum of Art: Saint John the Evangelist Raises Satheus to Life', 'https://www.metmuseum.org/art/collection/search/436495'])
A('MET436496', 'Saint John the Evangelist with Acteus and Eugenius', 'Saint John blesses a kneeling man while three others stand in debate.\nFrancescuccio Ghissi painted this scene from the legends of the apostle for an altarpiece in the Marches. The curved gilded arch, slim figures and bright tunics give the story of repentance a clear and decorative rhythm. Gold fills the sky behind them.', [
    sp(0.738, 0.346, 0.07, 'Saint John', 'The apostle in a long red cloak bends to lay a hand on a head.'),
    sp(0.863, 0.707, 0.07, 'Penitent', 'A bearded man kneels in a brown cloak and lifts his joined hands.'),
    sp(0.195, 0.442, 0.08, 'Young men', 'A figure in orange raises a finger as though making a point.'),
], ['Metropolitan Museum of Art: Saint John the Evangelist with Acteus and Eugenius', 'https://www.metmuseum.org/art/collection/search/436496'])
A('MET436497', 'Saint John the Evangelist Causes a Pagan Temple to Collapse', 'A kneeling apostle prays and an idol tumbles inside its shrine.\nFrancescuccio Ghissi included this dramatic legend in a series on Saint John. The tilting columns and falling statue show the collapse in a single frozen instant, while the astonished priests point and gesture at what has happened. Gold fills the space above.', [
    sp(0.264, 0.37, 0.07, 'Praying apostle', 'The saint lifts his hands as he kneels before the small temple.'),
    sp(0.59, 0.327, 0.06, 'Falling idol', 'A little statue topples from its column within the cracked shrine.'),
    sp(0.773, 0.457, 0.07, 'Witnesses', 'Two men in long red robes react with gestures of alarm.'),
], ['Metropolitan Museum of Art: Saint John the Evangelist Causes a Pagan Temple to Collapse', 'https://www.metmuseum.org/art/collection/search/436497'])
A('MET436514', 'Saints Catherine of Alexandria, Barbara, Agatha, and Margaret', 'Four women saints stand in separate arched panels against burnished gold.\nGiovanni di Paolo of Siena painted these late in his long career. Each holds the sign by which she was known, and their slender shapes, red and pink robes and tilted heads form a graceful, rhythmic row. Their gold haloes are finely tooled.', [
    sp(0.122, 0.457, 0.06, 'Saint Catherine', 'A queen in a gold crown holds the wheel of her martyrdom.'),
    sp(0.376, 0.483, 0.06, 'Saint Barbara', 'She carries a small model tower, the prison where she was kept.'),
    sp(0.875, 0.483, 0.06, 'Fourth saint', 'A white veil and dark mantle set this figure apart from her companions.'),
], ['Metropolitan Museum of Art: Saints Catherine of Alexandria, Barbara, Agatha, and Margaret', 'https://www.metmuseum.org/art/collection/search/436514'])
A('MET436554', 'Bullfight in a Divided Ring', 'A vast crowd watches two bullfights at once in a ring split by a barrier.\nFrancisco de Goya was a passionate follower of the sport and painted it repeatedly. Quick dabs of paint suggest hundreds of spectators, the horsemen and matadors on the sand, and a hazy town under a clouded sky.', [
    sp(0.147, 0.680, 0.06, 'Bull', 'A dark animal lowers its head at the left side of the arena.'),
    sp(0.507, 0.517, 0.07, 'Barrier', 'A long wooden fence cuts the sandy ground into two halves.'),
    sp(0.507, 0.883, 0.09, 'Spectators', 'Heads and hats crowd the front row along the bottom of the picture.'),
], ['Metropolitan Museum of Art: Bullfight in a Divided Ring', 'https://www.metmuseum.org/art/collection/search/436554'])
A('MET436567', 'Scenes from the Life of Saint John the Baptist', 'Episodes from the infancy of John the Baptist unfold beneath an elegant arcade.\nFrancesco Granacci, a friend of Michelangelo from their youth, painted this for a Florentine decorative series around 1506. Grey columns divide the story into bright compartments, with a temple on the left and a birth chamber in the centre.', [
    sp(0.193, 0.276, 0.06, 'Temple', 'A small domed structure stands on steps at the left of the scene.'),
    sp(0.366, 0.632, 0.07, 'The greeting', 'Two women in blue and green embrace in front of the arcade.'),
    sp(0.631, 0.592, 0.07, 'Birth chamber', 'A red canopy bed holds the mother after the child is born.'),
], ['Metropolitan Museum of Art: Scenes from the Life of Saint John the Baptist', 'https://www.metmuseum.org/art/collection/search/436567'])
A('MET436568', 'Saint John the Baptist Bearing Witness', "John stands in a rocky landscape and speaks to groups of listeners.\nFrancesco Granacci trained in Ghirlandaio's workshop, where clear storytelling was prized. Pink, blue and yellow garments brighten the stony foreground, and distant water and trees open the scene into a spacious Tuscan world. Trees and birds fill the sky.", [
    sp(0.488, 0.453, 0.07, 'The Baptist', 'A lean figure in a red mantle raises his arm to testify.'),
    sp(0.285, 0.679, 0.07, 'Listeners', 'Women seated on the rocks turn toward the preacher with attention.'),
    sp(0.814, 0.594, 0.07, 'Debaters', 'A cluster of men in bright robes discuss what they have heard.'),
], ['Metropolitan Museum of Art: Saint John the Baptist Bearing Witness', 'https://www.metmuseum.org/art/collection/search/436568'])
A('MET436791', 'The Annunciation', 'An angel greets Mary in a richly furnished Flemish bedchamber.\nJoos van Cleve worked in Antwerp and delighted in exact detail. A red canopy bed, patterned tile floor, shuttered window and a small altarpiece surround the kneeling Virgin, while the white dove of the Spirit hovers above. The scene feels both homely and sacred.', [
    sp(0.194, 0.395, 0.08, 'Gabriel', 'The angel in white raises a hand and holds a slender staff.'),
    sp(0.712, 0.555, 0.07, 'Mary', 'Kneeling at a prayer desk, she turns her eyes down to her book.'),
    sp(0.632, 0.330, 0.05, 'Dove', 'A white bird glows within a golden circle of light.'),
], ['Metropolitan Museum of Art: The Annunciation', 'https://www.metmuseum.org/art/collection/search/436791'])
A('MET436835', 'The Ascension of Christ', 'A group of followers gazes upward as the feet of Christ vanish into cloud.\nHans Süss von Kulmbach, a pupil of Dürer, painted this for a church in Krakow in 1513. The lowered viewpoint and strong reds, greens and yellows make the witnesses appear to strain toward heaven. The grass below is finely drawn.', [
    sp(0.548, 0.055, 0.06, 'Vanishing feet', 'Only the lower part of the risen Christ remains in the sky.'),
    sp(0.320, 0.586, 0.08, 'Kneeling apostle', 'A figure in a rich yellow and red mantle looks up in awe.'),
    sp(0.723, 0.695, 0.08, 'Mary', 'Her green cloak and white veil stand out at the lower right.'),
], ['Metropolitan Museum of Art: The Ascension of Christ', 'https://www.metmuseum.org/art/collection/search/436835'])
A('MET436897', 'Saint Lawrence Enthroned with Saints and Donors', 'A young deacon sits in a shell niche, flanked by two saints in pink.\nFra Filippo Lippi, a friar turned painter, was among the great masters of fifteenth-century Florence. Three small kneeling patrons in red press close to the throne, joining the heavenly company under a curved gold ground. The colours glow warmly on the panel.', [
    sp(0.555, 0.170, 0.07, 'Saint Lawrence', 'A round halo surrounds the calm face of the seated deacon.'),
    sp(0.188, 0.694, 0.07, 'Donors', 'Small figures in scarlet kneel at the left with folded hands.'),
    sp(0.808, 0.389, 0.07, 'Attendant saint', 'A youth with a red cap holds a palm at the right.'),
], ['Metropolitan Museum of Art: Saint Lawrence Enthroned with Saints and Donors', 'https://www.metmuseum.org/art/collection/search/436897'])
A('MET436970', 'Penelope', 'A woman in a blue silk dress bends over her needlework in a pale room.\nCharles-François Marchal gave this modern Parisienne the name of the faithful wife of Ulysses, who wove while waiting. The tall narrow format, gleaming fabric and small table of threads make a study of patient, solitary occupation.', [
    sp(0.580, 0.155, 0.07, 'Bowed head', 'Her dark hair is gathered up as she looks closely at her work.'),
    sp(0.510, 0.712, 0.09, 'Silk gown', 'A long sweep of glossy blue falls in folds to the carpet.'),
    sp(0.863, 0.502, 0.05, 'Sewing table', 'Red and yellow threads lie on a little stand beside her.'),
], ['Metropolitan Museum of Art: Penelope', 'https://www.metmuseum.org/art/collection/search/436970'])
A('MET437004', 'Saint Adalbert and Saint Procopius', 'A bishop and an abbot stand side by side against a golden ground.\nThis unknown Austrian painter, named after an altarpiece for Eggenburg, worked in the Tyrol in the late fifteenth century. Brocade, crozier and mitre are rendered in careful detail, and small monsters crouch at the feet of the abbot.', [
    sp(0.254, 0.195, 0.07, 'Bishop', 'A tall jewelled mitre crowns Saint Adalbert, who holds an open book.'),
    sp(0.749, 0.217, 0.07, 'Abbot', 'A red cap and dark habit identify Saint Procopius with his staff.'),
    sp(0.818, 0.883, 0.07, 'Demons', "Little dragon-like creatures lie tamed beneath the abbot's feet. Their mouths gape."),
], ['Metropolitan Museum of Art: Saint Adalbert and Saint Procopius', 'https://www.metmuseum.org/art/collection/search/437004'])
A('MET437005', 'The Burial of Saint Wenceslas', 'Mourners lower the body of a haloed ruler into a stone tomb.\nThis Tyrolean master painted the funeral of the patron saint of Bohemia about 1490. A vaulted church with pointed windows, slender pillars and a green draped altar gives the solemn scene a vivid sense of place. Small haloed figures watch from behind.', [
    sp(0.804, 0.698, 0.09, 'The saint', 'He lies in a crimson robe as hands gently support him.'),
    sp(0.541, 0.413, 0.05, 'Column', 'A slim stone pillar divides the church interior in two.'),
    sp(0.857, 0.162, 0.09, 'Gothic windows', 'Tall pointed openings with tracery fill the wall behind. Light enters there.'),
], ['Metropolitan Museum of Art: The Burial of Saint Wenceslas', 'https://www.metmuseum.org/art/collection/search/437005'])
A('MET437010', 'The Arrival in Bethlehem', 'Mary and Joseph make their way toward a fanciful town in an immense landscape.\nThis Antwerp painter followed the new fashion for wide world landscapes around 1540. Winding rivers, red bridges, jagged peaks and countless tiny travellers make the sacred journey a small episode within all creation. The sky glows pale over the hills.', [
    sp(0.144, 0.851, 0.07, 'Holy travellers', 'A small party with a donkey walks along the path at the left.'),
    sp(0.467, 0.211, 0.09, 'Rocky peak', 'A strange castle-like crag towers in the blue-green distance. It dominates the view.'),
    sp(0.707, 0.925, 0.07, 'Red bridge', 'An arched crossing spans the water at the bottom of the view.'),
], ['Metropolitan Museum of Art: The Arrival in Bethlehem', 'https://www.metmuseum.org/art/collection/search/437010'])
A('MET437028', "Abner's Messenger before David, the Queen of Sheba, and the Annunciation", 'Kings, messengers and kneeling donors crowd two tall painted panels.\nThis anonymous Netherlandish master is named for a series on the life of Saint Barbara. Old Testament scenes of homage to David and Solomon are filled with brocade and jewels, while clerics in brown pray at the bottom. The settings are built like churches.', [
    sp(0.148, 0.25, 0.07, 'King David', 'A monarch in a red cloak holds a sceptre on his throne.'),
    sp(0.731, 0.48, 0.07, 'Queen of Sheba', 'The kneeling queen offers a golden vessel to King Solomon.'),
    sp(0.223, 0.772, 0.07, 'Donors', 'Two clergy in dark habits kneel with crosses hung on their chests.'),
], ["Metropolitan Museum of Art: Abner's Messenger before David, the Queen of Sheba, and the Annunciation", 'https://www.metmuseum.org/art/collection/search/437028'])
A('MET437032', 'Saint Paul with a Donor; Christ Appearing to His Mother', 'Two narrow wings show a kneeling patron and a risen Christ greeting Mary.\nThe unnamed painter is known from a series on Saint Ursula made in Bruges. Arched vaults, patterned floors and distant towns unite the pair, while clear reds and deep blues give each figure a jewel-like presence. Small figures move in the distance.', [
    sp(0.221, 0.177, 0.06, 'Saint Paul', 'A grey-bearded apostle stands behind the patron with his sword.'),
    sp(0.646, 0.355, 0.07, 'Risen Christ', 'A red cloak opens to show the wounds as he raises a hand.'),
    sp(0.833, 0.595, 0.07, 'Mary', 'Kneeling in a white veil and black gown, she greets her son.'),
], ['Metropolitan Museum of Art: Saint Paul with a Donor; Christ Appearing to His Mother', 'https://www.metmuseum.org/art/collection/search/437032'])
A('MET437178', 'The Newborn Baby', 'A household gathers around a new baby in a dim, richly furnished room.\nMatthijs Naiveu, trained in Leiden, painted Dutch family customs with care. A canopied bed, a Turkish carpet on the table, gleaming jugs and a sculpted cherub surround the mother and helpers who celebrate the birth. Guests can be seen in the next room.', [
    sp(0.632, 0.530, 0.07, 'Mother and child', 'A woman in satin holds the swaddled infant on her knees.'),
    sp(0.213, 0.835, 0.08, 'Carpet', 'A heavy patterned rug drapes the table at the left.'),
    sp(0.427, 0.096, 0.06, 'Cherub', 'A small winged figure hangs above the bed like a charm.'),
], ['Metropolitan Museum of Art: The Newborn Baby', 'https://www.metmuseum.org/art/collection/search/437178'])
A('MET437219', 'The Dispatch-Bearer', 'Officers sit at a table in a village street as a captured man is searched.\nAlphonse de Neuville was famous for pictures of the Franco-Prussian War of 1870. Painted in 1880, the tense moment shows a French messenger held by soldiers who examine his clothes for hidden letters. A church spire rises beyond the houses.', [
    sp(0.702, 0.52, 0.07, 'Captured man', 'A man in a blue smock is held firmly by two soldiers.'),
    sp(0.468, 0.52, 0.08, 'Officers', 'Uniformed men sit and stand around a table covered in white.'),
    sp(0.58, 0.827, 0.07, 'Belongings', 'Clothes and a pack lie scattered on the cobbles in front.'),
], ['Metropolitan Museum of Art: The Dispatch-Bearer', 'https://www.metmuseum.org/art/collection/search/437219'])
A('MET437222', 'Saint Ursula and Her Maidens', 'A crowned saint spreads her cloak before a throng of fair-haired companions.\nNiccolò di Pietro was a Venetian painter of the early International Gothic. Gold-studded pink and blue fabrics, a red ground and two white banners with red crosses give the legend a festive, courtly richness. The result is like a precious textile.', [
    sp(0.489, 0.162, 0.07, 'Saint Ursula', 'A large golden halo frames the face of the princess.'),
    sp(0.186, 0.272, 0.08, 'Maidens', 'Rows of young women with braided hair gather close on each side.'),
    sp(0.502, 0.794, 0.09, 'Patterned cloak', 'Deep blue cloth sprinkled with gold covers her spreading mantle.'),
], ['Metropolitan Museum of Art: Saint Ursula and Her Maidens', 'https://www.metmuseum.org/art/collection/search/437222'])
A('MET437243', 'Saint Romuald', 'An old hermit in a white habit gazes to one side with a flowing grey beard.\nThe painter called Pseudo-Palmeruccio worked in Gubbio in the early fourteenth century. A network of fine cracks now covers the surface, but the strong face and simple robe of the founder of a strict order remain vivid.', [
    sp(0.479, 0.260, 0.06, 'Face', 'Keen eyes beneath a bare brow look away from the viewer.'),
    sp(0.497, 0.450, 0.08, 'Beard', 'A great blue-grey beard spreads down over the white habit.'),
    sp(0.247, 0.606, 0.05, 'Book', 'He cradles a closed volume against his side with one hand.'),
], ['Metropolitan Museum of Art: Saint Romuald', 'https://www.metmuseum.org/art/collection/search/437243'])
A('MET437298', 'The Presentation in the Temple', 'Mary offers her infant to the aged Simeon before a pink temple.\nAlvaro Pirez came from Portugal and made his career in Tuscany in the early fifteenth century. Soft folds of yellow, green, blue and rose move across a row of haloed figures gathered for the ceremony. A dark grove rises behind the walls.', [
    sp(0.672, 0.403, 0.06, 'Simeon', 'An old man in a pink robe receives the child in his arms.'),
    sp(0.519, 0.588, 0.07, 'Mary', 'Her deep blue mantle makes a strong shape at the centre.'),
    sp(0.120, 0.452, 0.07, 'Joseph', 'A bearded man in pale yellow follows behind the women.'),
], ['Metropolitan Museum of Art: The Presentation in the Temple', 'https://www.metmuseum.org/art/collection/search/437298'])
A('MET437490', 'The Annunciation', 'The angel Gabriel appears to Mary in a quiet room with a red canopy.\nHans Memling worked in Bruges, where this early picture was made. A rich brocade cope, deep blue gown, tiled floor, lilies and a glimpse of street through the doorway are painted with luminous precision. A small church appears outside.', [
    sp(0.233, 0.271, 0.07, 'Gabriel', 'The angel wears a splendid red and gold robe like a priest.'),
    sp(0.667, 0.48, 0.07, 'Mary', 'She kneels with lowered eyes and one hand raised in surprise.'),
    sp(0.9, 0.835, 0.05, 'Lilies', 'White flowers in a metal jug stand for the purity of Mary.'),
], ['Metropolitan Museum of Art: The Annunciation', 'https://www.metmuseum.org/art/collection/search/437490'])
A('MET437603', 'The Burial of Saint Martha', 'A holy company lays a saint in a tomb with Christ at her head.\nSano di Pietro ran the busiest workshop in fifteenth-century Siena. This small predella scene tells the legend that Christ himself came to conduct the funeral of Martha, assisted by angels and a bishop in gold. Cypress trees stand against the blue sky.', [
    sp(0.275, 0.355, 0.07, 'Christ', 'Haloed and robed in blue, he supports the head of the saint.'),
    sp(0.508, 0.418, 0.08, 'Saint Martha', 'Her body in a red shroud rests across the stone tomb.'),
    sp(0.803, 0.355, 0.07, 'Bishop', 'A figure in a gold mitre holds her feet at the right.'),
], ['Metropolitan Museum of Art: The Burial of Saint Martha', 'https://www.metmuseum.org/art/collection/search/437603'])
A('MET437838', 'Woman in the Garden of Monsieur Forest', 'A woman in a pink dress sits in a leafy garden and looks to one side.\nHenri de Toulouse-Lautrec painted a number of models in the garden of his neighbour in Montmartre. Thin, streaky paint leaves the brown surface showing, so that figure and greenery seem caught in a passing moment.', [
    sp(0.435, 0.466, 0.07, 'Profile face', 'Her sharp features are turned away with a distant expression.'),
    sp(0.223, 0.372, 0.09, 'Garden', 'Loose strokes of green suggest leaves and bushes behind her.'),
    sp(0.310, 0.813, 0.1, 'Pink blouse', 'Long diagonal brushstrokes describe the soft cloth of her dress.'),
], ['Metropolitan Museum of Art: Woman in the Garden of Monsieur Forest', 'https://www.metmuseum.org/art/collection/search/437838'])
A('MET437850', 'Saint Louis of Toulouse', 'A youthful bishop holds a crozier and looks down within a painted arch.\nCosmè Tura, chief painter of Ferrara, gave figures a hard, sculpted outline. Louis gave up a royal inheritance to become a Franciscan, and here his grey habit shows beneath the rich cloak of a bishop. The worn border shows the age of the work.', [
    sp(0.468, 0.156, 0.07, "Bishop's mitre", 'A tall white headpiece is set with a red jewel.'),
    sp(0.807, 0.229, 0.05, 'Crozier', 'The slender staff of office is held in his raised hand.'),
    sp(0.505, 0.480, 0.07, 'Red cloak', 'A crimson lining falls over the grey habit of a friar.'),
], ['Metropolitan Museum of Art: Saint Louis of Toulouse', 'https://www.metmuseum.org/art/collection/search/437850'])
A('MET438110', 'Rebecca and the Wounded Ivanhoe', "A woman at a castle window describes the battle to a knight in bed.\nEugène Delacroix, a leading Romantic, was inspired by the novels of Walter Scott. Painted in 1823, the scene contrasts Rebecca's anxious gesture with the restless Ivanhoe, who strains to see while armour hangs on the wall.", [
    sp(0.375, 0.427, 0.07, 'Rebecca', 'In white and gold, she turns from the light to the knight.'),
    sp(0.523, 0.506, 0.07, 'Ivanhoe', 'The wounded man raises himself eagerly from the bed. Bedding spills around him.'),
    sp(0.280, 0.255, 0.07, 'Window', 'A bright opening looks out toward the fighting below. Smoke and light show.'),
], ['Metropolitan Museum of Art: Rebecca and the Wounded Ivanhoe', 'https://www.metmuseum.org/art/collection/search/438110'])
A('MET438561', 'The Denial of Saint Peter', 'A servant girl points at an old man, who recoils among armed soldiers.\nLudovico Carracci, one of the reformers of painting in Bologna, sets the story by firelight at night. Spears, helmets and crowding faces press around Peter as he denies knowing his teacher. The strong poses and glances make the moment urgent.', [
    sp(0.672, 0.424, 0.06, 'Servant girl', 'Her raised finger accuses the apostle before the whole company.'),
    sp(0.491, 0.534, 0.07, 'Saint Peter', 'A grey-bearded man clutches his chest and pulls away in alarm.'),
    sp(0.292, 0.853, 0.07, 'Brazier', 'Glowing embers light the floor at the bottom of the scene.'),
], ['Metropolitan Museum of Art: The Denial of Saint Peter', 'https://www.metmuseum.org/art/collection/search/438561'])
A('MET496203', 'Woman Standing Beside a Balustrade with a Poodle', 'A tall woman in a dark cape stands with a black poodle on a golden ground.\nPaul Ranson belonged to the Nabis, young painters who favoured flat colour and decorative line. The narrow panel, sinuous outlines and stylised leaves bring Japanese prints and the spirit of Art Nouveau to mind.', [
    sp(0.446, 0.073, 0.06, 'Hat', 'A plumed hat tops the figure as she glances aside.'),
    sp(0.535, 0.48, 0.09, 'Long silhouette', 'Her brown skirt falls in one sweeping and winding shape.'),
    sp(0.267, 0.877, 0.06, 'Poodle', 'The clipped black dog stands beside the hem of her dress.'),
], ['Metropolitan Museum of Art: Woman Standing Beside a Balustrade with a Poodle', 'https://www.metmuseum.org/art/collection/search/496203'])
A('MET702752', 'Christ and the Woman of Samaria', 'Christ talks with a woman who rests her water jar on the rim of a well.\nBenedetto Luti was a sought-after painter in Rome in the early eighteenth century, admired for grace and soft colour. A column, a copper bowl and distant hills frame their lively exchange of gestures. The mood is calm and attentive.', [
    sp(0.703, 0.273, 0.07, 'Christ', 'Seated in red and blue, he speaks and explains with his hands.'),
    sp(0.261, 0.338, 0.07, 'Samaritan woman', 'She leans toward him over the jar with close attention.'),
    sp(0.381, 0.794, 0.05, 'Copper bowl', 'A shining vessel of water sits at the foot of the well.'),
], ['Metropolitan Museum of Art: Christ and the Woman of Samaria', 'https://www.metmuseum.org/art/collection/search/702752'])
A('MET441233', 'The Annunciation', 'A kneeling angel greets Mary as the dove descends in a burst of light.\nPeter Candid, born in Bruges and trained in Italy, later served the Bavarian court. Pink drapery, elegant poses and a glowing cloud filled with small heads show the refined Mannerist style of the late sixteenth century.', [
    sp(0.221, 0.398, 0.08, 'Gabriel', 'The angel kneels in flowing white and gold with a lily stem.'),
    sp(0.686, 0.452, 0.08, 'Mary', 'Dressed in rose, she lifts a hand and lowers her eyes.'),
    sp(0.338, 0.172, 0.07, 'Dove', 'A white bird shines at the centre of the radiant cloud.'),
], ['Metropolitan Museum of Art: The Annunciation', 'https://www.metmuseum.org/art/collection/search/441233'])
A('MET441374', 'Reception of Napoleon III and Eugénie by the Kabyle Leaders at Algiers', 'A crowd in white robes and coloured banners assembles before an imperial tent.\nIsidore Pils made this oil sketch for a large canvas recording the visit of 1860 to Algeria, then under French rule. Quick strokes block in the emperor, the empress and the ranks of leaders in bright mountain light.', [
    sp(0.286, 0.415, 0.06, 'Imperial couple', 'Napoleon III and Eugénie stand beneath the raised red canopy.'),
    sp(0.681, 0.284, 0.09, 'Banners', 'Flags of red, yellow and green rise above the gathering.'),
    sp(0.462, 0.695, 0.09, 'Leaders', 'Seated figures in pale robes fill the foreground of the scene.'),
], ['Metropolitan Museum of Art: Reception of Napoleon III and Eugénie by the Kabyle Leaders at Algiers', 'https://www.metmuseum.org/art/collection/search/441374'])
A('MET442183', "A Cardinal's Procession", 'A cardinal in red walks with attendants past a great Roman church.\nOttavio Leoni was celebrated for drawn and painted portraits of Roman society. Painted in 1621, the dark row of faces in white collars was clearly studied from life, set against a clear sky and pale stone. Statues and foliage frame the view.', [
    sp(0.574, 0.556, 0.06, 'Cardinal', 'An elderly man in scarlet and lace leads the solemn group.'),
    sp(0.724, 0.316, 0.09, 'Church', 'A tall domed facade rises in the light behind the figures.'),
    sp(0.156, 0.545, 0.08, 'Attendants', 'Men in black with white collars look out in turn.'),
], ["Metropolitan Museum of Art: A Cardinal's Procession", 'https://www.metmuseum.org/art/collection/search/442183'])
A('MET856295', 'Bust-Length Study of a Man', 'A man looks up and out with a steady, searching gaze against an earthy ground.\nFrançois-Auguste Biard painted this study in 1848, the year France abolished slavery, a subject he treated elsewhere. The careful head contrasts with the lower edge left bare, showing how the figure was built up. The effect is direct and intimate.', [
    sp(0.452, 0.309, 0.08, 'Gaze', 'Wide dark eyes are turned upward with a thoughtful intensity.'),
    sp(0.427, 0.434, 0.05, 'Face', 'Warm light models the nose, lips and short beard closely.'),
    sp(0.279, 0.940, 0.06, 'Unpainted edge', 'Ragged patches of pale canvas show where the brush stopped.'),
], ['Metropolitan Museum of Art: Bust-Length Study of a Man', 'https://www.metmuseum.org/art/collection/search/856295'])
A('MET782304', 'Young Woman with Her Hand over Her Mouth', 'A young woman presses a gloved hand to her lips, lost in thought.\nEdgar Degas was fascinated by unguarded gestures of everyday life. Painted about 1875, the thinly brushed canvas leaves parts sketchy, concentrating attention on the eyes and the pale glove against a dark dress. The background is barely suggested.', [
    sp(0.478, 0.313, 0.06, 'Eyes', 'Heavy lids and a slight flush suggest worry or weariness.'),
    sp(0.390, 0.542, 0.08, 'Gloved hand', 'Soft strokes of white and grey cover her mouth and chin.'),
    sp(0.493, 0.133, 0.08, 'Auburn hair', 'Her reddish hair is swept up loosely above the forehead.'),
], ['Metropolitan Museum of Art: Young Woman with Her Hand over Her Mouth', 'https://www.metmuseum.org/art/collection/search/782304'])

# Batch 152: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q119052062', 'The Temptation of Andrew Marvell', 'A man in black stands firm at a table as a richly dressed visitor offers him a bag.\nCharles Landseer painted this around 1841. It shows the poet and Member of Parliament Andrew Marvell, famous for his independence, being offered a bribe in his modest room. John Sheepshanks gave the picture to the museum in 1857.', [
    sp(0.742, 0.317, 0.1, 'Marvell', 'He draws himself up, refusing to be moved by the offer.'),
    sp(0.458, 0.549, 0.08, 'The offer', "The visitor's hand pushes a purse across the green tablecloth."),
    sp(0.203, 0.72, 0.14, 'Red cloak', "The courtier's vivid scarlet cloak contrasts with the plain room."),
], 'https://collections.vam.ac.uk/')
A('Q119052537', 'Portsmouth Harbour: The Hulks', 'Old stripped warships lie moored on choppy water before a town.\nEdward William Cooke painted this on a wooden panel in 1836. Hulks were retired ships with their rigging removed, kept afloat for storage and other uses. Cooke was a careful painter of boats, and every timber here is closely observed.', [
    sp(0.417, 0.588, 0.14, 'The hulk', 'A battered old hull sits low, with a red ensign flying.'),
    sp(0.732, 0.91, 0.08, 'Floating mast', 'A great spar drifts half submerged in the foreground waves.'),
    sp(0.93, 0.547, 0.07, 'Tower', 'A tall pointed spire marks the town beyond the harbour.'),
], 'https://collections.vam.ac.uk/')
A('Q119023827', 'British Officers Presented to Pope Pius VI', "A young officer kneels as the Pope holds up his plumed helmet.\nJames Northcote painted this in 1800, showing a ceremony of summer 1794. Three officers of the 12th Light Dragoons, stationed at Civita Vecchia, were honoured in Rome with gold medals for their regiment's good conduct. The Pope takes the helmet in both hands.", [
    sp(0.714, 0.292, 0.09, 'Pope Pius VI', 'He raises his eyes while praying for the cause of justice.'),
    sp(0.503, 0.323, 0.07, 'The helmet', "The kneeling captain's helmet becomes the centre of the ceremony."),
    sp(0.127, 0.417, 0.09, 'Officers', 'Two comrades stand by in braided jackets with curved sabres.'),
], 'https://collections.vam.ac.uk/')
A('Q119033391', 'The Fight Interrupted', 'A schoolmaster in black marches into a playground and seizes a boy.\nWilliam Mulready exhibited this at the Royal Academy in 1816. The joke is that the master has caught the wrong culprit. The picture was much admired and probably helped Mulready to be elected a full Royal Academician that year.', [
    sp(0.32, 0.43, 0.09, 'The master', 'His stern figure towers over the boys he has interrupted.'),
    sp(0.215, 0.57, 0.07, 'Wrong boy', 'The dishevelled lad looks down, clutched firmly by the shoulder.'),
    sp(0.559, 0.816, 0.1, 'Picking up', 'A boy stoops to gather clothes and belongings from the ground.'),
], 'https://collections.vam.ac.uk/')
A('Q119038687', 'A Market Boat on the Scheldt', 'A laden rowing boat pitches through rough water beneath a cloudy sky.\nClarkson Stanfield painted this in 1826. It shows people and goods crossing the Scheldt, the great river of Antwerp. Stanfield had been a sailor before becoming a painter, and he knew how boats and waves behave. The wind is brisk.', [
    sp(0.35, 0.487, 0.1, 'Passengers', 'A figure stands to shield their eyes among baskets and bundles.'),
    sp(0.163, 0.494, 0.12, 'Sailing boat', 'A vessel with pale brown sails follows close behind them.'),
    sp(0.722, 0.848, 0.11, 'Buoy', 'A dark floating shape bobs in the swell near the front.'),
], 'https://collections.vam.ac.uk/')
A('Q119040172', 'Lifeboat and Manby Apparatus', 'A wild sea breaks on the shore as a lifeboat heads towards a ship in trouble.\nTurner painted this around 1831. The Manby apparatus, invented after a wreck at Great Yarmouth, fired a line to a stranded vessel. Blue lights signal distress, and the architect John Nash once owned the picture.', [
    sp(0.159, 0.324, 0.1, 'Blue light', 'A ghostly flare burns brightly against the dark storm cloud.'),
    sp(0.301, 0.539, 0.08, 'Lifeboat', 'A tiny crowded boat battles up into the breaking waves.'),
    sp(0.814, 0.674, 0.08, 'On the beach', 'Small figures stand watching helplessly from the wet, shining sand.'),
], 'https://collections.vam.ac.uk/')
A('Q119031335', 'The Refusal', "A young woman turns coolly away from a man who sits waiting.\nDavid Wilkie painted this in 1814, taking the story from Robert Burns's song Duncan Gray. Proud Maggie at first rejects Duncan's proposal but later changes her mind. Wilkie's friend, the painter Mulready, posed as Duncan. Her parents urge her on.", [
    sp(0.406, 0.417, 0.08, 'Maggie', 'She sits stiffly, clasping her hands and avoiding his eye.'),
    sp(0.837, 0.449, 0.09, 'Duncan', 'The rejected suitor touches his face with a wounded look.'),
    sp(0.545, 0.261, 0.09, 'Her father', 'An old man in a striped cap leans in to plead.'),
], 'https://collections.vam.ac.uk/')
A('Q119034296', 'Disappointed Love', 'A young woman in white bends over, weeping, beside a dark pond.\nFrancis Danby painted this in 1821, and it was the first picture he exhibited. Her bonnet and shawl lie beside her with a small portrait of her lover, while a torn letter floats away on the water. Dark trees close around her.', [
    sp(0.36, 0.56, 0.1, 'The mourner', 'Her head sinks onto her knees in the pose of melancholy.'),
    sp(0.173, 0.71, 0.09, 'Red shawl', 'A vivid splash of scarlet lies thrown aside on the bank.'),
    sp(0.569, 0.804, 0.1, 'Torn letter', 'Pale scraps of torn paper drift away among the lily pads.'),
], 'https://collections.vam.ac.uk/')
A('Q28016071', "The Prince of Wales's Phaeton", 'Two black horses, a coachman, a groom and a lively dog wait beside a carriage.\nGeorge Stubbs painted this in 1793 for the future George the Fourth. The phaeton was a fashionable, fast carriage that the Prince drove himself. The white Spitz dog was his pet, Fino. A pale sky opens behind them.', [
    sp(0.437, 0.606, 0.08, 'Coachman', "A stout figure in a red coat holds the horse's head."),
    sp(0.728, 0.8, 0.09, 'Fino', 'The excited little dog leaps up eagerly towards the young groom.'),
    sp(0.875, 0.555, 0.12, 'The phaeton', 'The light carriage stands ready, with its great red wheels.'),
], 'https://www.rct.uk/collection/400994')
A('Q28016106', 'A Woman at her Toilet', 'Through a stone arch a young woman sits on her bed pulling on a stocking.\nJan Steen painted this in 1663. The arch keeps the viewer outside, while a skull, a lute with a broken string and a snuffed candle warn that pleasures which lead us astray do not last.', [
    sp(0.403, 0.553, 0.09, 'Her glance', "She looks up from her task and meets the viewer's eye."),
    sp(0.63, 0.86, 0.09, 'The lute', 'A lute and sheet of music lie abandoned on the threshold.'),
    sp(0.513, 0.23, 0.1, 'Chandelier', 'A fine brass chandelier hangs above the blue curtained bed.'),
], 'https://www.rct.uk/collection/404804')
A('Q28017666', 'The Reception of Louis-Philippe at Windsor', "A royal gathering in a grand red room greets a visiting king.\nFranz Xaver Winterhalter painted this smaller version of a large picture now at Versailles. It records Louis-Philippe's visit to Queen Victoria in October 1844. Ministers, among them Wellington and Peel, stand on the left. The room is hung with tapestries.", [
    sp(0.464, 0.608, 0.07, 'Queen Victoria', 'The young queen presents her children to the royal guest.'),
    sp(0.62, 0.628, 0.08, 'Louis-Philippe', 'The French king in his uniform bows towards the royal family.'),
    sp(0.437, 0.77, 0.06, 'The children', 'Small figures in white stand at the centre of attention.'),
], 'https://col.rct.uk/collection/401378/the-reception-of-louis-philippe-king-of-the-frenchat-windsor-castle-8-october-1844')
A('Q28026299', 'The Mock Election', "A riotous crowd in a prison yard stages a parody of an election.\nBenjamin Haydon painted this in 1827 after watching his fellow debtors in the King's Bench Prison. Candidates and officials in makeshift finery hold their poll. George the Fourth bought the picture the following year. Flags and staves wave overhead.", [
    sp(0.58, 0.34, 0.1, 'The officials', 'Men in borrowed costume preside over the noisy, mocking vote.'),
    sp(0.8, 0.56, 0.1, 'Dandy in white', 'A lounging man in white sits at the table watching it all.'),
    sp(0.183, 0.654, 0.1, 'Onlookers', 'A boy and a family press at the edge of the crowd.'),
], 'https://col.rct.uk/collection/405824/the-mock-election')
A('Q28029041', 'Augusta, Duchess of Cambridge', 'A young woman in a white satin gown leans against an ermine cloak.\nWilliam Beechey painted this in 1818, the year Augusta of Hesse-Kassel married Adolphus, Duke of Cambridge. After the death of Princess Charlotte, several royal dukes married in haste to secure the succession. A red curtain hangs behind her.', [
    sp(0.409, 0.25, 0.09, 'Augusta', 'A jewelled comb sits high among her glossy dark curls.'),
    sp(0.441, 0.449, 0.1, 'White gown', 'The high-waisted satin dress is in the fashion of the time.'),
    sp(0.16, 0.48, 0.1, 'Ermine', 'The fur-trimmed royal mantle and coronet rest there beside her.'),
], 'https://www.rct.uk/collection/404680')
A('Q28029221', 'The Connoisseurs', 'An elderly artist sketches while two large dogs peer over his shoulders.\nEdwin Landseer painted this self-portrait in 1865. The dogs seem to judge the drawing, with the gentle suggestion that an untrained eye may judge best. He gave it to the future Edward the Seventh in 1867. It is a witty picture.', [
    sp(0.498, 0.303, 0.1, 'Landseer', 'He gazes out, apparently into a mirror, while he keeps drawing.'),
    sp(0.21, 0.282, 0.09, 'Dark dog', 'One solemn critic studies the sketch closely from the left side.'),
    sp(0.829, 0.292, 0.09, 'Second dog', 'A brown and white companion looks on from the right.'),
], 'https://col.rct.uk/collection/403220/the-connoisseurs-portrait-of-the-artist-with-two-dogs')
A('Q111972887', 'Portrait Miniature of a Young Man', 'A youth with cropped hair looks down against a clear blue circle.\nHans Holbein the Younger painted this tiny watercolour on vellum, under four centimetres across, around 1535 to 1540. The name of the sitter is disputed: Hans Schwarzwaldt has been suggested, and also Gregory Cromwell. It is painted with great delicacy.', [
    sp(0.547, 0.376, 0.1, 'Lowered eyes', 'The downcast gaze gives him a quiet and thoughtful air.'),
    sp(0.501, 0.678, 0.09, 'Laces', 'Fine pale cords hang from the collar of his black coat.'),
    sp(0.303, 0.292, 0.09, 'Blue ground', 'The vivid plain blue makes the pale face stand out sharply.'),
], 'https://en.wikipedia.org/wiki/Portrait_Miniature_of_Hans_Schwarzwaldt')
A('Q17275917', 'Portrait of a Woman from Southern Germany', 'A woman in a pale cap and veil sits with her hands folded against a blue ground.\nPainted around 1520 to 1525, this was long thought to be by Holbein. Her fur-lined jacket tied with a red cord and her old-fashioned headdress were typical of townswomen in southern Germany. The colours are clear.', [
    sp(0.481, 0.271, 0.09, 'Headdress', 'The close cap and veil cover every strand of hair.'),
    sp(0.406, 0.762, 0.07, 'Red cord', 'A thin red cord fastens the dark jacket at her waist.'),
    sp(0.364, 0.897, 0.08, 'Folded hands', 'Her hands rest quietly, with a ring on one finger.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/275-portrait-of-a-woman-from-southern-germany')
A('Q17275960', 'Stadholder William V', 'A young man in a blue coat with orange cuffs rests a hand on his hat.\nJohann Georg Ziesenis painted William the Fifth of Orange around 1768, shortly after his marriage to Wilhelmina of Prussia. William collected Dutch and Flemish pictures that became the basis of the Mauritshuis. He was about twenty.', [
    sp(0.557, 0.25, 0.11, 'The prince', 'Powdered and curled hair frames a round and youthful face.'),
    sp(0.69, 0.49, 0.08, 'The star', 'An order glitters on the breast of his blue coat.'),
    sp(0.154, 0.772, 0.11, 'Hat', 'A black hat with gold braid rests on top of his cane.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/462-portrait-of-stadholder-william-v-1748-1806')
A('Q17275975', 'Flower Still Life with a Timepiece', 'Poppies, roses and tulips spill from a glass vase on a stone ledge.\nAbraham van Beyeren painted this quickly, around 1663. The flowers bloom at different times of year, so the bouquet could never have existed. A pocket watch with its ribbon hints that beauty passes. The dark ground makes the petals glow.', [
    sp(0.535, 0.125, 0.09, 'Poppy', 'A ragged scarlet poppy crowns the top of the whole arrangement.'),
    sp(0.216, 0.814, 0.07, 'The watch', 'A small open pocket watch lies quietly on the stone ledge.'),
    sp(0.684, 0.803, 0.08, 'Fallen bloom', 'A red poppy droops over the edge of the stone.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/548-flower-still-life-with-a-timepiece')
A('Q17276052', 'River View with Church and Ferry', 'A wide river slides past trees and a distant church under a great sky.\nSalomon van Ruysdael painted this in 1649. Slanting riverbanks and wind-blown clouds create a sense of space. The church and little castle are imaginary, yet the scene feels thoroughly Dutch. Boats drift on the calm water.', [
    sp(0.447, 0.719, 0.1, 'The church', 'A spire rises above the trees on the far bank.'),
    sp(0.386, 0.906, 0.09, 'Ferry', 'Cattle and people cross the river together on a flat boat.'),
    sp(0.885, 0.748, 0.09, 'Sailing boat', 'A pale sail catches the evening light above the still water.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/738-river-view-with-church-and-ferry')
A('Q17276076', 'Travellers Outside an Inn', 'A mixed crowd with horses and wagons halts before a tumbledown inn.\nIsack van Ostade painted this in 1646. Men chat on the grass, a woman perched on a wagon looks down at a beggar, and a man on the road moves along using wooden blocks. Isack was the younger brother of Adriaen.', [
    sp(0.498, 0.737, 0.08, 'White horse', 'A pale horse stands out at the centre of the bustle.'),
    sp(0.814, 0.457, 0.1, 'The inn', 'The old building with its broken roof leans above everyone.'),
    sp(0.07, 0.678, 0.08, 'Old willow', 'A gnarled pollard willow stump marks the left side of the road.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/789-travellers-outside-an-inn')
A('Q17276114', "Nymphs Cutting Off Pan's Beard", 'Nymphs crowd around the sleeping god of the fields and tie him down.\nJacob Jordaens painted this around 1640. The nymphs had long teased Pan for his clumsy goat-legged dancing. While he napped they bound him and cut off his beard, as Apollo watched from the hillside. The nymphs are delighted.', [
    sp(0.681, 0.64, 0.08, 'Pan', 'The earthy god struggles as the nymphs crowd upon him.'),
    sp(0.736, 0.352, 0.08, 'Apollo', 'The handsome sun god looks on calmly from the hillside above.'),
    sp(0.132, 0.848, 0.08, 'Goats', "Some of Pan's own animals wait at the edge of the glade."),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/849-nymphs-cutting-off-pan-s-beard')
A('Q17276232', 'Feast of the Gods', 'Gods and goddesses feast and lounge in a scene painted almost wholly in red.\nAbraham Bloemaert signed this in 1598. It may show the wedding feast of Peleus and Thetis. Such single-colour sketches usually served as studies, but Bloemaert treated this one as a finished work. The company is crowded and lively.', [
    sp(0.254, 0.236, 0.09, 'Flying god', 'A winged messenger figure swoops in above the whole lively company.'),
    sp(0.386, 0.778, 0.11, 'Reclining figure', 'A nude stretches out in the foreground with her back turned.'),
    sp(0.285, 0.917, 0.08, 'Horn of plenty', 'Fruit spills out from a great curling horn of plenty below.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/1046-feast-of-the-gods-possibly-the-feast-at-the-wedding-of-peleus-and-thetis')
A('Q17276095', 'The Oyster Meal', 'A man leans in to offer oysters to a woman in a red fur-trimmed jacket.\nFrans van Mieris painted this small panel in 1661. Oysters were thought to stir desire. It is a companion to another of his scenes of courtship, and the couple are said to be the painter and his wife.', [
    sp(0.426, 0.344, 0.08, 'The suitor', 'He smiles knowingly as he bends close over her left shoulder.'),
    sp(0.284, 0.672, 0.07, 'Oysters', 'A silver plate of opened shellfish sits between the two of them.'),
    sp(0.09, 0.678, 0.07, 'White jug', 'A gleaming white jug stands on the carpet-covered table beside them.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/819-the-oyster-meal')
A('Q26706939', 'Peasants and Cattle by the River Merwede', 'Cows rest on a riverbank while a horseman pauses against the evening sky.\nAelbert Cuyp painted this around 1658 to 1660, bathing the scene in warm low light learned from painters of Italy. In the distance stand the ruins of the Merwede castle near Dordrecht. Two cowherds stand close by.', [
    sp(0.6, 0.407, 0.11, 'Horseman', 'A rider on a black horse is silhouetted against the sky.'),
    sp(0.5, 0.7, 0.11, 'Resting cattle', 'The sunlit backs of the resting cows glow softly like gold.'),
    sp(0.071, 0.611, 0.08, 'Ruins', 'Far away, broken towers rise above the line of the water.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/l60-peasants-and-cattle-by-the-river-merwede')
A('Q28072458', "Confiscation of a Painter's Studio", "Porters stream out of a studio laden with paintings and chests.\nThis panel of around 1590, attributed to Francois Bunel the Younger, shows the contents of an artist's room being carried off. Statues, prints and drawings fill the shelves, while a lady watches with resignation. The room is being stripped bare.", [
    sp(0.305, 0.151, 0.1, 'Statuettes', 'Rows of small figures line the shelves of the studio.'),
    sp(0.661, 0.639, 0.12, 'Loaded porter', 'A porter bends low under a heavy stack of framed pictures.'),
    sp(0.153, 0.504, 0.09, 'The lady', 'A figure in black looks on as things are taken.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/875-the-confiscation-of-the-contents-of-a-painter-s-studio')
A('Q17275820', 'An Officer, possibly Gaspard de Coligny', 'A bearded officer in black armour and an orange sash rests a hand on his hip.\nJan van Ravesteyn painted this around 1611, one of a series of twenty-five officers shown in the same way. The orange plumes on the helmet honour the commander, Prince Maurits of Orange. He looks every inch a soldier.', [
    sp(0.383, 0.198, 0.09, 'The face', 'He turns a steady and very confident gaze out into the room.'),
    sp(0.814, 0.24, 0.12, 'Plumed helmet', 'A great tuft of orange feathers crowns the dark steel helmet.'),
    sp(0.388, 0.449, 0.1, 'Orange sash', 'The broad orange sash runs diagonally across his polished breastplate.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/425-portrait-of-an-officer')
A('Q28113627', 'Count Jan III of Nassau-Siegen', 'A commander in dark armour lays a gauntleted hand beside his plumed helmet.\nJan van Ravesteyn painted this around 1611 for a series of twenty-five officers, all shown from the hips up. The orange feathers refer to Prince Maurits of Orange, who led the army. He was a count of the Nassau family.', [
    sp(0.281, 0.188, 0.09, 'The count', 'A neat beard and raised brows give him an alert look.'),
    sp(0.877, 0.292, 0.11, 'Plumes', 'Great feathers of orange and red tower high above the helmet.'),
    sp(0.2, 0.835, 0.09, 'Pistol', 'A wheel-lock pistol is held low down close beside his body.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/425-portrait-of-an-officer')
A('Q28113325', 'An Officer, presumably Johan Wolfert van Brederode', 'A young officer in armour and a white ruff holds a firearm across his body.\nJan van Ravesteyn painted this around 1616, adding to his series of officers in the same format. The orange plumes on the helmet are a tribute to Prince Maurits of Orange. He looks poised and alert.', [
    sp(0.433, 0.23, 0.09, 'Young face', 'A light moustache and smooth cheeks clearly mark his relative youth.'),
    sp(0.365, 0.313, 0.09, 'Ruff', 'A deep white ruff sets his head apart from the armour.'),
    sp(0.415, 0.918, 0.09, 'Firearm', 'He grips the long gun firmly in a pale leather glove.'),
], 'https://www.mauritshuis.nl/en/our-collection/artworks/425-portrait-of-an-officer')

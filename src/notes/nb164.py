# Batch 164: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC16162', 'Saint John the Baptist in Prison Visited by Two Disciples', 'Two followers come to the barred window of a tall stone prison, where the captive prophet leans out to speak with them.\nGiovanni di Paolo painted a set of panels on the life of John the Baptist, who announced the coming of Jesus and was jailed by Herod. Delicate pinks, blues and crisp architecture give the grim moment a storybook clarity.', [
    sp(0.324, 0.538, 0.07, 'John at the bars', 'The haloed prisoner presses close to the iron grille to talk with his visitors.'),
    sp(0.177, 0.71, 0.09, 'Two disciples', 'In flowing pink, blue and orange robes, the pair listen intently to their teacher.'),
    sp(0.718, 0.877, 0.07, 'Chained dog', 'A lean dog lies on the pale paving, tethered by a chain beside the doorway.'),
], ['Art Institute of Chicago: Saint John the Baptist in Prison Visited by Two Disciples', 'https://www.artic.edu/artworks/16162'])
A('AIC16166', 'Salome Asking Herod for the Head of Saint John the Baptist', "A banquet fills the lower floor of an airy palace, and a woman in black kneels before the table.\nThe scene belongs to a series on the life of John the Baptist. At Herod's feast a promise is being claimed that will cost the prophet his life. Giovanni di Paolo stacks arches and loggias high above the glittering company.", [
    sp(0.33, 0.772, 0.07, 'Kneeling woman', 'Dressed in black, a kneeling figure bows low before the table to make the request.'),
    sp(0.38, 0.609, 0.08, 'Herod’s table', 'Guests sit along the white cloth, where plates of food are set out in rows.'),
    sp(0.423, 0.23, 0.1, 'Palace loggia', 'Slender columns and round arches rise in tiers above the feast below.'),
], ['Art Institute of Chicago: Salome Asking Herod for the Head of Saint John the Baptist', 'https://www.artic.edu/artworks/16166'])
A('AIC72320', 'Elaine', "A young woman lies on a bier in a dark barge strewn with white flowers, steered across still water.\nElaine, in Tennyson's Idylls of the King, dies of a broken heart after Sir Lancelot turns her away, and her body is carried to Camelot. Toby Edward Rosenthal’s picture, in a style close to the Pre-Raphaelites, caused a sensation in America.", [
    sp(0.285, 0.451, 0.08, 'Elaine', 'Her pale face and long hair rest against the pillow as if she were asleep.'),
    sp(0.214, 0.217, 0.08, 'Silent boatman', 'A hooded figure in black stands at the stern and guides the barge onward.'),
    sp(0.692, 0.635, 0.1, 'Flower garland', 'A long rope of white blossoms hangs along the dark side of the boat.'),
], ['Art Institute of Chicago: Elaine', 'https://www.artic.edu/artworks/72320'])
A('AIC154496', 'Rack Picture for Dr. Nones', 'Letters, envelopes, a ticket and clippings are tucked under crossed pink tapes on a wooden board.\nThis trick of the eye, attributed to William A. Mitchell, copies the racks where people once kept their papers. It was made for a Philadelphia dentist, and the addressed envelopes and keepsakes add up to a portrait of his friends and working life.', [
    sp(0.416, 0.501, 0.09, 'Blue envelope', 'The pale envelope at the centre is addressed to the dentist who ordered the picture.'),
    sp(0.156, 0.783, 0.08, 'Theatre ticket', 'A small blue admission ticket seems to lie loose over the board and tape.'),
    sp(0.896, 0.146, 0.07, 'Newspaper clipping', 'A printed cutting with tiny lettering appears pinned at the upper right corner.'),
], ['Art Institute of Chicago: Rack Picture for Dr. Nones', 'https://www.artic.edu/artworks/154496'])
A('AIC79765', 'Portrait of a Woman', 'A young woman in a shimmering blue satin dress sits beside a stone ledge and looks calmly out.\nJohn Wollaston arrived from England in 1749 and found eager customers in New York, where trained painters were rare. He repeated favourite poses and gestures borrowed from English portraits, but he excelled at making glossy fabric gleam and fold.', [
    sp(0.595, 0.198, 0.09, 'Composed face', 'Almond eyes and a faint smile give the sitter a poised and polite air.'),
    sp(0.506, 0.783, 0.14, 'Blue satin', 'Broad highlights slide across the full skirt and make the fabric seem to rustle.'),
    sp(0.304, 0.543, 0.07, 'Delicate hands', 'Her fingers are held in a graceful gesture above the folds of her lap.'),
], ['Art Institute of Chicago: Portrait of a Woman', 'https://www.artic.edu/artworks/79765'])
A('AIC8034', 'Saints Augustine and Peter', 'Two saints stand beneath pointed arches against gold: a bishop in a rich cope and Peter in blue and ochre.\nThe panel once flanked a larger central image in an altarpiece, and the frame is an early twentieth-century addition. Paolo Veneziano, the leading Venetian painter of his day, joins Gothic curves and patterned textiles to Byzantine severity.', [
    sp(0.280, 0.293, 0.06, 'Bishop’s mitre', 'A tall pointed mitre and crozier mark the dark-bearded figure as a bishop.'),
    sp(0.300, 0.563, 0.1, 'Patterned cope', 'Red fabric scattered with golden ornaments falls in a long stiff sweep.'),
    sp(0.778, 0.699, 0.07, 'Keys', 'Peter holds his keys, the usual sign that identifies him to worshippers.'),
], ['Art Institute of Chicago: Saints Augustine and Peter', 'https://www.artic.edu/artworks/8034'])
A('AIC156072', 'Abigail Inskeep Bradford', 'A young woman in a red gown with a gold lining turns her gaze gently to one side.\nRembrandt Peale painted her after returning from London, as he sought more female sitters. She came from a prominent Philadelphia family, and her averted eyes follow the manners of the day, which asked women to appear discreet and above worldly concerns.', [
    sp(0.486, 0.334, 0.1, 'Averted gaze', 'Her soft eyes look away to the side rather than meeting the viewer.'),
    sp(0.473, 0.220, 0.07, 'Piled hair', 'Brown hair is gathered into a high knot with loose curls at the brow.'),
    sp(0.300, 0.870, 0.12, 'Red gown', 'Warm red velvet with a golden edge glows against the dim background.'),
], ['Art Institute of Chicago: Abigail Inskeep Bradford', 'https://www.artic.edu/artworks/156072'])
A('AIC88619', 'Aeneas Rescuing Anchises from Burning Troy', 'An old man sleeps in a curtained bed while an armed youth hurries in and a city burns outside.\nThe hero Aeneas has come to carry his father Anchises out of fallen Troy. Hendrick van Steenwijck the Younger, a specialist in architectural interiors, sets the quiet chamber against distant flames and suspends the story just before the escape.', [
    sp(0.214, 0.606, 0.08, 'Sleeping Anchises', 'The elderly father rests under the red canopy, unaware of the danger outside.'),
    sp(0.519, 0.69, 0.08, 'Aeneas', 'His son steps briskly across the chequered floor to rouse and rescue him.'),
    sp(0.793, 0.408, 0.08, 'Burning city', 'Through the arches, fires light the towers of Troy against the night sky.'),
], ['Art Institute of Chicago: Aeneas Rescuing Anchises from Burning Troy', 'https://www.artic.edu/artworks/88619'])
A('AIC60514', 'A Bishop Saint', 'A bishop in a jewelled mitre and brocade vestments sits writing at a desk, his quill raised.\nBartolomé Bermejo learned the slow, layered oil technique of Netherlandish painters and used it for glowing fabrics and gems. Small details can carry sacred meaning: a three-horned snail carved on the chair arm stands for the Resurrection.', [
    sp(0.630, 0.268, 0.07, 'Jewelled mitre', 'Gems and gold thread glitter on the tall headdress above his attentive face.'),
    sp(0.388, 0.626, 0.11, 'Writing desk', 'Books and pens crowd the sloping desk where the saint is at work.'),
    sp(0.235, 0.230, 0.08, 'Far doorway', 'Small figures can be glimpsed through an opening in the room behind him.'),
], ['Art Institute of Chicago: A Bishop Saint', 'https://www.artic.edu/artworks/60514'])
A('AIC96621', 'Dr. Joseph Klapp', 'A young man in a dark coat leans his head on one finger and gazes off in thought.\nThomas Sully painted this Philadelphia physician together with a companion portrait of his wife. The elbow resting on a medical book and the volumes behind point to his profession and learning. Sully produced more than two thousand portraits in a long career.', [
    sp(0.52, 0.24, 0.09, 'Thoughtful face', 'Bright cheeks and a distant look suggest a man absorbed in his ideas.'),
    sp(0.347, 0.334, 0.07, 'Resting finger', 'One finger presses lightly against his cheek in a pose of reflection.'),
    sp(0.187, 0.73, 0.09, 'Medical book', 'A thick leather-bound volume props up his arm and signals his work.'),
], ['Art Institute of Chicago: Dr. Joseph Klapp', 'https://www.artic.edu/artworks/96621'])
A('AIC86780', 'Mother and Child', 'A young woman holds a plump baby against her shoulder while both look straight out of the dark.\nJulius Gari Melchers settled in Holland, drawn to the rural subjects of the Hague School, and painted Dutch village people with sympathy. Quick, thick strokes in the clothing contrast with the carefully modelled faces and keep the picture fresh.', [
    sp(0.561, 0.292, 0.09, 'Mother’s gaze', 'Her steady eyes and serious mouth meet the viewer without any smile.'),
    sp(0.305, 0.344, 0.08, 'Baby’s face', 'Wide eyes and round cheeks give the child an air of lively curiosity.'),
    sp(0.293, 0.689, 0.1, 'Embracing hand', 'A strong hand wraps firmly round the little body to hold it close.'),
], ['Art Institute of Chicago: Mother and Child', 'https://www.artic.edu/artworks/86780'])
A('AIC111671', 'King David Receiving the Cistern Water of Bethlehem', 'Armoured warriors bring water in helmets and vessels to a king under a green canopy.\nThis tall wing came from a folding altarpiece whose centre showed the Magi. Old Testament gifts to a ruler were read as foreshadowing the homage paid to Christ. Its unnamed painter belonged to the Antwerp Mannerists, who loved fanciful costumes and architecture.', [
    sp(0.178, 0.553, 0.07, 'King David', 'The bearded ruler in an ermine collar bends to receive the precious offering.'),
    sp(0.713, 0.553, 0.07, 'Kneeling warrior', 'A soldier in gilded armour sinks to one knee to present the water.'),
    sp(0.208, 0.929, 0.06, 'Monkey', 'A small pet monkey sits on the tiled floor in the lower corner.'),
], ['Art Institute of Chicago: King David Receiving the Cistern Water of Bethlehem', 'https://www.artic.edu/artworks/111671'])
A('AIC120171', 'Study for "An Aragonese Smuggler"', 'A young man tips back his head and pours a stream of drink from a round vessel into his mouth.\nWilliam Turner Dannat made this study for a large picture shown with success at the Paris Salon of 1883. Trained in Munich and Paris, he admired Velázquez, and the muted colours and loose, confident brushwork show that debt.', [
    sp(0.255, 0.146, 0.09, 'Raised vessel', 'Both hands hold the heavy round flask high above his upturned face.'),
    sp(0.559, 0.501, 0.06, 'Stream of drink', 'A thin bright line of liquid falls through the air to his lips.'),
    sp(0.652, 0.647, 0.09, 'Upturned face', 'Light catches the chin, nose and open mouth seen from an unusual angle.'),
], ['Art Institute of Chicago: Study for "An Aragonese Smuggler"', 'https://www.artic.edu/artworks/120171'])
A('AIC111670', 'King Solomon Receiving the Queen of Sheba', 'A kneeling queen offers a golden vessel to a young king enthroned beneath rich architecture.\nThis panel was the other wing of the same altarpiece as the scene of David, prefiguring the gifts of the Magi. The Antwerp Mannerists delighted in exotic hats, marble columns, ornate thrones and distant towers, all painted with decorative abundance.', [
    sp(0.31, 0.626, 0.07, 'Queen of Sheba', 'In white with a dark bodice, she kneels humbly to present her gift.'),
    sp(0.806, 0.553, 0.07, 'King Solomon', 'Seated in pink robes, the young ruler reaches down toward the visitor.'),
    sp(0.567, 0.939, 0.07, 'Sleeping dog', 'A slender pale hound stretches out on the chequered floor below them.'),
], ['Art Institute of Chicago: King Solomon Receiving the Queen of Sheba', 'https://www.artic.edu/artworks/111670'])
A('AIC21445', 'Mary Magdalene', 'A woman with long golden hair turns to look back over her shoulder, holding a small jar.\nThe ointment vessel identifies Mary Magdalene. Moretto da Brescia gives her a grave, melancholy glance, joining the realism of his native Lombardy to Venetian colour and Roman monumentality. The narrow shape suggests it belonged to a series of standing figures.', [
    sp(0.577, 0.282, 0.06, 'Backward glance', 'Her sorrowful eyes turn toward the viewer with quiet and direct seriousness.'),
    sp(0.154, 0.417, 0.05, 'Ointment jar', 'The little pale pot she carries is the traditional sign of the saint.'),
    sp(0.538, 0.689, 0.09, 'Golden mantle', 'A heavy yellow cloak and her loose hair fall in long flowing lines.'),
], ['Art Institute of Chicago: Mary Magdalene', 'https://www.artic.edu/artworks/21445'])
A('AIC69538', 'Point Breeze, the Estate of Joseph Napoleon Bonaparte at Bordentown, New Jersey', "Under a peach-coloured evening sky, a country house sits above a lake spanned by a stone bridge.\nThe estate belonged to Napoleon's elder brother, who fled to America after the emperor's fall. The view is attributed to Charles Lawrence, born nearby, who records the winding paths, clipped slopes and tall trees with careful, loving detail.", [
    sp(0.519, 0.584, 0.06, 'The house', 'The white mansion stands on rising ground among groves beyond the water.'),
    sp(0.437, 0.698, 0.07, 'Stone bridge', 'Low arches carry the road across a narrow neck of the still lake.'),
    sp(0.854, 0.314, 0.14, 'Tall trees', 'Dense crowns rise on the right and frame the gentle view beyond.'),
], ['Art Institute of Chicago: Point Breeze, the Estate of Joseph Napoleon Bonaparte at Bordentown, New Jersey', 'https://www.artic.edu/artworks/69538'])
A('AIC159770', 'In the Wings', 'A dancer in a pale tutu stands backstage, facing a heavy man in evening dress who looks intently at her.\nAt the Paris opera, wealthy season-ticket holders could mingle with the ballerinas, and many exploited young women whose careers depended on their favour. Jean Louis Forain shows the uneasy bargain with sharp, unsentimental observation.', [
    sp(0.793, 0.312, 0.08, 'The dancer', 'With chin raised and eyes lowered, she endures the gaze with composure.'),
    sp(0.325, 0.312, 0.08, 'Season-ticket holder', 'A bulky man in a black tailcoat leans in and studies her closely.'),
    sp(0.478, 0.299, 0.07, 'Distant ballerinas', 'Small white figures in tutus gather further back beneath the dim lights.'),
], ['Art Institute of Chicago: In the Wings', 'https://www.artic.edu/artworks/159770'])
A('AIC129639', 'Blasted Tree', 'A shattered trunk bristles with pale splinters on a rocky height under a churning, dark sky.\nJasper Francis Cropsey often sketched in the Catskills and reused what he saw in studio paintings. Like Thomas Cole, whom he admired, he treated a ruined tree as a sign of time passing and of the sheer power of nature.', [
    sp(0.509, 0.459, 0.09, 'Broken trunk', 'Torn wood fans out in bright slivers where the tree was snapped.'),
    sp(0.375, 0.157, 0.1, 'Storm light', 'A yellow glow breaks through the heavy swirling clouds above the ridge.'),
    sp(0.643, 0.866, 0.09, 'Rocky ledge', 'Weathered stones and scrub cling to the edge in deep brown shadow.'),
], ['Art Institute of Chicago: Blasted Tree', 'https://www.artic.edu/artworks/129639'])
A('AIC16324', 'Portrait of Louise de Halluin, Dame de Cipierre', "A young court lady in a pearl-edged hood and dark bodice looks out against a green-gold ground.\nLouise de Halluin was a maid of honour to Catherine de' Medici when she sat for Corneille de Lyon. His small, sharply observed likenesses of courtiers were prized like jewels and easy to carry as the court moved between palaces.", [
    sp(0.435, 0.25, 0.08, 'Direct look', 'A slight smile and clear eyes give the small face an alert presence.'),
    sp(0.481, 0.47, 0.06, 'Pearls', 'A single large pearl hangs from the strand encircling her slender neck.'),
    sp(0.506, 0.814, 0.09, 'Dark bodice', 'Bands of black velvet and a pointed stomacher shape the fashionable dress.'),
], ['Art Institute of Chicago: Portrait of Louise de Halluin, Dame de Cipierre', 'https://www.artic.edu/artworks/16324'])
A('AIC181478', 'The Actor Maximilian Korn in a Landscape', 'An elegantly dressed man leans against a rock, keeping his place in a book with one finger.\nMaximilian Korn was a celebrated Viennese actor. Ferdinand Georg Waldmüller updates the Renaissance portrait with a distant view by setting the sitter firmly inside it, so that the same clear sunlight falls on his face and the far mountains.', [
    sp(0.416, 0.23, 0.08, 'Actor’s profile', 'Curled dark hair frames a face turned aside, as if toward a sound.'),
    sp(0.492, 0.814, 0.07, 'Marked book', 'A small volume rests in his hand, one finger holding the page.'),
    sp(0.504, 0.344, 0.06, 'Red cravat', 'A bright knotted scarf adds a dash of colour above the pale waistcoat.'),
], ['Art Institute of Chicago: The Actor Maximilian Korn in a Landscape', 'https://www.artic.edu/artworks/181478'])
A('AIC152747', 'York Harbor, Coast of Maine', "A hazy sun hangs over a quiet inlet where small sailing boats seem to rest on glassy water.\nMartin Johnson Heade is often linked with Luminism, a later name for American pictures of wide horizontal views, smooth brushwork and glowing light. The stillness invites slow looking, in a spirit close to Emerson's meditations on nature.", [
    sp(0.342, 0.305, 0.07, 'Veiled sun', 'A white disc glows through the mist and throws a gleam on the water.'),
    sp(0.783, 0.569, 0.09, 'Sailing boat', 'A tall tan sail stands almost motionless over its own soft reflection.'),
    sp(0.671, 0.814, 0.08, 'Shore rocks', 'Rounded, weed-covered boulders lie along the green edge of the harbour.'),
], ['Art Institute of Chicago: York Harbor, Coast of Maine', 'https://www.artic.edu/artworks/152747'])
A('AIC21672', 'Portrait of Fridrich Rorbach', "A man in a plumed hat and slashed grey coat stands before a fanciful mountain lake.\nThe portrait was made to record a marriage and was once paired with one of his wife, set against the same landscape. Conrad Faber worked in Frankfurt for the city's leading families, at a flourishing moment for German art.", [
    sp(0.421, 0.282, 0.08, 'Calm face', 'He looks steadily to one side with an air of prosperous self-assurance.'),
    sp(0.376, 0.115, 0.08, 'Plumed hat', 'A broad black hat carries a gold band and a long curling feather.'),
    sp(0.746, 0.897, 0.06, 'Ringed hand', 'A signet ring shows as he holds a small flower between his fingers.'),
], ['Art Institute of Chicago: Portrait of Fridrich Rorbach', 'https://www.artic.edu/artworks/21672'])
A('AIC16495', 'Rinaldo and the Magus of Ascalon', "A white-bearded sage points to a great shield while a young knight in a red cloak looks on.\nIn the last of a set of canvases on the crusader Rinaldo, the hero has left the enchantress Armida and returned. The magician uses the shield to conjure his ancestors' deeds, and Tiepolo bathes the moral lesson in bright air.", [
    sp(0.681, 0.282, 0.07, 'Rinaldo', 'The young knight turns his attention fully to the duty now before him.'),
    sp(0.495, 0.282, 0.08, 'Shield', 'The sage holds up the round shield as a screen for heroic visions.'),
    sp(0.923, 0.605, 0.07, 'Waiting boat', 'The craft that brought him ashore rests with its curved prow nearby.'),
], ['Art Institute of Chicago: Rinaldo and the Magus of Ascalon', 'https://www.artic.edu/artworks/16495'])
A('AIC72375', 'Mrs. Klapp (Anna Milnor)', "A young woman in a silvery white dress with a high ruffled collar sits with folded hands.\nThomas Sully painted Anna Milnor Klapp as the companion to a portrait of her husband. Her fashionable Empire gown, dashed in with lively strokes of white and grey, and the column behind reflect the period's taste for classical elegance.", [
    sp(0.455, 0.25, 0.07, 'Gentle smile', 'Dark curls frame a fresh face that looks out with quiet confidence.'),
    sp(0.463, 0.397, 0.07, 'Ruffled collar', 'Crisp white frills stand up around her neck in quick, bright strokes.'),
    sp(0.585, 0.912, 0.07, 'Folded hands', 'Her hands rest lightly together on the soft cloth across her lap.'),
], ['Art Institute of Chicago: Mrs. Klapp (Anna Milnor)', 'https://www.artic.edu/artworks/72375'])
A('AIC110673', 'Mater Dolorosa (Sorrowing Virgin)', "The Virgin, in a white wimple and dark hood, presses her hands together against a golden ground.\nPanels like this were often paired with an image of the suffering Christ in small folding diptychs for private prayer. Dieric Bouts's workshop transferred designs from model drawings, so that assistants could meet demand without losing the master's quality.", [
    sp(0.55, 0.344, 0.09, 'Tearful eyes', 'Reddened lids and a falling tear show grief held in quiet restraint.'),
    sp(0.495, 0.177, 0.09, 'White wimple', 'Fine creased linen surrounds her face and sets off the pale skin.'),
    sp(0.619, 0.835, 0.09, 'Praying hands', 'Slender fingers meet in a gesture of devotion near the lower edge.'),
], ['Art Institute of Chicago: Mater Dolorosa (Sorrowing Virgin)', 'https://www.artic.edu/artworks/110673'])
A('AIC109228', 'Near Newport', 'A long curve of grassy shore meets blue water under an enormous pale sky.\nJohn Frederick Kensett, first trained as an engraver, gave this late view of the Rhode Island coast spare and exact forms. A lone seated figure is easy to miss, and the faint signs of holiday life hardly disturb the quiet light.', [
    sp(0.386, 0.67, 0.07, 'Rocky point', 'A low headland of bare tan rock juts out into the deep water.'),
    sp(0.777, 0.841, 0.05, 'Seated figure', 'A tiny solitary person rests on the grass and gazes toward the sea.'),
    sp(0.508, 0.219, 0.1, 'Wide sky', 'Soft washes of blue and cream fill more than half the canvas.'),
], ['Art Institute of Chicago: Near Newport', 'https://www.artic.edu/artworks/109228'])
A('AIC111478', 'Portrait of Dr. William McNeill Whistler', "A man with a moustache and dark hat looks sideways, his coat barely separated from the brown ground.\nThe sitter was the painter's brother, who served as a surgeon for the Confederacy and then practised in London. James McNeill Whistler models the face with some care but sweeps the clothing in thin, broad strokes.", [
    sp(0.406, 0.198, 0.08, 'Sideways glance', 'Heavy-lidded eyes and a small beard give the doctor a watchful look.'),
    sp(0.511, 0.083, 0.07, 'Dark hat', 'The black brim is tilted and cuts a strong shape at the top.'),
    sp(0.367, 0.438, 0.07, 'Loose cravat', 'A dark tie is flicked in with a few quick strokes of paint.'),
], ['Art Institute of Chicago: Portrait of Dr. William McNeill Whistler', 'https://www.artic.edu/artworks/111478'])
A('AIC88632', 'Madame François Buron', 'A woman pauses over an open book, one hand to her brow, and looks up with a slight smile.\nShe was the aunt of Jacques-Louis David, who grew up in her household and won her support for becoming a painter. This early portrait shows the young artist already at ease with the conventions for showing a woman of sensibility.', [
    sp(0.461, 0.334, 0.09, 'Upward look', 'Her eyes lift from the page as though someone has just spoken.'),
    sp(0.405, 0.783, 0.09, 'Open book', 'A worn volume with marbled covers lies open between her fingers.'),
    sp(0.405, 0.104, 0.08, 'Ruffled cap', 'A striped cap with gathered ribbons sits atop her powdered grey hair.'),
], ['Art Institute of Chicago: Madame François Buron', 'https://www.artic.edu/artworks/88632'])
A('AIC59912', 'Christ Carrying the Cross', 'Christ sinks to one knee beneath the cross while soldiers and tormentors crowd around him.\nThe narrow panel probably came from the base of an altarpiece with other Passion scenes. It is likely an early work by Hans Maler, later known as a portraitist, and shares the expressive faces and patterned design of painters around Ulm.', [
    sp(0.665, 0.379, 0.08, 'Fallen Christ', 'Crowned with thorns, he turns his face outward from beneath the beam.'),
    sp(0.336, 0.569, 0.09, 'Tormentor', 'A man in a yellow tunic swings his arm back to strike.'),
    sp(0.122, 0.431, 0.07, 'Simon’s effort', 'An elderly man grips the long timber and helps to bear the weight.'),
], ['Art Institute of Chicago: Christ Carrying the Cross', 'https://www.artic.edu/artworks/59912'])
A('AIC28173', 'The Resurrection', 'Christ rises into a golden glow with a red-cross banner while an angel sits on the empty tomb.\nBartholomeus Breenbergh shows the guards still deeply asleep, unaware of the event above them, though one seems at first sight to react with wonder. A fantastical discarded helmet copies the style of a famous Italian armourer, Filippo Negroli.', [
    sp(0.37, 0.25, 0.08, 'Risen Christ', 'Draped in white, he floats upward with one arm holding the banner aloft.'),
    sp(0.545, 0.647, 0.09, 'Angel', 'A winged figure in white sits calmly and looks out from the tomb.'),
    sp(0.194, 0.835, 0.09, 'Sleeping guards', 'Soldiers slump over in heavy slumber at the foot of the scene.'),
], ['Art Institute of Chicago: The Resurrection', 'https://www.artic.edu/artworks/28173'])
A('AIC21682', 'Still Life', 'A rich pie, olives, sweets, a peeled lemon and gleaming vessels are spread over a damask cloth.\nPieter Claesz was a leading painter of banquet pieces, a genre that grew with Dutch prosperity. Such food is sometimes shown spoiling as a warning about passing pleasures, but here everything is fresh, and the display simply celebrates abundance.', [
    sp(0.498, 0.482, 0.08, 'Cut pie', 'A raised pastry has been opened to show its dark, rich filling.'),
    sp(0.539, 0.731, 0.08, 'Lemons', 'Bright peeled and halved fruit rest on a shining pewter plate.'),
    sp(0.860, 0.355, 0.09, 'Pewter flagon', 'A tall lidded jug catches small reflections against the black background.'),
], ['Art Institute of Chicago: Still Life', 'https://www.artic.edu/artworks/21682'])
A('AIC97907', 'A Mexican Vaquero', 'A horseman in a wide hat and striped red serape sits on a chestnut horse against a pale sky.\nFrederic Remington travelled to Mexico in 1889 and later turned his observations into paintings and magazine illustrations in New York. By placing the rider on rising ground, head above the horizon, he makes the man belong to the land.', [
    sp(0.557, 0.282, 0.06, 'Broad hat', 'The pale sombrero stands out sharply against the clear, faded blue.'),
    sp(0.572, 0.397, 0.08, 'Striped serape', 'A red patterned blanket drapes over his shoulders and catches the sun.'),
    sp(0.278, 0.438, 0.07, 'Horse’s head', 'The horse lowers its nose and waits patiently on the dry slope.'),
], ['Art Institute of Chicago: A Mexican Vaquero', 'https://www.artic.edu/artworks/97907'])
A('AIC12895', 'View of Pirna with the Fortress of Sonnenstein', 'Townspeople gather in a sunlit square, with gabled houses leading up to a hilltop fortress.\nBernardo Bellotto, nephew of Canaletto, became court painter in Saxony and recorded its towns with cool precision. This smaller version repeats one of the large views of Pirna that he made for the elector, with Sonnenstein presiding above.', [
    sp(0.925, 0.487, 0.07, 'Sonnenstein', 'Pale walls of the castle crown the wooded height at the right.'),
    sp(0.529, 0.555, 0.08, 'Gabled house', 'A tall white building with a steep roof catches the strong light.'),
    sp(0.183, 0.824, 0.09, 'Townsfolk', 'Small figures stand and sit around an obelisk on the open ground.'),
], ['Art Institute of Chicago: View of Pirna with the Fortress of Sonnenstein', 'https://www.artic.edu/artworks/12895'])
A('AIC15714', 'Portrait of Thomas Bulwer', 'A gentleman with long flowing hair sits in black satin and holds a rolled paper.\nThomas Bulwer was a Norfolk landowner. Gerard van Soest, a Dutch painter working in England, conveys authority with plain directness: the scroll signals learning and influence, and the hand on the chair suggests a man about to rise. The inscription was added later.', [
    sp(0.617, 0.24, 0.08, 'Stern face', 'Heavy brows and a level stare give the sitter a commanding manner.'),
    sp(0.122, 0.626, 0.08, 'Rolled paper', 'He grips a scroll of documents as a sign of business and learning.'),
    sp(0.649, 0.814, 0.07, 'Resting hand', 'His other hand lies over the arm of the chair, ready to push.'),
], ['Art Institute of Chicago: Portrait of Thomas Bulwer', 'https://www.artic.edu/artworks/15714'])
A('AIC81574', 'Grey and Silver: Old Battersea Reach', 'Barges, sailing craft and watermen move on a broad grey river below factory chimneys.\nJames McNeill Whistler often painted the Thames while living in London. The working river appears in quiet browns and greys that look ahead to his tonal harmonies, while the solid paint and frank realism owe much to Courbet, whom he admired.', [
    sp(0.637, 0.410, 0.09, 'Red sails', 'Dark russet canvas and crossed masts rise above the moored barges.'),
    sp(0.366, 0.278, 0.07, 'Chimneys', 'Tall stacks send drifting smoke into the flat, overcast sky.'),
    sp(0.870, 0.920, 0.07, 'Watermen', 'A few men stoop over their work in a low boat near the edge.'),
], ['Art Institute of Chicago: Grey and Silver: Old Battersea Reach', 'https://www.artic.edu/artworks/81574'])
A('AIC80538', 'A Lady Reading (Saint Mary Magdalene)', 'An elegant woman in black and crimson lowers her eyes to a book in a panelled room.\nThe golden vessel on the table suggests that she is Mary Magdalene, whose sign is a jar of ointment. Small pictures of such ladies, joining worldly grace to piety, were a speciality of this unnamed Antwerp painter or workshop.', [
    sp(0.456, 0.271, 0.09, 'Lowered eyes', 'Her smooth face bends over the page in quiet and complete attention.'),
    sp(0.167, 0.814, 0.08, 'Golden cup', 'A richly worked covered vessel stands ready beside her on the green cloth.'),
    sp(0.106, 0.136, 0.08, 'View outside', 'Through the window a hilly landscape with water and buildings stretches away.'),
], ['Art Institute of Chicago: A Lady Reading (Saint Mary Magdalene)', 'https://www.artic.edu/artworks/80538'])
A('AIC158137', 'The Death of Saint Peter Martyr', "A kneeling friar raises one hand as an armed man in a red jacket draws back a blade.\nPeter Martyr, a Dominican of the thirteenth century, was murdered by the heretics he hoped to win back. Giovanni Girolamo Savoldo sets the saint's calm resignation against the elegant brutality of his attacker, in rich and shadowed colour.", [
    sp(0.254, 0.391, 0.07, 'Resigned saint', 'Peter looks upward with a steady expression and does not try to flee.'),
    sp(0.920, 0.225, 0.08, 'Raised blade', 'The assailant lifts the knife across his shoulder, about to strike.'),
    sp(0.854, 0.538, 0.08, 'Companion', 'In the background a second struggle unfolds among the trees.'),
], ['Art Institute of Chicago: The Death of Saint Peter Martyr', 'https://www.artic.edu/artworks/158137'])
A('AIC30899', 'Portrait of Cardinal Zelada', "A smiling cardinal in ermine and red silk holds his scarlet cap close to his chest.\nFrancesco Saverio Zelada loved the arts and sciences and later became the Vatican's Secretary of State. Anton Raphael Mengs probably painted him when he received his red hat, making the most of silk, lace, fur and warm, ruddy skin.", [
    sp(0.52, 0.209, 0.08, 'Genial face', 'A small red skullcap tops a face that is friendly and shrewd.'),
    sp(0.365, 0.772, 0.07, 'Biretta', 'He presents the stiff scarlet cap that marks his new rank.'),
    sp(0.59, 0.501, 0.1, 'Ermine cape', 'Thick white fur spreads across his shoulders in soft, warm folds.'),
], ['Art Institute of Chicago: Portrait of Cardinal Zelada', 'https://www.artic.edu/artworks/30899'])
A('AIC111637', 'Margaret of Austria, Queen of Spain', 'A queen stands in a pale brocade gown loaded with pearls and clasps, one hand on a red chair.\nMargaret was the wife of Philip III. Andrés López Polanco copied a portrait by the court painter Juan Pantoja de la Cruz, as was usual for royal likenesses sent abroad as gifts, and kept its stiff splendour and minute detail.', [
    sp(0.504, 0.146, 0.06, 'Great ruff', 'An enormous pleated lace collar frames the pale and composed face.'),
    sp(0.287, 0.689, 0.11, 'Brocade skirt', 'Jewelled clasps run down the front of the stiff, bell-shaped dress.'),
    sp(0.669, 0.595, 0.05, 'Lace handkerchief', 'A small white cloth with a lace edge hangs from her fingers.'),
], ['Art Institute of Chicago: Margaret of Austria, Queen of Spain', 'https://www.artic.edu/artworks/111637'])
A('AIC69041', 'Italian Landscape with Travelers', 'Travellers and pack animals follow a path through wooded hills toward misty blue mountains.\nJan Both spent years in Rome among northern artists, then helped bring the Italianate landscape home to Utrecht. Warm hazy light and tall, graceful trees offered Dutch buyers a dream of the south, far from their own flat and watery country.', [
    sp(0.336, 0.796, 0.09, 'Travellers', 'Riders and walkers with their animals make their way along the dusty track.'),
    sp(0.59, 0.48, 0.08, 'Hilltop ruin', 'A small fortress sits on the rocky height beyond the valley.'),
    sp(0.854, 0.253, 0.12, 'Tall trees', 'Slender trunks with feathery leaves rise against the sky on the right.'),
], ['Art Institute of Chicago: Italian Landscape with Travelers', 'https://www.artic.edu/artworks/69041'])
A('AIC33212', 'The Arcueil Aqueduct at Sceaux Railroad Crossing', 'A long arched aqueduct curves behind a railway line, with a small group waiting by the fence.\nArmand Guillaumin painted the new structure in the fast-growing suburbs of Paris, places he came to know while working for a railway company. He shared that modern interest with Pissarro and Cézanne and showed the picture with the Impressionists.', [
    sp(0.529, 0.316, 0.1, 'Aqueduct arches', 'A row of tall pale arches sweeps across the whole width of view.'),
    sp(0.142, 0.605, 0.07, 'People waiting', 'Small figures with a parasol stand beside the line and watch.'),
    sp(0.569, 0.763, 0.09, 'Railway tracks', 'Parallel rails run diagonally through the fresh spring grass into the distance.'),
], ['Art Institute of Chicago: The Arcueil Aqueduct at Sceaux Railroad Crossing', 'https://www.artic.edu/artworks/33212'])
A('AIC57215', 'Storm in Umbria', 'Dark clouds roll over a broad valley ringed by blue mountains in a very wide canvas.\nElihu Vedder painted Umbria many times between 1867 and 1875, combining its river basins and Apennine ranges with pastoral touches and changing weather. Like many American artists, he found in Italy both training and a landscape steeped in history.', [
    sp(0.142, 0.364, 0.09, 'Blue mountains', 'Flat-topped peaks rise on the horizon under the gathering clouds.'),
    sp(0.386, 0.727, 0.09, 'Lit valley', 'A patch of sunlight picks out the pale ground in the basin.'),
    sp(0.671, 0.764, 0.07, 'Lone figure', 'A small person on the dark hillside gives scale to the land.'),
], ['Art Institute of Chicago: Storm in Umbria', 'https://www.artic.edu/artworks/57215'])
A('AIC51577', 'The White Tablecloth', 'Bread, sausage, a knife and an overturned glass sit on a round table draped in white.\nJean-Siméon Chardin borrowed these motifs from earlier Dutch and Flemish still lifes. The odd shape shows that the canvas was a screen for a fireplace: seen near the floor, the table would have appeared to stand in the empty hearth.', [
    sp(0.325, 0.368, 0.14, 'White cloth', 'Heavy linen falls in crisp folds and gathers most of the light.'),
    sp(0.437, 0.237, 0.07, 'Wine glasses', 'One glass stands half full while another lies tipped on its side.'),
    sp(0.183, 0.737, 0.09, 'Wooden bucket', 'A round cooler holds a bottle and crockery beside the table.'),
], ['Art Institute of Chicago: The White Tablecloth', 'https://www.artic.edu/artworks/51577'])
A('AIC57050', 'The Landing Place', "Tiny figures board a pleasure boat beneath an immense curving colonnade with soaring arches.\nHubert Robert made this as one of four architectural fantasies for a salon in a financier's château. He mixes echoes of famous Roman monuments with inventions of his own, sizing the views to the room so that space seems to open out.", [
    sp(0.347, 0.397, 0.11, 'Great arch', 'A huge arch frames clouds and lets the sky flood the scene.'),
    sp(0.707, 0.918, 0.08, 'Pleasure boat', 'A little craft with a red awning waits at the foot of the steps.'),
    sp(0.64, 0.762, 0.06, 'Statue', 'A figure on a tall pedestal gestures above the people below.'),
], ['Art Institute of Chicago: The Landing Place', 'https://www.artic.edu/artworks/57050'])
A('AIC111074', 'The Grand Canal, Venice', 'Gondolas cross the busy water in front of the great domed church of the Salute.\nFrancesco Guardi took up view painting only in his forties, learning from Canaletto and others. This important early example shows the mouth of the Grand Canal in late afternoon, under a brooding sky whose mood sets him apart from his models.', [
    sp(0.885, 0.274, 0.09, 'Salute dome', 'The white dome and scrolls of the church rise above the quay.'),
    sp(0.376, 0.896, 0.07, 'Gondolas', 'Slim black boats glide across the dark water with standing rowers.'),
    sp(0.783, 0.896, 0.07, 'Strollers', 'Small figures gather on the broad steps and pavement by the church.'),
], ['Art Institute of Chicago: The Grand Canal, Venice', 'https://www.artic.edu/artworks/111074'])
A('AIC72183', 'Still Life with Fruit and Wine Jug', 'Yellow pears and round fruit, a pale jug and a patterned cloth are built from thick ridges of paint.\nVincent van Gogh greatly admired Adolphe Monticelli, whose dense surfaces and blazing colour seemed to him a model of sincere expression. These glowing fruits look ahead to the yellows that Van Gogh later sought in the south of France.', [
    sp(0.407, 0.418, 0.08, 'Pear', 'A heavy yellow pear stands upright on the plate, thickly modelled.'),
    sp(0.6, 0.253, 0.08, 'Wine jug', 'A pale pitcher with a curved handle catches flecks of warm light.'),
    sp(0.264, 0.835, 0.11, 'Patterned cloth', 'Dabs of red, green and gold suggest a richly woven table covering.'),
], ['Art Institute of Chicago: Still Life with Fruit and Wine Jug', 'https://www.artic.edu/artworks/72183'])
A('AIC87760', 'Portrait of Magdalena of Saxony, Wife of Elector Joachim II of Brandenburg', 'A princess in a huge feathered hat, ermine and heavy gold chains folds her hands.\nLucas Cranach the Elder served the electors of Saxony with portraits that stressed dynasty and rank through costly clothes and jewels. A matching portrait of her husband, with his signet ring, helped identify the sitter as the Saxon princess Magdalena.', [
    sp(0.468, 0.313, 0.08, 'Pale face', 'Fine features and a sidelong look are set off by auburn hair.'),
    sp(0.405, 0.136, 0.11, 'Feathered hat', 'White plumes curl around the edge of a broad red velvet brim.'),
    sp(0.499, 0.511, 0.09, 'Gold chains', 'Thick linked necklaces and a jewelled pendant declare her great wealth.'),
], ['Art Institute of Chicago: Portrait of Magdalena of Saxony, Wife of Elector Joachim II of Brandenburg', 'https://www.artic.edu/artworks/87760'])
A('AIC16261', 'Lamentation over the Body of Christ', "Mary, John and Mary Magdalene kneel weeping around the pale body laid out at the foot of the cross.\nGerard David painted this for a large altarpiece made for export to Spain, probably as its lowest central panel, just behind the altar. There it would have reminded worshippers of Christ's bodily sacrifice as the Eucharist was blessed.", [
    sp(0.264, 0.446, 0.08, 'Head of Christ', "His head rests in John's arms with eyes closed in death."),
    sp(0.478, 0.294, 0.08, 'Grieving mother', 'Mary clasps her hands and lowers her eyes beneath a white veil.'),
    sp(0.824, 0.235, 0.08, 'Magdalene’s tears', 'Richly dressed, she lifts a hand to wipe her wet cheek.'),
], ['Art Institute of Chicago: Lamentation over the Body of Christ', 'https://www.artic.edu/artworks/16261'])
A('AIC75507', 'Still Life: Corner of a Table', "A white tablecloth holds a decanter, a glass, cups and fruit, while flowering rhododendron leans in front.\nThe picture relates to Henri Fantin-Latour's large group portrait of young poets around a table, painted the year before. The plant's bold silhouette and unusual position reflect the lessons that French painters were drawing from Japanese prints.", [
    sp(0.317, 0.346, 0.08, 'Glass decanter', 'Its twisted surface and dark wine gleam against the muted wall.'),
    sp(0.631, 0.639, 0.13, 'Rhododendron', 'Pale pink blossoms and dark leaves spread boldly across the foreground.'),
    sp(0.885, 0.346, 0.06, 'Bowl of fruit', 'A white dish holds yellow fruit at the far right edge.'),
], ['Art Institute of Chicago: Still Life: Corner of a Table', 'https://www.artic.edu/artworks/75507'])
A('AIC7503', 'The Annunciation', "A young woman in a pale blue dress stands with lowered eyes in a field of white lilies.\nGeorge Hitchcock, an American who spent much of his life in Holland, shows Mary as a Dutch country girl. The lily is Gabriel's traditional flower, so her humble pose suggests that she has just received the angel's message.", [
    sp(0.655, 0.161, 0.06, 'Faint halo', 'A thin ring of light circles her veiled head and bowed face.'),
    sp(0.366, 0.545, 0.14, 'Lilies', 'Rows of tall white blooms fill the foreground like a living screen.'),
    sp(0.305, 0.117, 0.07, 'Far fields', 'Beyond the hedge, flat open country stretches toward a pale horizon.'),
], ['Art Institute of Chicago: The Annunciation', 'https://www.artic.edu/artworks/7503'])
A('AIC90024', 'Head of a Philosopher', 'An old man with a flowing white beard and heavy hood looks sideways out of a dark ground.\nGiovanni Domenico Tiepolo painted a group of imaginary philosophers in answer to a similar series by his father, Giambattista. His version is lighter and more dashing, with quick, confident strokes that show how far he could depart from the model.', [
    sp(0.431, 0.334, 0.08, 'Keen eyes', 'Deep-set eyes under furrowed brows suggest long and serious thought.'),
    sp(0.445, 0.605, 0.11, 'White beard', 'Loose silvery strokes pour down across his chest in soft waves.'),
    sp(0.647, 0.887, 0.07, 'Ornate clasp', 'A jewelled medallion fastens his robe near the lower edge.'),
], ['Art Institute of Chicago: Head of a Philosopher', 'https://www.artic.edu/artworks/90024'])
A('AIC867', 'The Guardhouse', "A heap of armour, a drum, a flag and a saddle fills the floor of a shadowy guardroom.\nDavid Teniers the Younger turned to military gear in the 1640s, as the Thirty Years' War neared its end. Soldiers play cards in the gloom behind and a page carries officers' cloaks, but the discarded equipment is the real subject.", [
    sp(0.178, 0.543, 0.08, 'Page boy', 'A youth in blue gathers heavy cloaks in his arms by the arch.'),
    sp(0.400, 0.760, 0.08, 'Drum', 'A large drum lies on its side among breastplates and helmets.'),
    sp(0.547, 0.501, 0.1, 'Regimental flag', 'Bold stripes of red, white and blue slant across the middle.'),
], ['Art Institute of Chicago: The Guardhouse', 'https://www.artic.edu/artworks/867'])
A('AIC40549', 'The Valley of Arconville', 'A woman in white sits on a steep meadow above village roofs and a wide, hazy valley.\nTheodore Robinson was among the first Americans to paint at Giverny and learned much from Monet. Broken, layered strokes capture the light, yet the figure and houses keep a firmness typical of American painters working in an Impressionist manner.', [
    sp(0.773, 0.57, 0.08, 'Seated woman', 'Bent over a book or sketch, she is absorbed on the slope.'),
    sp(0.183, 0.607, 0.09, 'Village roofs', 'Warm brown houses nestle below the hill among the green trees.'),
    sp(0.834, 0.186, 0.08, 'Drifting smoke', 'A pale plume in the far distance hints at a passing train.'),
], ['Art Institute of Chicago: The Valley of Arconville', 'https://www.artic.edu/artworks/40549'])
A('AIC66042', 'Trompe-l’Oeil Still Life with a Flower Garland and a Curtain', 'A swag of flowers hangs in a niche, half hidden by a blue satin curtain on a rod.\nAdriaen van der Spelt painted about twenty kinds of blooms, and Frans van Mieris added the curtain. Dutch owners often protected pictures this way, and the trick also recalls the ancient painter who fooled a rival with a painted drape.', [
    sp(0.803, 0.508, 0.12, 'Blue curtain', 'Glossy folds and tiny rings look real enough to be drawn aside.'),
    sp(0.482, 0.579, 0.07, 'Pink rose', 'A large pale bloom glows at the heart of the dark garland.'),
    sp(0.631, 0.678, 0.06, 'Striped tulip', 'A red and white flower, once highly prized, nods near the curtain.'),
], ['Art Institute of Chicago: Trompe-l’Oeil Still Life with a Flower Garland and a Curtain', 'https://www.artic.edu/artworks/66042'])
A('AIC11390', 'Portrait of a Noblewoman Dressed in Mourning', 'A woman in a black gown and sheer veil stands nearly life-size beside a crucifix on a table.\nHer dress marks her as an aristocratic widow, and the cross and prayer book speak of devotion. Jacopo da Empoli uses a dark swag of curtain and a formal stance in the international manner favoured by the courts linked to the Medici.', [
    sp(0.486, 0.219, 0.06, 'Widow’s veil', 'A fine dark veil rises behind her head around the pale face.'),
    sp(0.892, 0.25, 0.07, 'Crucifix', 'The figure of Christ on a stand underlines her piety and loss.'),
    sp(0.41, 0.574, 0.05, 'Prayer book', 'A small closed volume hangs from the fingers of one hand.'),
], ['Art Institute of Chicago: Portrait of a Noblewoman Dressed in Mourning', 'https://www.artic.edu/artworks/11390'])
A('AIC89043', 'Portrait of General José Manuel Romero', 'A grey-haired official stands stiffly in a black coat smothered in gold embroidery, a red sash across it.\nRomero was a minister under Joseph Bonaparte, whom Napoleon placed on the Spanish throne. Francisco Goya, obliged to serve the court despite his own sympathies, lets the splendid uniform almost overwhelm the man, which may hint at a certain coolness.', [
    sp(0.486, 0.297, 0.08, 'Weathered face', 'Cropped hair and a tight mouth give him a wary, tired look.'),
    sp(0.438, 0.522, 0.09, 'Red sash', 'A broad scarlet band cuts diagonally across the dark coat.'),
    sp(0.279, 0.647, 0.08, 'Hand in waistcoat', 'One hand slips inside the coat in a familiar pose of dignity.'),
], ['Art Institute of Chicago: Portrait of General José Manuel Romero', 'https://www.artic.edu/artworks/89043'])

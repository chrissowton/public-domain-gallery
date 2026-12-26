# Batch 154: Tate paintings, notes from the basic record and what is visible.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Tate: ' + title, url]])

A('Q18689508', 'Satan, Sin and Death', "Two monstrous fighters clash at the gate of Hell while a woman throws herself between them.\nWilliam Hogarth took the scene from the second book of Milton's Paradise Lost, painting it around 1735. Satan faces Death with his shield raised, and Sin, who is mother of Death, tries to stop them.", [
    sp(0.214, 0.377, 0.12, 'Satan', 'Armed with a great round shield, the fallen angel braces for the fight.'),
    sp(0.498, 0.54, 0.1, 'Sin', 'She stretches both arms wide to keep the two opponents apart.'),
    sp(0.712, 0.351, 0.1, 'Death', 'A dark skeletal figure wearing a crown raises his dart to strike.'),
], 'https://www.tate.org.uk/art/artworks/T00790')
A('Q18689524', 'The Temptation', 'Eve leans across to offer Adam the red fruit as the serpent watches from the tree.\nWilliam Strang painted this in 1899. Known chiefly as an etcher, he gives the old story firm outlines, clear colour and a calm, almost carved stillness, with animals resting peacefully around the pair. The landscape runs back to blue hills.', [
    sp(0.529, 0.392, 0.05, 'The apple', 'A small red apple passes between them at the centre of the picture.'),
    sp(0.183, 0.196, 0.07, 'The serpent', 'Coiled round the trunk, the snake lowers its head towards Eve.'),
    sp(0.153, 0.531, 0.1, 'Leopard', 'A spotted cat lies quietly behind, not yet a danger to anyone.'),
], 'https://www.tate.org.uk/art/artworks/T07518')
A('Q23693561', 'Winter', 'A bearded old man wrapped in streaming drapery fills a tall, narrow panel.\nWilliam Blake painted this figure of Winter around 1820, one of the decorations made to surround a fireplace. Pale lines run down the whole length like icicles or driving sleet, so that body and weather seem to be one thing.', [
    sp(0.49, 0.376, 0.14, 'The old man', 'A long white beard and heavy brows give the season a face.'),
    sp(0.503, 0.522, 0.1, 'Folded arms', 'He draws his arms close as though hugging himself against the cold.'),
    sp(0.503, 0.814, 0.18, 'Flowing lines', 'Long streaks sweep downwards and curl beneath his hidden feet.'),
], 'https://www.tate.org.uk/art/artworks/T02387')
A('Q27737494', 'Abstract Composition', 'Curved and angular slabs in greys and ochre interlock against a dark ground.\nJessica Dismorr painted this around 1915, when she was one of the women linked with the Vorticist group in London. Nothing here is a recognisable object, yet the shapes are shaded as if they were solid blocks and arches.', [
    sp(0.386, 0.51, 0.1, 'Grey arch', 'A broad curved band sweeps across the lower half like part of a bridge.'),
    sp(0.386, 0.115, 0.08, 'Ochre column', 'A solid upright post, the warmest colour here, stands behind the arches.'),
    sp(0.742, 0.306, 0.1, 'Zigzag', 'A pale angular beam breaks sharply downwards on the right side.'),
], 'https://www.tate.org.uk/art/artworks/T01084')
A('Q28547891', 'The Combat of Hudibras and Cerdon', "A mounted knight points his pistol while a man swings a club at him.\nFrancis Le Piper painted this around 1676 to illustrate Samuel Butler's popular comic poem Hudibras, which mocks a self-important Puritan knight. Here his quarrel with a band of bear-baiters turns into a ragged brawl. A low evening sky glows behind them.", [
    sp(0.386, 0.288, 0.09, 'Hudibras', 'The knight sits on a tawny horse with his back towards the viewer.'),
    sp(0.671, 0.288, 0.08, 'Raised weapon', 'A ruffian lifts his stick high above his head, ready to strike.'),
    sp(0.122, 0.769, 0.1, 'The fallen', 'Figures crouch and sprawl in the shadows at the left edge.'),
], 'https://www.tate.org.uk/art/artworks/T00247')
A('Q28547912', 'Portrait of a Gentleman, possibly Hugh Marriott', 'A man in a powdered wig and fawn coat turns to look out from a painted stone oval.\nGeorge Beare worked as a portrait painter around Salisbury in the 1740s. This likeness of 1746, perhaps of Hugh Marriott, is direct and unflattering, with a ruddy complexion and solid figure. A plain dark ground surrounds him.', [
    sp(0.516, 0.23, 0.1, 'His face', 'Pink cheeks and a steady gaze give him a lively presence.'),
    sp(0.541, 0.397, 0.07, 'Neckcloth', 'A white cloth is loosely knotted and falls over the waistcoat.'),
    sp(0.654, 0.668, 0.1, 'Buttons', 'Large covered buttons run down the front of the plain coat.'),
], 'https://www.tate.org.uk/art/artworks/T00201')
A('Q28548111', 'A Jacobite Group in St James Park', 'A fashionable party rests under the trees of a London park at dusk.\nPetrus Johannes van Reysschoot, a Flemish painter who worked in Britain, made this around 1740. Its title links the sitters to the Jacobites, supporters of the exiled Stuart kings, whose sympathies were usually shown only by discreet signs.', [
    sp(0.224, 0.63, 0.11, 'Silver gown', 'A seated lady in shining satin holds something small in her lap.'),
    sp(0.559, 0.339, 0.08, 'Lady in red', 'Standing upright, she rises above the others against the evening sky.'),
    sp(0.844, 0.691, 0.07, 'The boy', 'At the right a child in dark clothes stoops near the water.'),
], 'https://www.tate.org.uk/art/artworks/T07092')
A('Q28548118', 'Turf Cutters', 'A man levers out a block of peat while two women work above him on the bank.\nThomas Wade painted this country scene of hard labour with close, clear detail. The dark cut earth fills the lower half, and the figures stand out sharply against a bright, broken sky. Others can be seen at work far off.', [
    sp(0.412, 0.553, 0.11, 'The digger', 'With sleeves rolled up, he puts his weight behind the long tool.'),
    sp(0.357, 0.094, 0.08, 'Standing woman', 'She pauses on the bank and looks out across the moor.'),
    sp(0.824, 0.918, 0.09, 'The dog', 'A thin dog noses at the ground in the lower corner.'),
], 'https://www.tate.org.uk/art/artworks/T07050')
A('Q28548217', 'The Belvoir Hunt: Jumping into and out of a Lane', 'Riders in scarlet leap a sunken lane while the hunt streams away across the fields.\nHenry Thomas Alken painted this around 1830. He was famous for lively sporting scenes, and here he shows the mishaps as well as the dash, with one horse scrambling awkwardly down the bank. Hounds are already well ahead.', [
    sp(0.214, 0.577, 0.09, 'Stumbling horse', 'A grey horse pitches steeply into the hollow with its rider clinging on.'),
    sp(0.712, 0.732, 0.11, 'Full stretch', 'A bay horse flies over the gap with legs fully extended.'),
    sp(0.529, 0.187, 0.1, 'Open country', 'Rolling fields and a cloudy sky give the chase plenty of room.'),
], 'https://www.tate.org.uk/art/artworks/T02353')
A('Q28548291', 'Broodmares and Colts in a Landscape', 'Mares and foals gather in a glade beneath tall, dense trees.\nGeorge Barret, an Irish-born landscape painter who settled in London, gives the woodland as much attention as the horses. The animals are lit against the deep greens, and a dog lies watching at the front. Evening light touches the upper branches.', [
    sp(0.641, 0.798, 0.08, 'White mare', 'The pale coat makes this horse the brightest thing in the group.'),
    sp(0.793, 0.957, 0.041, 'The dog', 'A brown hound rests on the grass and keeps an eye out.'),
    sp(0.173, 0.847, 0.08, 'Mounted man', 'A rider in a red coat waits quietly at the left.'),
], 'https://www.tate.org.uk/art/artworks/T02359')
A('Q28548618', 'Miss Jackson', 'A young woman holds open a book of music and points to a line with one finger.\nJohn Downman painted this small oval portrait in 1778. He showed her in profile against an evening sky, with a flowered cap, a red shawl and a yellow dress that suggest a taste for performance.', [
    sp(0.426, 0.355, 0.09, 'Her profile', 'A pale face with rosy cheeks looks off towards the right.'),
    sp(0.723, 0.584, 0.12, 'The music', 'Rows of notes are painted clearly enough to suggest a real score.'),
    sp(0.465, 0.157, 0.09, 'Headdress', 'Flowers and ribbons crown her dark hair above a neat fringe.'),
], 'https://www.tate.org.uk/art/artworks/T01885')
A('Q28548701', 'Susannah Lloyd', 'A young woman with dark curls and bright cheeks looks to one side, wrapped in pale muslin.\nJohn Constable painted this portrait around 1806, before landscape became his main work. The broad, quick strokes in the dress and background already show how freely he liked to handle paint. She does not meet the viewer.', [
    sp(0.489, 0.292, 0.12, 'Her face', 'Warm colour in the cheeks and lips makes her seem alert.'),
    sp(0.476, 0.793, 0.16, 'White dress', 'Thick, loose sweeps of paint describe the light fabric, and it draws the eye.'),
    sp(0.2, 0.146, 0.12, 'Dark backdrop', 'Restless strokes of green and black suggest foliage behind her.'),
], 'https://www.tate.org.uk/art/artworks/T01141')
A('Q28551483', 'Thomas, 2nd Baron Mansel of Margam with his Blackwood Half-Brothers and Sister', "Four young people pose together, the eldest holding a gun and a bird from the shoot.\nAllan Ramsay, the leading Scottish portrait painter of his day, made this in 1742. It links Lord Mansel with the younger children of his mother's later marriage, and their hands and glances tie the group together.", [
    sp(0.773, 0.231, 0.09, 'Lord Mansel', 'Wearing a cocked hat, the eldest stands tallest with his gun.'),
    sp(0.275, 0.503, 0.09, 'The sister', 'In white, she turns in profile and reaches towards her brother.'),
    sp(0.135, 0.57, 0.08, 'Youngest child', 'A small boy peeps out at the viewer with a grin.'),
], 'https://www.tate.org.uk/art/artworks/T05494')
A('Q28551488', 'Philadelphia Hannah, 1st Viscountess Cremorne', "An elderly lady in black stands full length beside a peer's crimson robe.\nThomas Lawrence was not yet twenty when he painted this around 1789. The sitter was a granddaughter of William Penn, founder of Pennsylvania, and the grand setting contrasts with her plain, grave dress. She stands very upright on a patterned floor.", [
    sp(0.53, 0.27, 0.06, 'Her face', 'A large white frilled cap surrounds her calm, lined features.'),
    sp(0.799, 0.438, 0.09, "Peer's robe", 'Red velvet and ermine are laid beside her with a coronet.'),
    sp(0.085, 0.73, 0.07, 'Storm outside', 'A stormy view of trees and hills opens on the left.'),
], 'https://www.tate.org.uk/art/artworks/T05466')
A('Q28552265', 'Portrait of a Gentleman, probably Arthur Parsons MD', 'A man in a long curling wig and russet robe looks out from an oval.\nSimon Du Bois, born in Antwerp, painted portraits in England in the later seventeenth century. This one, of about 1683, is thought to show Arthur Parsons, a physician, and is finished with great care. The background is left dark and plain.', [
    sp(0.48, 0.323, 0.1, 'The gaze', 'Clear eyes and a closed mouth give a reserved expression.'),
    sp(0.604, 0.626, 0.08, 'Lace cravat', 'Fine lace is picked out sharply against the dark colours.'),
    sp(0.246, 0.772, 0.12, 'Russet drapery', 'Deep folds of rich cloth are wrapped loosely about his shoulder.'),
], 'https://www.tate.org.uk/art/artworks/T07469')
A('Q28552689', 'Portrait of a Lady (? Mrs Edmund Peel)', 'A young woman in white, with a black lace shawl, holds her hat before her.\nFrancis Grant was the most fashionable portrait painter of Victorian society and later president of the Royal Academy. The sitter may be Mrs Edmund Peel, shown standing full length against rocks and distant hills. Warm foliage rises behind her.', [
    sp(0.544, 0.198, 0.08, 'Her face', 'Smooth dark hair frames a composed face with a slight smile.'),
    sp(0.537, 0.595, 0.1, 'The black hat', 'Held low in both hands, it stands out against the white dress.'),
    sp(0.125, 0.501, 0.08, 'Distant hills', 'Blue slopes and clouds give a sense of open air.'),
], 'https://www.tate.org.uk/art/artworks/T06456')
A('Q28553108', 'A Study', 'A young woman in a dark hat and grey dress leans back in a chair.\nSidney Starr painted this in 1887, when he was close to Whistler and Sickert. The limited colours, dark ground and swift strokes show their influence, and the long white scarf cuts across the figure like a flash of light.', [
    sp(0.552, 0.219, 0.09, 'Under the hat', 'Her pale face and red lips glow against the black brim.'),
    sp(0.269, 0.48, 0.09, 'White scarf', 'One bold diagonal stroke of white leads the eye downwards.'),
    sp(0.578, 0.501, 0.07, 'Resting hand', 'Her hand lies loosely on the arm of the chair.'),
], 'https://www.tate.org.uk/art/artworks/T03643')
A('Q28553494', 'Haycocks and Sun', 'Conical stooks stand across a mown field as a pink sun sinks behind the trees.\nNorman Garstin, an Irish painter who settled in Cornwall among the Newlyn artists, worked this small scene with a light touch. The violet sky and pale gold field catch the hush of a summer evening.', [
    sp(0.696, 0.294, 0.06, 'The low sun', 'A soft orange disc sits just above the dark treeline.'),
    sp(0.305, 0.561, 0.08, 'Stooks', 'Each sheaf stack casts a little violet shadow on the stubble.'),
    sp(0.783, 0.908, 0.089, 'Name in the straw', 'The painter wrote his name boldly into the straw in the corner.'),
], 'https://www.tate.org.uk/art/artworks/T03163')
A('Q28553725', 'A Fishing Boat in Dieppe Harbour', 'A dark fishing boat rides on green water below the white cliffs and houses of Dieppe.\nChristopher Wood painted this in 1929, a year before his death. He deliberately used a simple, direct manner, with flat colour and firm shapes, and tipped the deck so that nets and gear can all be seen.', [
    sp(0.522, 0.688, 0.12, 'The deck', 'Coiled ropes and fittings are set out clearly along the planks.'),
    sp(0.168, 0.294, 0.09, 'White cliffs', 'Chalk headlands topped with green close off the harbour, and it draws the eye.'),
    sp(0.802, 0.355, 0.09, 'Waterfront', 'Tall narrow houses and a spire crowd along the quay.'),
], 'https://www.tate.org.uk/art/artworks/T07799')
A('Q28554693', 'Riders Encountering a Figure of Fate', 'An armoured horseman halts in a dark wood to hear an old figure who raises a hand.\nMarcellus Laroon the Younger, a soldier as well as a painter, made this around 1730. The meeting has the air of a warning or prophecy from a poem or romance, set under a gathering sky.', [
    sp(0.378, 0.334, 0.08, 'The knight', 'A plumed helmet tops the rider as he bends to listen.'),
    sp(0.811, 0.574, 0.08, 'The stranger', 'A bent old figure leans on a staff and lifts one hand.'),
    sp(0.216, 0.532, 0.1, 'The horse', 'The golden-brown mount dips its head and paws the ground.'),
], 'https://www.tate.org.uk/art/artworks/T00911')
A('Q28555374', 'The Waterfalls, Pistil Mawddach, North Wales', "White water tumbles down a rocky face into a dark pool in the Welsh hills.\nSamuel Palmer painted this around 1835, after touring Wales in search of dramatic scenery. Sunlight picks out the spray and autumn colours, while tiny figures at the water's edge give the scale. The sky shows only at the top.", [
    sp(0.61, 0.403, 0.13, 'The falls', 'Broken white streams spill over ledge after ledge of rock.'),
    sp(0.321, 0.88, 0.05, 'Small figures', 'Two people crouch by the pool, dwarfed by the cliffs.'),
    sp(0.224, 0.182, 0.1, 'Overhanging tree', 'Dark branches lean out from the rock at the upper left.'),
], 'https://www.tate.org.uk/art/artworks/T01069')
A('Q28564052', 'Thetis Accepting the Shield of Achilles from Vulcan', 'The sea goddess floats down on a cloud as the smith god lifts a great shield to her.\nJames Thornhill, who decorated the Painted Hall at Greenwich, shows the moment from Homer when Thetis obtains new armour for her son. Workers, cupids and pieces of armour crowd the forge. The colours are warm and bright.', [
    sp(0.539, 0.146, 0.08, 'Thetis', 'Wrapped in blue drapery, she leans from the cloud to receive the gift.'),
    sp(0.437, 0.303, 0.08, 'The shield', 'Vulcan heaves the gilded disc up with both arms, and it draws the eye.'),
    sp(0.712, 0.856, 0.1, 'Armour', 'Helmets, a sword and breastplates lie heaped at the front.'),
], 'https://www.tate.org.uk/art/artworks/T00814')
A('Q28553103', 'The Gardens, Chelsea Embankment', 'A pale path curves past a statue on a plinth beneath bare spring trees.\nPaul Maitland, who painted quiet corners of London and was linked with Whistler and Sickert, made this around 1889. Soft greys, lilacs and greens catch the thin light of a cool day by the river. The path is almost empty.', [
    sp(0.377, 0.449, 0.08, 'The statue', 'A seated figure on a tall base looks out over the gardens.'),
    sp(0.807, 0.835, 0.09, 'Railings', 'A low fence follows the bend of the path round the grass.'),
    sp(0.785, 0.25, 0.13, 'Bare branches', 'Thin twigs make a lacy screen against the whitish sky.'),
], 'https://www.tate.org.uk/art/artworks/T03625')
A('Q28555439', 'Study of a Tree', 'One tall, rugged trunk rises almost the full height of a narrow picture.\nJohn Linnell painted this from nature around 1806, when he was a teenager and young artists were being urged to sketch outdoors. Every knot and patch of bark is observed against a cloudy blue sky. The tall canvas suits the subject.', [
    sp(0.511, 0.626, 0.12, 'Knotted bark', 'Lumps and hollows are modelled carefully where the light falls.'),
    sp(0.213, 0.167, 0.14, 'Foliage', 'Dense dark leaves press in along the left side, and it draws the eye.'),
    sp(0.83, 0.188, 0.12, 'Open sky', 'White clouds drift across the patch of open blue, and it draws the eye.'),
], 'https://www.tate.org.uk/art/artworks/T01490')
A('Q28552802', 'Narcissus and Echo', 'In a wide valley, small figures lie beside a pool under a tall tree.\nJ. M. W. Turner exhibited this in 1804, taking the story from Ovid. Narcissus is lost in his own reflection while the nymph Echo pines for him, and the grand landscape owes much to Claude and Poussin.', [
    sp(0.26, 0.88, 0.08, 'By the water', 'The figures of the story are tiny and half hidden in shadow.'),
    sp(0.732, 0.244, 0.12, 'Tall tree', 'A dense crown of leaves rises high on the right side.'),
    sp(0.305, 0.447, 0.09, 'Far mountain', 'A blue peak closes the view beyond the wooded slopes.'),
], 'https://www.tate.org.uk/art/artworks/turner-narcissus-and-echo-t03869')
A('Q28553981', 'The Creation of Light', 'A great nude figure soars upwards among billowing clouds as the sun bursts over the sea.\nGeorge Richmond painted this in 1826, while still in his teens and deeply under the spell of William Blake. He was one of the young followers who called themselves the Ancients. The whole design is bold and clear.', [
    sp(0.551, 0.146, 0.07, 'Raised hand', 'The arm reaches high, as if commanding the clouds to part.'),
    sp(0.862, 0.407, 0.1, 'New light', 'Sharp golden rays spread like petals above the horizon, and it draws the eye.'),
    sp(0.862, 0.71, 0.12, 'The waters', 'Dark waves and land stretch away below the rising figure.'),
], 'https://www.tate.org.uk/art/artworks/T04164')
A('Q28554034', 'Moses Indignant at the Golden Calf', 'Moses flings up his arms in anger, the tablets of the law falling at his feet.\nWilliam Blake painted this in tempera around 1799, one of many Bible subjects made for his patron Thomas Butts. The calf stands at the upper left, and the surface has darkened and cracked with age.', [
    sp(0.579, 0.177, 0.11, 'Moses', 'His bearded head turns away as both arms rise in fury.'),
    sp(0.149, 0.094, 0.09, 'The calf', 'The idol stands on high in the upper corner, and it draws the eye.'),
    sp(0.624, 0.95, 0.069, 'Tablets', 'The stone slabs lie tumbled at the bottom of the picture.'),
], 'https://www.tate.org.uk/art/artworks/T04134')
A('Q28554752', 'Study of Buildings', 'A tumbledown gabled shed stands against a clear blue sky.\nJohn Linnell painted this from nature around 1806, as a young student sketching outdoors near London. Broken tiles, patched boards and crumbling plaster are recorded with sharp interest, with no attempt to tidy them up. Such close studies taught him how things are built.', [
    sp(0.468, 0.27, 0.11, 'The gable', 'Plaster has flaked away to show the rough wall beneath.'),
    sp(0.59, 0.635, 0.08, 'Shutter', 'A weathered wooden flap closes the opening under the roof.'),
    sp(0.092, 0.476, 0.08, 'Chimneys', 'More ruined shapes rise behind on the left side, and it draws the eye.'),
], 'https://www.tate.org.uk/art/artworks/T00935')
A('Q28552197', 'Portrait of Lady Tate', 'A woman in white satin and pink silk sits facing the viewer against a deep red wall.\nHubert von Herkomer painted this in 1899. The sitter, Amy Tate, was the second wife of Sir Henry Tate, the sugar refiner whose gift of pictures founded the gallery that bears his name.', [
    sp(0.514, 0.334, 0.08, 'Her face', 'She looks straight out with a calm and thoughtful expression.'),
    sp(0.541, 0.511, 0.09, 'Lace collar', 'A deep frill of lace encircles her shoulders, and it draws the eye.'),
    sp(0.189, 0.689, 0.12, 'Pink wrap', 'Glossy silk slides from the chair in broad, shining folds.'),
], 'https://www.tate.org.uk/art/artworks/T07477')
A('Q28552728', 'Portrait of Mary Villiers, Duchess of Richmond, with her Son and Daughter', 'A lady sits between curtain and window, her arm around two children who join hands.\nJohn Michael Wright painted this around 1661. It shows the Duchess of Richmond with her son Esme, who was to die young, and her daughter Mary. A dark landscape with slim trees can be glimpsed through the window at the right.', [
    sp(0.417, 0.224, 0.09, 'The duchess', 'She tilts her head and looks out with a grave expression.'),
    sp(0.508, 0.522, 0.09, 'Young Esme', 'The golden-haired boy stands at the centre of the group.'),
    sp(0.51, 0.944, 0.054, 'Joined hands', 'Small hands clasp one another, tying the family together, and it draws the eye.'),
], 'https://www.tate.org.uk/art/artworks/T06455')
A('Q28564122', 'Priam Pleading with Achilles for the Body of Hector', "The old king of Troy bows low over the hand of the warrior who killed his son.\nGavin Hamilton, a Scottish painter based in Rome, took this from the last book of Homer's Iliad and painted it around 1775. The frieze-like grouping and sober light are early signs of Neoclassicism.", [
    sp(0.519, 0.766, 0.09, 'Priam', 'The king sinks down in grief and humility before his enemy.'),
    sp(0.285, 0.578, 0.09, 'Achilles', 'Seated on his couch, the hero turns his head away.'),
    sp(0.234, 0.125, 0.07, 'Hanging lamp', 'Small flames light the dark interior of the tent, and it draws the eye.'),
], 'https://www.tate.org.uk/art/artworks/T00864')
A('Q28565566', 'Sir Robert Leighton after Coursing, with a Groom and a Couple of Greyhounds', 'A sportsman on a dark horse pauses on open ground as his groom holds up a hare.\nJohn Ferneley, a Leicestershire painter of horses and hunting, made this around 1816. Coursing means chasing hares with greyhounds, and the dogs now rest under a wide evening sky. A bare tree frames the right edge.', [
    sp(0.72, 0.42, 0.08, 'Sir Robert', 'In top hat and dark coat, he sits easily in the saddle.'),
    sp(0.35, 0.55, 0.09, 'The groom', "He stands beside the grey horse, showing the day's catch."),
    sp(0.56, 0.793, 0.08, 'Greyhound', 'A pale hound lies on the turf after the run.'),
], 'https://www.tate.org.uk/art/artworks/T03424')
A('Q28566667', 'Children at the Burn', 'Two children play beside a stream below a line of rickety fencing.\nJohn Quinton Pringle, a Glasgow optician who painted in his spare time, built the scene from small square touches of colour. Purples, browns and blues shimmer together like a mosaic, with the figures almost woven into the bank.', [
    sp(0.783, 0.624, 0.07, 'Blue smock', 'One child in bright blue bends forward beside the water.'),
    sp(0.102, 0.683, 0.07, 'White collar', 'The other child stands at the left in pale clothes.'),
    sp(0.386, 0.297, 0.12, 'The fence', 'Uneven palings march across the slope beneath the trees, and it draws the eye.'),
], 'https://www.tate.org.uk/art/artworks/T02006')
A('Q28567846', 'The Infant of the Apocalypse Saved from the Dragon', "Saint John, writing on the shore, looks up as angels carry a child to safety.\nJoseph Severn, the friend who nursed John Keats in Rome, painted this vision from the Book of Revelation. Clear colours and smooth outlines show what he had learned from Italian art. An eagle, the saint's symbol, sits nearby.", [
    sp(0.517, 0.157, 0.1, 'The child', 'Angels lift the infant up into a circle of light.'),
    sp(0.24, 0.772, 0.1, 'Saint John', 'He reclines with his scroll, gazing at the vision above.'),
    sp(0.473, 0.522, 0.08, 'Bound figure', 'A chained angel plunges head first towards the depths below.'),
], 'https://www.tate.org.uk/art/artworks/T03357')
A('Q28568286', 'Windsor Castle', 'The long outline of the royal castle rises beyond a meadow and a still stretch of the Thames.\nWilliam Havell painted this around 1807, in the years when British artists were taking their oils outdoors. Broad bands of cloud, trees and water give the view a fresh, direct feel. The meadow lies wide and level.', [
    sp(0.407, 0.353, 0.12, 'The castle', 'Towers and battlements form a soft silhouette against the sky.'),
    sp(0.183, 0.647, 0.08, 'Cattle', 'Cows graze and rest on the flat green meadow, and it draws the eye.'),
    sp(0.508, 0.901, 0.096, 'Reflections', 'The calm river mirrors the banks and the cloudy light.'),
], 'https://www.tate.org.uk/art/artworks/T03394')
A('Q7775719', 'The Wood of the Self-Murderers: The Harpies and the Suicides', 'Dante and Virgil walk through a grim wood whose trunks hold imprisoned souls.\nWilliam Blake made this watercolour in the 1820s for his series on the Divine Comedy. In the thirteenth canto of the Inferno, those who took their own lives become trees, and Harpies with human faces perch in the branches.', [
    sp(0.458, 0.131, 0.11, 'Harpy', 'A bird with a human face spreads its wings above the path.'),
    sp(0.478, 0.654, 0.12, 'The poets', 'Dante and Virgil stand close together, one in red and one in blue.'),
    sp(0.244, 0.77, 0.1, 'Faces in wood', 'A human form can be made out within the twisted trunk.'),
], 'https://www.tate.org.uk/art/artworks/N03356')

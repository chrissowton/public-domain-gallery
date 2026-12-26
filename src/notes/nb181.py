# Batch 181: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC20887', 'Portrait of a Young Girl', "A girl in a broad white collar and embroidered sleeves gazes out from a dark ground, pearls threaded through her pinned hair.\nDubordieu worked in Leiden and painted its prosperous families. The sitter is dressed much like an adult, and the painter lavishes care on lace, gold chains and the knot of ribbon that proclaim the household's standing.", [
    sp(0.479, 0.563, 0.11, 'The collar', 'A wide circle of fine linen edged in lace frames her head and shoulders.'),
    sp(0.504, 0.866, 0.07, 'Ribbon rosette', 'Loops of pale satin make a bright accent at the waist of the dark bodice.'),
], ['Art Institute of Chicago: Portrait of a Young Girl', 'https://www.artic.edu/artworks/20887'])
A('AIC65845', 'Autumn River Scene, The Brook', 'A shallow brook runs past a bank thick with russet trees, thistles and ferns under a pale sky.\nBates, an English painter, was known for closely observed views of the countryside. Every seed head and fallen branch is described, while small figures resting on the slope give scale to a quiet afternoon in late autumn.', [
    sp(0.224, 0.629, 0.07, 'Resting figures', 'Two small people sit on the grassy bank above the water, almost hidden.'),
    sp(0.712, 0.833, 0.1, 'Thistles', 'Seeding stems in the foreground are picked out one by one against the shadows.'),
], ['Art Institute of Chicago: Autumn River Scene, The Brook', 'https://www.artic.edu/artworks/65845'])
A('AIC111730', 'The Roll Call of the Last Victims of the Terror', 'Prisoners crowd a vaulted hall while an official reads out the names of those to be taken away.\nMuller looks back to the French Revolution and the last days of the Reign of Terror. Instead of showing violence, he spreads fear, resignation and farewell across many faces, gathered around the man holding the list.', [
    sp(0.417, 0.602, 0.07, 'The official', 'Standing at the centre in blue, he reads the list that decides each fate.'),
    sp(0.715, 0.757, 0.09, 'Farewells', 'A woman kneels and clings to another, as the group around them looks on.'),
], ['Art Institute of Chicago: The Roll Call of the Last Victims of the Terror', 'https://www.artic.edu/artworks/111730'])
A('AIC53064', 'Antiochus Yearning for Stratonice', "A pale young man lies in bed while a physician takes his pulse, a crowned woman stands near and a king sits brooding.\nThe doctor has discovered that the prince is ill with love for his father's young wife. Pozzi lays out the tale clearly, so that glances and gestures reveal the secret.", [
    sp(0.641, 0.393, 0.08, 'Stratonice', 'Dressed in white and crowned, she draws the longing gaze of the sick prince.'),
    sp(0.864, 0.626, 0.1, 'The king', 'Sunk in his red cloak, the father weighs what he has just learned.'),
], ['Art Institute of Chicago: Antiochus Yearning for Stratonice', 'https://www.artic.edu/artworks/53064'])
A('AIC15698', 'Portrait of Isabella of Bourbon', 'A young queen with curled hair, pearls and a great ruff turns her eyes to the viewer.\nIsabella of France was the first wife of Philip IV of Spain. This painting follows a type made by Rubens, and the loose brown background with stray sketches shows the panel in an informal, working state.', [
    sp(0.476, 0.334, 0.09, 'The face', 'Smooth, bright flesh is finished far more carefully than the rest of the panel.'),
    sp(0.122, 0.313, 0.08, 'Sketched eye', 'A second face is faintly begun in the brown paint beside the sitter.'),
], ['Art Institute of Chicago: Portrait of Isabella of Bourbon', 'https://www.artic.edu/artworks/15698'])
A('AIC102088', 'Assumption of the Virgin', 'Angels lift Mary into a glowing sky while the apostles kneel around her empty tomb below.\nCoffermans worked in Antwerp and often repeated older Netherlandish designs. The small panel divides clearly into earth and heaven, with rings of rosy cloud marking the passage between them and bright robes leading the eye upward.', [
    sp(0.488, 0.25, 0.1, 'The Virgin', 'Hands joined in prayer, she rises surrounded by angels with outstretched wings.'),
    sp(0.457, 0.772, 0.08, 'Empty tomb', 'The open stone coffin is the point around which the astonished apostles gather.'),
], ['Art Institute of Chicago: Assumption of the Virgin', 'https://www.artic.edu/artworks/102088'])
A('AIC60627', 'Lady at Her Toilette', 'A woman in a shimmering white gown is attended by two companions while a little girl looks on.\nLonghi was the chronicler of polite life in Venice. A pool of light picks out the group against dark damask walls, and the small ceremonies of dressing and taking refreshment are recorded with gentle amusement.', [
    sp(0.540, 0.658, 0.1, 'White gown', 'Broad folds of satin with a gold border catch most of the light in the room.'),
    sp(0.767, 0.814, 0.06, 'Little girl', "She stands at the lady's side and copies the manners of the grown women."),
], ['Art Institute of Chicago: Lady at Her Toilette', 'https://www.artic.edu/artworks/60627'])
A('AIC47582', 'Hampstead, Stormy Sky', 'Heavy brown and grey clouds sweep over a rolling heath with clumps of trees and a small pool.\nThe picture is painted in the manner of John Constable, who studied the skies above Hampstead with great attention. Rapid, loaded strokes make the weather seem to move, and leave the distant buildings as mere flecks.', [
    sp(0.61, 0.205, 0.14, 'Storm cloud', 'A dark diagonal mass drives across the sky and dominates the whole view.'),
    sp(0.508, 0.925, 0.07, 'The pool', 'A small patch of water reflects what little light reaches the hollow.'),
], ['Art Institute of Chicago: Hampstead, Stormy Sky', 'https://www.artic.edu/artworks/47582'])
A('AIC105604', 'Portrait of Dāvūd Gūrcū', 'An elderly man with a white beard, yellow turban and red robe sits with his hand near a curved dagger.\nGirodet painted the sitter in Paris and rendered face, cloth and metal with polished precision. The dark green background lets the warm colours glow, and the steady eyes give the portrait great presence.', [
    sp(0.394, 0.292, 0.09, 'The face', 'Every crease and strand of the white beard is observed with remarkable care.'),
    sp(0.597, 0.574, 0.07, 'The dagger', 'A carved hilt juts from the sash and gleams against the orange silk.'),
], ['Art Institute of Chicago: Portrait of Dāvūd Gūrcū', 'https://www.artic.edu/artworks/105604'])
A('AIC64740', 'Landscape, Sunset', 'A band of fiery orange glows behind dark trees and is mirrored in a pool in the meadow.\nIn his late works Inness dissolved detail into soft, deep colour. A tiny figure can just be made out in the dusk, and the whole field seems to hold the warmth of the vanishing day.', [
    sp(0.631, 0.133, 0.09, 'Sunset sky', 'A strip of intense orange is the only bright light left in the landscape.'),
    sp(0.854, 0.448, 0.05, 'Figure', 'A small dark shape stands alone near the edge of the glowing water.'),
], ['Art Institute of Chicago: Landscape, Sunset', 'https://www.artic.edu/artworks/64740'])
A('AIC107920', 'Portrait of Elizabeth of Austria, Wife of King Charles IX', 'A young queen wears a lace ruff, jewelled cap and black velvet hung with strings of pearls.\nThe picture follows the courtly manner of François Clouet, portraitist to the French kings. Its cool grey ground and smooth modelling keep attention on the composed face, while gold lettering names the sitter.', [
    sp(0.502, 0.292, 0.08, 'Calm face', 'Pale, finely drawn features express the reserve expected of royalty.'),
    sp(0.53, 0.73, 0.11, 'Pearls and jewels', 'Heavy strands and gem settings are recorded one by one over the dark velvet.'),
], ['Art Institute of Chicago: Portrait of Elizabeth of Austria, Wife of King Charles IX', 'https://www.artic.edu/artworks/107920'])
A('AIC27777', 'The Sisters', 'Two young women stand arm in arm in a garden at dusk, with a watering can on the grass.\nInness is better known for landscape, and here too mood matters most. The figures are placed against a pale sky and dense shrubs, their long dresses in ochre and blue joining them into a single shape.', [
    sp(0.352, 0.313, 0.09, 'The pair', 'Heads inclined together, the two women look out with a quiet seriousness.'),
    sp(0.809, 0.699, 0.07, 'Watering can', 'Left on the lawn, it suggests a task put aside for a moment.'),
], ['Art Institute of Chicago: The Sisters', 'https://www.artic.edu/artworks/27777'])
A('AIC65920', 'Provincetown', 'Overlapping triangles, arcs and striped curves in pink, black, grey and brick red build a tall central shape.\nHartley spent the summer of 1916 at Provincetown on Cape Cod. The flat planes may recall sails and the harbour, but the picture is above all a balanced arrangement of shape and subdued colour.', [
    sp(0.351, 0.417, 0.12, 'Pink triangle', 'A broad wedge of soft colour rises like a sail toward the top.'),
    sp(0.477, 0.814, 0.11, 'Striped ring', 'A curving band of black and white marks sweeps around the base of the forms.'),
], ['Art Institute of Chicago: Provincetown', 'https://www.artic.edu/artworks/65920'])
A('AIC75974', 'Portrait of a Court Lady', 'A woman in black velvet and a high white ruff stands with one hand on a chair and another holding a jewel.\nThe style follows Antonis Mor, whose dignified court portraits were imitated across Europe. Against a plain ground, the sharp light on face, ruff and hands conveys poise and rank.', [
    sp(0.492, 0.23, 0.09, 'Ruff and face', 'Tight white pleats set off a pale face with a direct, guarded look.'),
    sp(0.531, 0.616, 0.07, 'Jewel', 'She holds an ornament at her waist, turning it slightly for the viewer to see.'),
], ['Art Institute of Chicago: Portrait of a Court Lady', 'https://www.artic.edu/artworks/75974'])
A('AIC5292', 'The Terrace', 'Sunlit houses, washing lines and a terrace with potted plants rise above an old bridge.\nThis view follows the manner of Canaletto, the great painter of Venice and its surroundings. Crisp shadows and weathered plaster are described with care, and small figures going about their tasks give the quiet corner its life.', [
    sp(0.407, 0.587, 0.13, 'Sunlit house', 'Warm light falls on pale walls, balconies and tiled roofs behind the terrace.'),
    sp(0.864, 0.807, 0.06, 'Man on the stairs', 'A small figure climbs the steps at the right with his load.'),
], ['Art Institute of Chicago: The Terrace', 'https://www.artic.edu/artworks/5292'])
A('AIC61139', 'William Bonham', 'A man in a brown coat sits bolt upright on a green chair, one hand on a small box.\nBonnell was a travelling painter in the young United States. His flat modelling, large clear eyes and simple background are typical of such self-trained artists, and give the sitter an intent and memorable presence.', [
    sp(0.478, 0.271, 0.09, 'Wide eyes', 'Carefully outlined features meet the viewer with a fixed and earnest look.'),
    sp(0.566, 0.824, 0.08, 'Box in hand', "The object on the table may allude to the sitter's trade or habits."),
], ['Art Institute of Chicago: William Bonham', 'https://www.artic.edu/artworks/61139'])
A('AIC15720', 'Landscape with Figures Crossing a Bridge', 'Travellers cross a small stone bridge over a stream, framed by leafy trees under a rosy sky.\nRathbone painted English landscapes in a calm, ordered style that looked back to Claude and Gainsborough. The golden haze softens the distance and turns a simple country road into an idyll of late afternoon.', [
    sp(0.386, 0.691, 0.07, 'Riders on the bridge', 'A walker and a figure on horseback pause above the running water.'),
    sp(0.206, 0.239, 0.1, 'Great tree', 'Its rounded crown frames the left side and balances the open sky.'),
], ['Art Institute of Chicago: Landscape with Figures Crossing a Bridge', 'https://www.artic.edu/artworks/15720'])
A('AIC61141', 'Mrs. William Bonham (Ann Warford)', "A woman in a dark dress and white ruffled collar sits with her hands folded over a red bag.\nThis is the companion to the painter's portrait of her husband. The plain brown wall and slanting light are simply handled, while collar, comb and gold beads are set down with loving precision.", [
    sp(0.503, 0.376, 0.09, 'Face and comb', 'A high knot of hair and a tortoiseshell comb crown the small, serious face.'),
    sp(0.491, 0.908, 0.07, 'Red bag', 'The patterned fabric gives the one strong colour in an otherwise sober dress.'),
], ['Art Institute of Chicago: Mrs. William Bonham (Ann Warford)', 'https://www.artic.edu/artworks/61141'])
A('AIC90207', 'Movement No. 10', 'A pear and two bananas sit on angular white folds over a dark round tray.\nHartley painted this in 1917, when he was exploring the lessons of Cubism. The still life is flattened into clean planes, so that the rounded fruit plays against the sharp edges of the cloth. Muted colours hold it together.', [
    sp(0.488, 0.522, 0.08, 'The pear', 'Its warm, rounded body is the clearest object among the flat shapes.'),
    sp(0.529, 0.841, 0.1, 'Folded cloth', 'Stepped white planes are stacked like paper beneath the fruit.'),
], ['Art Institute of Chicago: Movement No. 10', 'https://www.artic.edu/artworks/90207'])
A('AIC51541', 'Prancing Horse', 'A dappled white horse rears on its hind legs before dark foliage and a patch of stormy sky.\nThe painting follows Théodore Géricault, who was passionate about horses and their movement. The pale coat flashes against the deep greens, and the arched neck and flying tail express restless energy. No rider or rein restrains it.', [
    sp(0.437, 0.281, 0.09, 'Head and neck', "The arched neck and flaring nostril show the animal's high spirit."),
    sp(0.081, 0.686, 0.09, 'Flowing tail', 'Long pale strands sweep down to the ground behind the rearing body.'),
], ['Art Institute of Chicago: Prancing Horse', 'https://www.artic.edu/artworks/51541'])
A('AIC81525', "Woman's Head", 'A woman leans back against a yellow cushion with her eyes half closed and one hand at her breast.\nBesnard was admired for bold colour and unusual effects of light. Orange and yellow reflections play across the skin, and the loose brushwork gives the pose a languid, dreaming air. The effect is intimate and warm.', [
    sp(0.409, 0.292, 0.1, 'Closed eyes', 'The tilted head and lowered lids suggest reverie or weariness.'),
    sp(0.83, 0.626, 0.09, 'Resting hand', 'Long fingers lie lightly on the bodice, painted with quick warm strokes.'),
], ["Art Institute of Chicago: Woman's Head", 'https://www.artic.edu/artworks/81525'])
A('AIC2823', 'Portrait of a Boy', 'A boy in black with a broad white collar stands holding a cane, a small dog at his feet.\nCarrière is known for figures that emerge from a soft brown haze. Here the pale face, collar and hand are the chief lights, and the surroundings dissolve into shadow around the slight upright figure.', [
    sp(0.49, 0.209, 0.07, 'Face and collar', 'A luminous face above crisp white holds the attention in the gloom.'),
    sp(0.138, 0.751, 0.07, 'The dog', 'The small companion sits almost lost in the warm darkness.'),
], ['Art Institute of Chicago: Portrait of a Boy', 'https://www.artic.edu/artworks/2823'])
A('AIC81500', 'Theocritus', 'In the twilight of a farmyard, a seated man and a girl in white meet beside a felled log and a haystack.\nCazin evokes the ancient Greek poet of shepherds, but sets the scene in the French countryside. Muted violet and brown tones make the classical subject feel near and wistful.', [
    sp(0.793, 0.626, 0.08, 'Girl in white', 'Crowned with leaves, she stands like a visitor from an older world.'),
    sp(0.601, 0.417, 0.11, 'Haystack', 'Its great thatched cone rises above the cottages and anchors the view.'),
], ['Art Institute of Chicago: Theocritus', 'https://www.artic.edu/artworks/81500'])
A('AIC5288', 'Portico with a Lantern', 'Through a great arched portico with a hanging lantern, the view opens on a sunlit house, ruins and water.\nThe scene is an imaginary view in the manner of Canaletto, which combines Venetian buildings with ancient fragments. The dark arches act as a stage frame for the brilliant light beyond.', [
    sp(0.386, 0.211, 0.06, 'Lantern', 'It hangs from the vault and stands out sharply against the sky.'),
    sp(0.325, 0.708, 0.11, 'White house', 'The sunlit facade is the focal point seen through the central arch.'),
], ['Art Institute of Chicago: Portico with a Lantern', 'https://www.artic.edu/artworks/5288'])
A('AIC19200', 'The Meeting of Gautier, Count of Antwerp, and his Daughter, Violante', "A richly dressed couple stops before an old man with a bowl who is surrounded by children.\nThe subject comes from Boccaccio's Decameron, in which an exiled count, reduced to begging, meets his long-lost daughter. Cades composes it as a lively frieze with flowing costumes and bright, clear colour. The church tower sets the scene outdoors.", [
    sp(0.295, 0.419, 0.1, 'The lady', 'Gowned in gold, the daughter looks across without yet knowing her father.'),
    sp(0.742, 0.438, 0.09, 'The beggar', 'Bearded and ragged, the count bends over his bowl among the children.'),
], ['Art Institute of Chicago: The Meeting of Gautier, Count of Antwerp, and his Daughter, Violante', 'https://www.artic.edu/artworks/19200'])
A('AIC68931', 'George Franklin Archer and the Archer Residence', 'A young rider raises his hat from a chestnut horse before an iron fence, with a fine house behind.\nHumphreys painted horses and properties for proud owners. The crisp outlines and even light record fence, barns and mansard roof as faithfully as the boy, so that the whole estate is on show.', [
    sp(0.446, 0.243, 0.07, 'Raised hat', 'The rider greets the viewer with a formal flourish from the saddle.'),
    sp(0.153, 0.365, 0.09, 'The house', "A tall mansard roof and windows declare the family's prosperity."),
], ['Art Institute of Chicago: George Franklin Archer and the Archer Residence', 'https://www.artic.edu/artworks/68931'])
A('AIC81519', 'Young Woman', 'A young woman in a striped headscarf leans on folded arms at an opening and looks down to one side.\nThis is an early work by Millet, painted before he turned to scenes of rural labour. Thick, creamy paint and rosy flesh show a debt to the French art of the previous century.', [
    sp(0.386, 0.394, 0.09, 'Lowered glance', 'Her sidelong look and faint smile suggest she is watching something below.'),
    sp(0.549, 0.85, 0.09, 'Folded arms', 'The crossed hands rest along the sill, bringing her close to us.'),
], ['Art Institute of Chicago: Young Woman', 'https://www.artic.edu/artworks/81519'])
A('AIC75409', 'Portrait of a Man', 'A gentleman in a green coat leans on an urn, hat in hand, while a dog sits looking up.\nDevis specialised in small full-length portraits in neat settings. The relaxed crossed legs were a fashionable sign of ease, and the broad river landscape hints at land and leisure. The sky takes up half the canvas.', [
    sp(0.4, 0.292, 0.07, 'The gentleman', 'A poised face and fine coat present him as a man of polite manners.'),
    sp(0.812, 0.751, 0.08, 'Attentive dog', 'The spaniel waits patiently at the right and gazes up at its master.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/75409'])
A('AIC27148', 'Mrs. William Carmichael', 'A woman in a blue satin dress with lace cuffs holds a small rose before her.\nHesselius worked in Maryland and followed the English fashions that colonial families admired. The smooth oval face, gleaming silk and salmon-coloured drapery present an image of refinement against a plain dark ground. Lace softens the low neckline.', [
    sp(0.484, 0.23, 0.09, 'Oval face', 'Dark eyes and a slight smile are modelled smoothly beneath pinned hair.'),
    sp(0.549, 0.595, 0.07, 'The rose', 'She holds the blossom delicately, a gesture associated with grace and youth.'),
], ['Art Institute of Chicago: Mrs. William Carmichael', 'https://www.artic.edu/artworks/27148'])
A('AIC15721', 'Landscape with Fisherman and Washerwoman', "A stream winds past cottages and tall trees, with a man fishing at one side and a woman at work on the other.\nRathbone's gentle view shows rural England as peaceful and well ordered. A broad pale sky fills much of the picture and bathes roofs, fences and meadow in soft light.", [
    sp(0.193, 0.869, 0.07, 'Fisherman', 'A dark figure with a rod stands quietly at the edge of the water.'),
    sp(0.875, 0.855, 0.07, 'Washerwoman', 'Bending at the bank, she adds a note of daily labour to the calm scene.'),
], ['Art Institute of Chicago: Landscape with Fisherman and Washerwoman', 'https://www.artic.edu/artworks/15721'])
A('AIC58698', 'Portrait of a Woman with a Prayer Book', 'A woman in black with a white winged cap holds a small book, her eyes turned aside.\nBartholomaeus Bruyn the younger followed his father as a leading portrait painter in Cologne. The crisp linen, rings and gold chain stand out against the black, while the lowered gaze suggests modest piety.', [
    sp(0.508, 0.292, 0.09, 'White cap', 'Stiff folds of fine linen frame the pale face with geometric precision.'),
    sp(0.378, 0.814, 0.08, 'Book and rings', 'Her ringed fingers clasp a prayer book close to her body.'),
], ['Art Institute of Chicago: Portrait of a Woman with a Prayer Book', 'https://www.artic.edu/artworks/58698'])
A('AIC80463', 'Portrait of a Young Woman', 'A young woman with auburn hair sits in a dark silk dress with a bright blue bow.\nHenri Regnault painted this while still very young, only a few years before his death in the Franco-Prussian War. The fine finish and warm brown ground give the sitter a calm, self-possessed dignity.', [
    sp(0.532, 0.292, 0.08, 'Steady look', 'Turned slightly aside, she meets the viewer with quiet composure.'),
    sp(0.506, 0.543, 0.06, 'Blue ribbon', 'The vivid bow is the single bright accent on the sombre dress.'),
], ['Art Institute of Chicago: Portrait of a Young Woman', 'https://www.artic.edu/artworks/80463'])
A('AIC28853', 'River Boat', 'A black steam tug ploughs across choppy grey water under a windy sky, trailing smoke.\nDaubigny knew the rivers well from painting aboard his studio boat. The thick, rapid strokes seize the movement of waves and smoke, and treat a modern working vessel as a worthy subject. A second boat smokes in the distance.', [
    sp(0.539, 0.448, 0.11, 'Steam tug', 'The dark hull and funnel rise solidly from the broken water.'),
    sp(0.386, 0.134, 0.08, 'Smoke', 'A ragged black plume streams away with the wind across the pale clouds.'),
], ['Art Institute of Chicago: River Boat', 'https://www.artic.edu/artworks/28853'])
A('AIC56862', 'Purple Plums', 'A heap of plums lies on mossy ground, their purple skins dusted with a pale bloom.\nReam, an American painter of fruit, often placed his subjects outdoors rather than on a table. A shaft of yellow-green light from behind makes the rounded forms glow against the deep shade. The mood is hushed and rich.', [
    sp(0.366, 0.576, 0.09, 'Plums', 'Soft highlights and powdery bloom make each fruit seem ready to be picked.'),
    sp(0.712, 0.432, 0.1, 'Patch of light', 'A warm glow on the moss silhouettes the fruit at the back of the pile.'),
], ['Art Institute of Chicago: Purple Plums', 'https://www.artic.edu/artworks/56862'])
A('AIC24315', 'Portrait of a Gentleman', 'An old man with a long beard stands in dark clothes, holding a folded paper and gesturing with one hand.\nPalma Giovane was a leading painter in Venice after the deaths of Titian and Tintoretto. Free brushwork and strong light on face and hands give the sitter an eloquent presence.', [
    sp(0.538, 0.187, 0.09, 'Weathered face', 'Lined features and a full beard are painted with frank observation.'),
    sp(0.269, 0.877, 0.09, 'Speaking hands', 'The open hand and letter suggest a man in the middle of explaining something.'),
], ['Art Institute of Chicago: Portrait of a Gentleman', 'https://www.artic.edu/artworks/24315'])
A('AIC65170', 'Afterglow', 'A tall dark tree stands against a smouldering sky, with low roofs and a trace of smoke beyond.\nInness painted this near the end of his life. Warm browns and golds merge earth and air, so that forms are felt more than seen in the last light after sunset. The village below is barely visible.', [
    sp(0.377, 0.209, 0.12, 'Great tree', 'Its broad crown is silhouetted against the brightest part of the sky.'),
    sp(0.665, 0.271, 0.08, 'Afterglow', 'A thin band of yellow breaks through the heavy cloud behind the branches.'),
], ['Art Institute of Chicago: Afterglow', 'https://www.artic.edu/artworks/65170'])
A('AIC78506', 'John Nicholson', 'A man in a dark coat sits at a table with a quill in one hand and a ledger open before him.\nPeale painted many leading figures of the new American republic. Nicholson was a financier and public official, and the account book and shelves of papers present him as a man of business.', [
    sp(0.553, 0.323, 0.08, 'Alert face', 'Fresh colour and a slight smile give him a confident, engaging air.'),
    sp(0.738, 0.922, 0.1, 'Ledger and quill', 'The open pages and pen point to a life spent with accounts.'),
], ['Art Institute of Chicago: John Nicholson', 'https://www.artic.edu/artworks/78506'])
A('AIC119985', 'Dr. Jonathan Potts', 'A man in an olive coat turns his head sharply to look over his shoulder.\nBenbridge, born in Philadelphia, trained in Italy before returning to America. The sitter was a physician who later served the army during the Revolution. Strong side light and a lively pose set this apart from stiffer portraits.', [
    sp(0.552, 0.313, 0.09, 'Over the shoulder', 'The sidelong glance creates a sense of sudden, direct contact.'),
    sp(0.441, 0.772, 0.11, 'Olive coat', 'The broad, plain shape of the coat lets the lit face stand out.'),
], ['Art Institute of Chicago: Dr. Jonathan Potts', 'https://www.artic.edu/artworks/119985'])
A('AIC80579', 'Manuel Godoy', 'A man in a splendid uniform with stars, sash and red cuffs stands beside a table.\nGodoy rose from the royal guard to become the chief minister of Spain and a favourite of the court. Esteve, who often worked with Goya, records every medal with glittering exactness. His pose is proud and formal.', [
    sp(0.588, 0.219, 0.08, 'The face', 'A youthful, assured expression looks out above the high red collar.'),
    sp(0.665, 0.511, 0.09, 'Decorations', 'Stars and orders crowd the chest and advertise his honours.'),
], ['Art Institute of Chicago: Manuel Godoy', 'https://www.artic.edu/artworks/80579'])
A('AIC11025', 'Captain John Garish', 'A stout man in a long grey wig, brown coat and white neckband looks out from a painted oval.\nSmibert, born in Edinburgh and trained in London, brought a professional portrait style to Boston. Solid modelling and frank observation give the captain a weighty, authoritative presence. The dark surround adds gravity.', [
    sp(0.463, 0.209, 0.09, 'Frank face', 'Heavy features are set down honestly, without flattery, in a warm light.'),
    sp(0.338, 0.73, 0.09, 'Neckband', 'A long strip of white linen leads the eye down the velvet coat.'),
], ['Art Institute of Chicago: Captain John Garish', 'https://www.artic.edu/artworks/11025'])
A('AIC6835', 'Joseph Gerrish', 'A man in a brown coat emerges from a dark background, turning a searching look on the viewer.\nCopley was the finest portrait painter in colonial America. With very limited colour he concentrates all the light on the face, whose firm modelling makes the sitter seem strikingly present. The mood is sober and very direct.', [
    sp(0.478, 0.344, 0.09, 'Lit face', 'Strong light picks out the brow, nose and watchful eyes.'),
    sp(0.491, 0.522, 0.07, 'White neckcloth', 'A small bright shape separates the head from the dark coat below.'),
], ['Art Institute of Chicago: Joseph Gerrish', 'https://www.artic.edu/artworks/6835'])
A('AIC24681', 'The Diligence', 'A cart piled with people, bedding and furniture struggles along a muddy road as a storm breaks.\nCharlet was famous for prints of soldiers and common people. He plays on the title, which names a fast public coach, by showing this slow, overloaded family wagon lurching past a wayside cross.', [
    sp(0.224, 0.445, 0.12, 'The load', 'Passengers and household goods are heaped high on the creaking cart.'),
    sp(0.763, 0.305, 0.07, 'Wayside cross', 'The stone cross stands against a sky split by lightning.'),
], ['Art Institute of Chicago: The Diligence', 'https://www.artic.edu/artworks/24681'])
A('AIC104082', 'Fish', 'Several freshly caught fish lie on a dark bank, their scales catching the light.\nShepard Alonzo Mount, brother of the genre painter William Sidney Mount, painted portraits and still life on Long Island. The deep background makes the silver and gold bodies seem almost to shine. The arrangement looks casual and freshly observed.', [
    sp(0.569, 0.6, 0.1, 'Golden scales', 'Small touches of bright paint convey the wet gleam along the side.'),
    sp(0.814, 0.347, 0.07, 'Upper fish', 'Its open mouth and round eye are observed with close attention.'),
], ['Art Institute of Chicago: Fish', 'https://www.artic.edu/artworks/104082'])
A('AIC65848', 'Italian Landscape', 'A rocky gorge opens onto a distant town, a blue bay and a mountain under a clear sky.\nReinhold, a German painter, worked in Italy among other northern artists who studied nature on the spot. Sharp detail in stone and foliage gives way to a serene, luminous distance. Trees cling to the steep sides.', [
    sp(0.445, 0.419, 0.09, 'Distant town', "Tiny buildings by the water mark the goal of the eye's journey."),
    sp(0.361, 0.814, 0.12, 'Rocks', 'Broken boulders are drawn with the precision of a study from nature.'),
], ['Art Institute of Chicago: Italian Landscape', 'https://www.artic.edu/artworks/65848'])
A('AIC61158', 'Woman with a Green Book (Louisa Gallond Cook)', 'A woman in a lace cap and wide collar sits before a red curtain with a green book in her hand.\nField was a self-reliant New England painter who worked quickly for local families. Flat bright patterns, a tidy landscape and a direct gaze give the portrait its lively charm.', [
    sp(0.503, 0.219, 0.08, 'Direct gaze', 'Smooth features and dark eyes look straight out from the frilled cap.'),
    sp(0.667, 0.918, 0.06, 'Green book', 'The small volume suggests literacy and perhaps devotion. It is held upright.'),
], ['Art Institute of Chicago: Woman with a Green Book (Louisa Gallond Cook)', 'https://www.artic.edu/artworks/61158'])
A('AIC49068', 'Lady Playing with a Dog', 'An elegant woman in pale satin lifts her apron to tease a small dog, while a child and nurse look on.\nVan der Neer painted refined domestic scenes with exceptional finish. The shimmering fabric, checked floor and shadowed furnishings display both his skill and the comfort of the household. The scene is lively and intimate.', [
    sp(0.389, 0.23, 0.08, 'The lady', 'She raises one hand as she plays, turning gracefully in the light.'),
    sp(0.711, 0.897, 0.08, 'Little dog', 'The spaniel jumps about on the tiled floor, delighted by the game.'),
], ['Art Institute of Chicago: Lady Playing with a Dog', 'https://www.artic.edu/artworks/49068'])
A('AIC60867', 'General Juan Prim', 'A general reins in a black horse, with banners and a surging crowd behind him.\nRegnault painted the Spanish leader soon after the revolution of 1868. Instead of a formal pose, he shows the rider bareheaded amid turmoil, the powerful horse and broad brushwork charged with energy. Red flags stream behind him.', [
    sp(0.515, 0.136, 0.07, 'The general', 'His pale, bearded face stands out against the stormy sky.'),
    sp(0.197, 0.417, 0.09, 'Black horse', 'The bowed head and tossing mane show the strain of the rein.'),
], ['Art Institute of Chicago: General Juan Prim', 'https://www.artic.edu/artworks/60867'])
A('AIC4770', 'Wooded Landscape with Cottage and Horseman', 'A red-roofed cottage nestles among great trees beneath towering clouds, and a rider passes on the sandy road.\nHobbema, a pupil of Jacob van Ruisdael, loved wooded country of this kind. Patches of sunlight lead the eye through dense foliage into airy distance. Small figures on the path give the landscape a lived-in, everyday air.', [
    sp(0.539, 0.707, 0.06, 'Cottage', 'Its warm roof glows amid the dark greens of the surrounding trees.'),
    sp(0.631, 0.838, 0.05, 'Horseman', 'A touch of red marks the rider making his way along the track.'),
], ['Art Institute of Chicago: Wooded Landscape with Cottage and Horseman', 'https://www.artic.edu/artworks/4770'])
A('AIC16512', 'Ravine Near Biskra', 'Riders water their horses in a rocky stream at the bottom of a valley under a sunset sky.\nHuguet travelled in Algeria and made its landscape and people his chief subject. Small notes of red and white mark the figures, while the glowing clouds colour the winding water. The hills close in on both sides.', [
    sp(0.549, 0.761, 0.08, 'Horses drinking', 'The animals stand in the shallows while their riders wait.'),
    sp(0.61, 0.2, 0.15, 'Evening sky', 'Pink and blue clouds spread above the cleft between the hills.'),
], ['Art Institute of Chicago: Ravine Near Biskra', 'https://www.artic.edu/artworks/16512'])
A('AIC105100', 'Samuel Fisher Bradford', 'A young man with cropped dark hair and rosy cheeks is set before a misty landscape of mountains.\nRembrandt Peale, son of Charles Willson Peale, painted many Philadelphians. Bradford was a printer and publisher. The crisp white neckcloth and dramatic backdrop give the portrait a romantic mood. He looks straight at the viewer.', [
    sp(0.504, 0.386, 0.09, 'Ruddy face', 'Bright colour in the cheeks contrasts with the dim scenery behind.'),
    sp(0.492, 0.626, 0.09, 'Neckcloth', 'Folds of white linen break the solid black of the coat.'),
], ['Art Institute of Chicago: Samuel Fisher Bradford', 'https://www.artic.edu/artworks/105100'])
A('AIC25964', 'Harriet White', 'A girl in a white dress with a black bodice stands in a landscape, holding sprigs of flowers.\nWaldo was a successful portrait painter in New York. The full-length format, ringlets and carefully painted plants present the child formally, against a soft evening sky that fades behind the trees. Her direct smile is engaging.', [
    sp(0.481, 0.188, 0.07, 'Ringlets', 'Long curls and pink bows frame a smiling, rounded face.'),
    sp(0.801, 0.344, 0.06, 'Flowers', 'She holds out a small bunch of blossoms gathered from the garden.'),
], ['Art Institute of Chicago: Harriet White', 'https://www.artic.edu/artworks/25964'])
A('AIC111639', 'Portrait of a Lady', 'A woman in a red and black striped dress holds a white handkerchief, set against a green ground.\nMichele Tosini ran a busy workshop in Florence. The porcelain smoothness of the skin and the elongated, posed hand show the refined manner favoured there in the middle of the sixteenth century.', [
    sp(0.378, 0.292, 0.09, 'Smooth features', 'An even, polished finish gives the face the calm of sculpture.'),
    sp(0.338, 0.824, 0.09, 'Hand and handkerchief', 'Long fingers and a ring are displayed against the striped bodice.'),
], ['Art Institute of Chicago: Portrait of a Lady', 'https://www.artic.edu/artworks/111639'])
A('AIC121403', 'The Grey Bodice', 'A young woman in a striped blouse with full sleeves turns in her chair to face us.\nWeir was one of the American painters who took up Impressionism, though this portrait also shows his academic training. Quick strokes on the fabric contrast with the careful modelling of the face. Her hands rest at ease.', [
    sp(0.533, 0.23, 0.08, 'Thoughtful face', 'Pale eyes and a slight tilt of the head suggest a reflective mood.'),
    sp(0.482, 0.522, 0.11, 'Striped bodice', 'Lively lines of grey and white follow the folds of the sleeves.'),
], ['Art Institute of Chicago: The Grey Bodice', 'https://www.artic.edu/artworks/121403'])
A('AIC46321', 'On the Seine', 'A wide, quiet river reflects a white village, with slender bare trees rising at one side.\nHomer Dodge Martin spent several years in France, and his work grew looser and more atmospheric. Cool greys and greens capture the stillness of an overcast day beside the water. Grass lines the near shore.', [
    sp(0.732, 0.368, 0.1, 'Tall trees', 'Their thin trunks reach high above the flat horizon. They bend slightly.'),
    sp(0.126, 0.663, 0.05, 'Sailing boat', 'A single sail breaks the calm surface near the far bank.'),
], ['Art Institute of Chicago: On the Seine', 'https://www.artic.edu/artworks/46321'])
A('AIC30365', 'Portrait of a Grand Master of the Knights of Malta', "An old man with long hair, a tall black cap and the white cross of his order stares out from the shadows.\nPreti, a follower of Caravaggio's dramatic lighting, spent his last decades on Malta working for the Knights. The strong contrast gives the sitter a stern authority. No ornament distracts from him.", [
    sp(0.461, 0.428, 0.08, 'Stern face', 'Harsh light models the eyes, nose and pointed white beard.'),
    sp(0.395, 0.803, 0.09, 'The cross', 'The white emblem on his breast marks his membership of the order.'),
], ['Art Institute of Chicago: Portrait of a Grand Master of the Knights of Malta', 'https://www.artic.edu/artworks/30365'])
A('AIC152850', 'The Imperial Palace on the Palatine, Rome', 'Ruined walls crowned with greenery rise above bare, sunlit earthworks under a clear blue sky.\nPaul Flandrin, a pupil of Ingres, studied in Italy, where he painted landscapes out of doors. He simplifies the remains of the ancient palace into firm blocks of light and shadow. The scene is silent and very clear.', [
    sp(0.386, 0.372, 0.11, 'Ruins', 'Weathered masonry and arches stand beneath a fringe of dark trees.'),
    sp(0.325, 0.731, 0.11, 'Sunlit ground', 'Broad bands of ochre and shadow describe the excavated slopes.'),
], ['Art Institute of Chicago: The Imperial Palace on the Palatine, Rome', 'https://www.artic.edu/artworks/152850'])
A('AIC70134', 'Mrs. Freeman Flower', 'A woman in gleaming silver satin and pink drapery poses before trees and a cloudy sky.\nHighmore was a London portrait painter who also illustrated popular novels. The flowers in her hair and the delicate gesture of the hand add charm, while the silk is rendered with evident relish. She appears poised and very elegant.', [
    sp(0.525, 0.219, 0.08, 'Flowers in her hair', 'Small blossoms crown the dark curls above a composed face.'),
    sp(0.363, 0.751, 0.12, 'Silver satin', 'Cool highlights and deep folds make the fabric seem to shimmer.'),
], ['Art Institute of Chicago: Mrs. Freeman Flower', 'https://www.artic.edu/artworks/70134'])
A('AIC39496', 'At the Railway Station', 'A woman sits alone on a red bench, her head bowed on her hand and a small dog in her lap.\nStevens was celebrated for modern Parisian women caught in private moments. The bag and travel poster tell us where she is, but the cause of her distress is left to guesswork.', [
    sp(0.574, 0.319, 0.08, 'Bowed head', 'Shading her eyes, she seems overcome or deep in worry.'),
    sp(0.144, 0.177, 0.09, 'Poster', 'The printed notice for Granville sets the scene in a station.'),
], ['Art Institute of Chicago: At the Railway Station', 'https://www.artic.edu/artworks/39496'])
A('AIC47590', 'Mrs. Allan Maconochie', 'A woman in a tall ribboned hat, powdered curls and a cream scarf looks to one side.\nNorthcote was a pupil of Reynolds and settled in London as a portrait painter. The great hat and soft fichu reflect the fashion of the late 1780s, set off within a painted oval.', [
    sp(0.453, 0.125, 0.1, 'Ribboned hat', 'A crown of striped bows towers above the frizzed hair.'),
    sp(0.491, 0.73, 0.1, 'Fichu', 'The gauzy cream scarf brightens the dark silk of her dress.'),
], ['Art Institute of Chicago: Mrs. Allan Maconochie', 'https://www.artic.edu/artworks/47590'])
A('AIC22475', 'Portrait of the Architect Giuseppe Valadier', 'A young man in a blue coat rests his clasped hands on the back of a chair and looks straight ahead.\nValadier became one of the chief architects of Rome. Labruzzi lights him sharply against darkness, and the fine compasses between his fingers allude to his profession. The blue coat glows.', [
    sp(0.475, 0.25, 0.09, 'Intent eyes', 'A frank, concentrated look holds the viewer from beneath tousled hair.'),
    sp(0.809, 0.553, 0.08, 'Hands and compasses', 'The linked fingers hold a drafting instrument, the sign of his art.'),
], ['Art Institute of Chicago: Portrait of the Architect Giuseppe Valadier', 'https://www.artic.edu/artworks/22475'])
A('AIC59809', 'Robert Brown of Newhall', 'A young man with powdered hair folds his arms, papers in hand, and looks away to one side.\nRaeburn was the leading portraitist in Edinburgh. Bold, fluent brushwork and a strong fall of light against a warm ground give the sitter an air of thought and independence. The pale ground sets off his dark coat.', [
    sp(0.534, 0.292, 0.09, 'Profile look', 'His averted gaze suggests a mind occupied with something beyond the room.'),
    sp(0.356, 0.751, 0.09, 'Folded arms', 'The crossed arms and papers make a compact, confident pose.'),
], ['Art Institute of Chicago: Robert Brown of Newhall', 'https://www.artic.edu/artworks/59809'])
A('AIC7489', 'Portrait of Monsieur Rouland', 'A bearded man in dark clothes sits in three-quarter view, barely separated from the rich brown ground.\nMonticelli, a painter from Marseille, built up his surfaces with thick, broken paint. Face and hand flicker out of the shadow, a manner that Vincent van Gogh greatly admired. The mood is grave and inward.', [
    sp(0.499, 0.344, 0.09, 'Textured face', 'Dabs of warm colour model the features almost like relief.'),
    sp(0.78, 0.814, 0.07, 'The hand', 'A few heavy strokes catch the light on the fingers.'),
], ['Art Institute of Chicago: Portrait of Monsieur Rouland', 'https://www.artic.edu/artworks/7489'])
A('AIC109693', 'The Banks of the River Durance at Saint Paul', 'A turquoise river, a wide gravel bank and a flat-topped hill lie under a vast pale sky.\nGuigou painted his native Provence with clear, strong light. The long format suits the open valley, where a few tiny figures make the distances feel immense and the summer air dry and bright.', [
    sp(0.132, 0.435, 0.07, 'The hill', 'A rocky height rises at the left above the level plain.'),
    sp(0.386, 0.605, 0.04, 'Figure', 'A tiny walker on the sands gives the measure of the landscape.'),
], ['Art Institute of Chicago: The Banks of the River Durance at Saint Paul', 'https://www.artic.edu/artworks/109693'])

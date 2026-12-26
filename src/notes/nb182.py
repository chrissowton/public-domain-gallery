# Batch 182: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC243872', 'A Boy Blowing on a Firebrand', "A boy in a plumed cap purses his lips and blows on a glowing brand, lighting his own face.\nHonthorst studied in Rome, where he absorbed Caravaggio's strong contrasts, and became famous for night scenes. The single hidden flame makes cheeks, eyes and red sleeve flare out of the surrounding darkness.", [
    sp(0.224, 0.553, 0.09, 'Glowing brand', 'His breath brightens the ember, the only source of light in the whole picture.'),
    sp(0.335, 0.397, 0.08, 'Lit face', 'Warm reflections pick out the nose, brow and wide eyes turned toward the viewer.'),
], ['Art Institute of Chicago: A Boy Blowing on a Firebrand', 'https://www.artic.edu/artworks/243872'])
A('AIC258490', 'A Vanitas Still Life with a Flag, Candlestick, Musical Instruments, Books, Writing Paraphernalia, Globes, and Hourglass', 'Open books, globes, a violin, a candlestick and an hourglass crowd a table beneath a striped flag.\nCollier painted many such reminders that life passes. Learning, music and worldly power are all shown in loving detail, while the spent candle and running sand warn that none of them lasts. The effect is rich and solemn.', [
    sp(0.895, 0.378, 0.06, 'Hourglass', 'The running sand is a traditional sign that time is steadily slipping away.'),
    sp(0.116, 0.485, 0.08, 'Candlestick', 'A short candle stands unlit beside the violin, hinting that light soon goes out.'),
], ['Art Institute of Chicago: A Vanitas Still Life with a Flag, Candlestick, Musical Instruments, Books, Writing Paraphernalia, Globes, and Hourglass', 'https://www.artic.edu/artworks/258490'])
A('AIC55710', 'Mrs. Reuben Allerton (Lois Atherton)', 'An elderly woman in a black dress and white frilled cap sits holding a religious newspaper.\nAmmi Phillips travelled through New York and New England painting local families. The plain grey wall and crisp outlines concentrate attention on her firm features, her spectacles and the printed sheet. Her hands are carefully drawn.', [
    sp(0.458, 0.146, 0.08, 'Spectacles', 'Pushed up onto the frilled cap, they suggest she has just stopped reading.'),
    sp(0.814, 0.824, 0.1, 'Newspaper', 'The lettering of its title is carefully painted and faces outward for reading.'),
], ['Art Institute of Chicago: Mrs. Reuben Allerton (Lois Atherton)', 'https://www.artic.edu/artworks/55710'])
A('AIC64686', 'Miss Schaum', 'A girl in a high-waisted grey dress stands in strict profile within a painted oval.\nEichholtz began as a tinsmith in Lancaster, Pennsylvania, before turning to portraits. This small likeness belongs to a set of one family, each seen from the side, in a manner related to fashionable silhouettes. The pale dress suits the season of youth.', [
    sp(0.390, 0.404, 0.09, 'Profile', 'The clean side view records her features with simple and direct clarity.'),
    sp(0.509, 0.556, 0.07, 'Beads', 'A string of small beads and a hoop earring are her only ornaments.'),
], ['Art Institute of Chicago: Miss Schaum', 'https://www.artic.edu/artworks/64686'])
A('AIC61156', 'Master Schaum', 'A small boy in a dark suit with a wide lace collar stands in profile holding a little hammer.\nEichholtz painted him as one of a family group of matching ovals. The serious face and the toy tool give a charming glimpse of childhood in early nineteenth-century Pennsylvania. He seems intent and very still.', [
    sp(0.226, 0.683, 0.07, 'Little hammer', 'He grips the tool firmly, a plaything that may hint at a future trade.'),
    sp(0.534, 0.538, 0.09, 'Lace collar', 'The broad white frill brightens the dark suit and frames his round face.'),
], ['Art Institute of Chicago: Master Schaum', 'https://www.artic.edu/artworks/61156'])
A('AIC61148', 'Mr. Benjamin Schaum', 'A grey-haired man in a black coat and white cravat is shown in profile inside an oval.\nThis is the father in a set of small family likenesses by Eichholtz. The plain brown ground and sharp outline let the ruddy, thoughtful face stand out with unusual frankness. The effect is calm and direct.', [
    sp(0.525, 0.416, 0.09, 'Profile head', 'The receding hair, long nose and steady eye are recorded without flattery.'),
    sp(0.525, 0.594, 0.07, 'White cravat', 'A knot of bright linen separates the face from the dark coat.'),
], ['Art Institute of Chicago: Mr. Benjamin Schaum', 'https://www.artic.edu/artworks/61148'])
A('AIC61151', 'Mrs. Benjamin Schaum (Anna Maria Heckensweiler)', 'A woman in a sheer white cap and kerchief stands in profile against a warm brown ground.\nShe is the companion to the portrait of her husband. Eichholtz takes care over the gauzy linen, whose pale folds contrast with the sober dress and give the small picture its delicacy. The mood is quiet and composed.', [
    sp(0.472, 0.199, 0.09, 'Sheer cap', 'Thin fabric and ribbon are painted so the hair shows faintly through.'),
    sp(0.472, 0.519, 0.09, 'Kerchief', 'A broad white scarf crosses her shoulders above the high waistline.'),
], ['Art Institute of Chicago: Mrs. Benjamin Schaum (Anna Maria Heckensweiler)', 'https://www.artic.edu/artworks/61151'])
A('AIC262794', 'Looking upon the River', 'Tall trees frame a bright opening onto a calm river with blue hills beyond and a small sail.\nJulie Hart Beers belonged to a family of landscape painters and worked in the tradition of the Hudson River School. The shaded woodland in front makes the distant water seem especially luminous.', [
    sp(0.577, 0.672, 0.05, 'Sailing boat', 'A tiny sail on the water gives scale to the wide view.'),
    sp(0.209, 0.417, 0.11, 'Tree trunks', 'Vines climb the rough bark and form a dark frame on the left.'),
], ['Art Institute of Chicago: Looking upon the River', 'https://www.artic.edu/artworks/262794'])
A('AIC250762', 'Melancholia', 'A woman kneels at a table with her head resting on one hand and the other on a skull.\nFetti gathers around her a globe, books, a dog and tools of art. The figure embodies deep reflection on the limits of learning and the certainty of death. The light falls gently on her.', [
    sp(0.837, 0.407, 0.07, 'Skull', 'She cradles it as the centre of her long and sorrowful meditation.'),
    sp(0.801, 0.757, 0.09, 'Dog', 'The thin hound waits quietly among the books and scattered instruments.'),
], ['Art Institute of Chicago: Melancholia', 'https://www.artic.edu/artworks/250762'])
A('AIC120103', 'Man with a Pen', 'A young man in a black coat leans on a painted chair and holds a pen, framed by green curtains.\nHolman was a travelling painter from New England. Glossy curls, bright tassels and a decorated chair show his love of pattern, and make a lively setting for the steady gaze.', [
    sp(0.465, 0.417, 0.09, 'Alert face', 'Clear eyes and carefully swept curls give the sitter a vivid presence.'),
    sp(0.199, 0.73, 0.09, 'Pen in hand', 'The quill suggests business, correspondence or education. It is angled towards the viewer.'),
], ['Art Institute of Chicago: Man with a Pen', 'https://www.artic.edu/artworks/120103'])
A('AIC120102', 'Woman with a Book', 'A woman in a lace collar and blue-ribboned cap holds a small red book beneath green drapery.\nThis makes a natural pair with the man with a pen. Holman delights in the openwork of the lace, the curls and the fringed curtains, painting each with patient exactness. She holds the pose with calm assurance.', [
    sp(0.383, 0.689, 0.13, 'Lace collar', 'Layer upon layer of white openwork spreads across the dark dress.'),
    sp(0.847, 0.877, 0.07, 'Red book', 'Its bright cover and marked page give a note of warm colour.'),
], ['Art Institute of Chicago: Woman with a Book', 'https://www.artic.edu/artworks/120102'])
A('AIC16394', 'Portrait of a Gentleman', 'A man in a gold brocade gown and lace cravat rests one arm on a table holding papers and a sword.\nNetscher specialised in small, highly finished portraits of prosperous Dutch patrons. The gleaming fabrics, the statue and the garden beyond present the sitter as rich and cultivated. His manner is relaxed and proud.', [
    sp(0.395, 0.417, 0.1, 'Brocade gown', 'Gold patterns catch the light across the loose and costly robe.'),
    sp(0.879, 0.48, 0.07, 'Statue', 'A pale stone figure in the garden hints at learning and good taste.'),
], ['Art Institute of Chicago: Portrait of a Gentleman', 'https://www.artic.edu/artworks/16394'])
A('AIC181339', 'William W. Welch', 'A white-haired man in a black coat looks out from a dark ground, his name lettered beside him.\nSheldon Peck was a self-taught painter who moved west from Vermont to Illinois. The strong outlines and unsparing features give the portrait great directness and force. The dark ground and dark coat merge, so that the white hair seems to glow.', [
    sp(0.519, 0.277, 0.1, 'Stern face', 'Knitted brows and a tight mouth are set down without any softening.'),
    sp(0.122, 0.344, 0.07, 'Inscription', "Gold script records the sitter's name and the year of his birth."),
], ['Art Institute of Chicago: William W. Welch', 'https://www.artic.edu/artworks/181339'])
A('AIC76166', 'Phebe Russell Swain Welch', "A woman in a frilled white cap and sheer kerchief faces forward against a plain dark ground.\nThis companion to her husband's portrait is lettered in the same gold script. Peck builds the figure from firm shapes and crisp edges, giving her a calm and serious dignity. Nothing distracts from her steady look.", [
    sp(0.478, 0.209, 0.09, 'Cap and face', 'A ring of fine ruffles surrounds her pale, watchful features.'),
    sp(0.478, 0.522, 0.1, 'Kerchief', 'The translucent shawl falls in a broad triangle over the black dress.'),
], ['Art Institute of Chicago: Phebe Russell Swain Welch', 'https://www.artic.edu/artworks/76166'])
A('AIC256797', "At the River's Bend (On the River II)", 'A girl with loose auburn hair and a pink dress sits before water full of green reflections.\nLilla Cabot Perry lived for long spells at Giverny, near Monet. The broken touches of colour in the river surround the sitter, whose direct gaze keeps her firmly in the foreground. The mood is thoughtful and still.', [
    sp(0.495, 0.207, 0.09, 'Direct gaze', 'Her serious eyes meet the viewer from under a cloud of reddish hair.'),
    sp(0.773, 0.151, 0.12, 'Reflections', 'Trees are mirrored in upright strokes of green and violet across the water.'),
], ["Art Institute of Chicago: At the River's Bend (On the River II)", 'https://www.artic.edu/artworks/256797'])
A('AIC274209', 'Esther Before Ahasuerus', 'Queen Esther kneels in a white train before the king, who stretches out his sceptre from the throne.\nThe biblical queen risks her life to plead for her people. Francken fills the court with rich costumes, pets and onlookers, so that the small panel rewards close looking. Colour and movement fill the hall.', [
    sp(0.363, 0.506, 0.06, 'Sceptre', 'The king extends the golden rod, a sign that she may approach.'),
    sp(0.395, 0.634, 0.08, 'Esther', 'Kneeling with open hands, she spreads her pale train across the carpet.'),
], ['Art Institute of Chicago: Esther Before Ahasuerus', 'https://www.artic.edu/artworks/274209'])
A('AIC264716', 'Bouquet of Flowers and Fruit with Blue Ribbon', 'A hanging bunch of flowers, grapes and wheat is tied with a blue ribbon against darkness.\nMaria van Oosterwijck was one of the most admired flower painters of her century, with patrons among European royalty. Each petal and grape emerges from the black ground with exquisite precision. The effect is rich and quiet.', [
    sp(0.413, 0.438, 0.09, 'White peony', 'The large pale bloom is the brightest point at the heart of the bouquet.'),
    sp(0.578, 0.117, 0.08, 'Blue ribbon', 'A glossy knot appears to hold the whole arrangement from above.'),
], ['Art Institute of Chicago: Bouquet of Flowers and Fruit with Blue Ribbon', 'https://www.artic.edu/artworks/264716'])
A('AIC259839', 'This Little Pig Went to Market', 'A mother in a green robe holds a baby on her knee and plays with its toes.\nLilly Martin Spencer became popular in New York for warm scenes of family life. The title recalls the old counting rhyme, and the rich fabrics show her skill with texture. The bed curtains frame the pair.', [
    sp(0.403, 0.383, 0.07, "Baby's face", 'The child looks out with bright eyes, delighted by the familiar game.'),
    sp(0.246, 0.812, 0.1, 'Lace cloth', 'An elaborate white covering spills down to the floor in careful detail.'),
], ['Art Institute of Chicago: This Little Pig Went to Market', 'https://www.artic.edu/artworks/259839'])
A('AIC256186', "Mr. Quick as Vellum in Addison's Drummer", "A man in a brown suit and powdered wig sits with clasped hands beside a small green table.\nDe Wilde made a speciality of actors in their roles. John Quick was a favourite comedian, shown here as a fussy steward from Joseph Addison's play, caught in a moment of anxious composure.", [
    sp(0.44, 0.25, 0.08, 'Comic expression', 'The raised brows and tight lips suggest a character deep in worry.'),
    sp(0.44, 0.449, 0.07, 'Clasped hands', 'His folded fingers add to the air of prim and nervous attention.'),
], ["Art Institute of Chicago: Mr. Quick as Vellum in Addison's Drummer", 'https://www.artic.edu/artworks/256186'])
A('AIC16659', 'Old Tower at Avignon', 'A square stone tower catches warm light above a river that reflects the town.\nSamuel Colman travelled widely and painted picturesque places in Europe and North Africa. Broad, soft strokes set glowing walls against a grey-blue sky and give the old buildings a sense of age. A small boat rests near the shore beneath it.', [
    sp(0.295, 0.337, 0.09, 'The tower', 'Lit from one side, it rises clearly above the low roofs.'),
    sp(0.407, 0.866, 0.12, 'River', 'The still surface returns the colours of the bank in soft bands.'),
], ['Art Institute of Chicago: Old Tower at Avignon', 'https://www.artic.edu/artworks/16659'])
A('AIC265263', 'Still Life with Grapes and Flowers', 'Pale grapes, purple plums and bright dahlias spill from a dark dish on a stone ledge.\nMélanie de Comoléra was a French painter of flowers and fruit who also worked in England. Smooth, exact handling makes each skin and petal gleam against the plain ground. The arrangement feels abundant yet calm, every item given room.', [
    sp(0.316, 0.626, 0.11, 'Grapes', 'Light passes through the fruit, so that each one seems full of juice.'),
    sp(0.382, 0.163, 0.07, 'Red dahlia', 'Its dark petals and yellow centre crown the left side of the group.'),
], ['Art Institute of Chicago: Still Life with Grapes and Flowers', 'https://www.artic.edu/artworks/265263'])
A('AIC257286', 'Breakfast Still Life', 'A table holds oysters, pewter plates, a toppled silver vessel and a tall glass on a white cloth.\nHeda was a master of restrained Dutch still life. A limited range of greys and golds, and remarkable reflections, turn the remains of a meal into a quiet study of light. The mood is calm and spare.', [
    sp(0.447, 0.347, 0.06, 'Green glass', 'The wine glass on its gilt stand is the tallest and brightest object.'),
    sp(0.285, 0.387, 0.07, 'Fallen vessel', 'The tipped silver ball mirrors its surroundings and hints at disorder.'),
], ['Art Institute of Chicago: Breakfast Still Life', 'https://www.artic.edu/artworks/257286'])
A('AIC57643', 'Man with a Tankard at a Window', 'A man in a tall hat leans from a window with a tankard and turns to look out.\nAdriaen van Ostade painted village life in Haarlem with warmth and humour. Vine leaves and worn stone frame the figure, who seems to have paused in his drinking to notice someone passing.', [
    sp(0.52, 0.511, 0.08, 'Sidelong look', 'His eyes slide toward the viewer from beneath the brim of the tall hat.'),
    sp(0.773, 0.678, 0.07, 'Tankard hand', 'He holds his drink close as he rests on the sill.'),
], ['Art Institute of Chicago: Man with a Tankard at a Window', 'https://www.artic.edu/artworks/57643'])
A('AIC146648', 'David Garrick as King Lear', "A man crowned with straw and wrapped in an ermine-trimmed red robe stares out with wild eyes.\nThe great actor David Garrick was famous for playing Lear. Westall painted this well after Garrick's death, evoking the mad king's distraction with loose brushwork and a deep black ground. The effect is theatrical and intense.", [
    sp(0.488, 0.386, 0.1, 'Haunted eyes', 'The fixed stare conveys a mind that has slipped from reason.'),
    sp(0.488, 0.219, 0.11, 'Straw crown', 'Stalks and wild flowers replace the royal crown the king has lost.'),
], ['Art Institute of Chicago: David Garrick as King Lear', 'https://www.artic.edu/artworks/146648'])
A('AIC16497', 'The Flight into Egypt', 'Mary rides a donkey holding the infant, while Joseph leads the way and an angel follows.\nDiepenbeeck, who worked in the circle of Rubens, painted this in shades of grey. Such monochrome studies often prepared prints, and the billowing clouds give movement to the hurried journey. The animals plod steadily onward.', [
    sp(0.326, 0.386, 0.09, 'Mother and child', 'Seated on the donkey, Mary bends protectively over the baby.'),
    sp(0.638, 0.647, 0.09, 'Joseph', 'He strides ahead with his staff, guiding the animals over rough ground.'),
], ['Art Institute of Chicago: The Flight into Egypt', 'https://www.artic.edu/artworks/16497'])
A('AIC238272', 'River Landscape with a View of Naarden', 'Fishermen work along a sandy bank beside a wide, still river, with a town and church across the water.\nSalomon van Ruysdael helped create the quiet Dutch river scene. A huge cloudy sky fills most of the panel, and cool greys and soft greens unite land, water and air. The mood is peaceful.', [
    sp(0.264, 0.481, 0.11, 'Leaning tree', 'Its pale foliage sweeps out from the bank and leads the eye across.'),
    sp(0.417, 0.714, 0.05, 'Church', 'The solid tower marks the town of Naarden on the far shore.'),
], ['Art Institute of Chicago: River Landscape with a View of Naarden', 'https://www.artic.edu/artworks/238272'])
A('AIC111728', 'The Dutch Whaling Fleet', 'Ships flying Dutch colours ride among ice floes while boats and men hunt in the Arctic sea.\nStorck was an Amsterdam marine painter. Whaling was an important and dangerous trade, and he shows it as a busy spectacle under a pink sky, with rigging drawn in fine detail. Distant icebergs rise behind.', [
    sp(0.651, 0.426, 0.11, 'Whaling ship', 'Tall masts and furled sails rise proudly above the frozen water.'),
    sp(0.153, 0.851, 0.06, 'Polar bear', 'Men confront the animal on the ice at the lower left.'),
], ['Art Institute of Chicago: The Dutch Whaling Fleet', 'https://www.artic.edu/artworks/111728'])
A('AIC49422', 'Portrait of a Man', 'A man with long dark hair, a moustache and full white sleeves lays one hand on his chest.\nBourdon was a versatile French painter who worked for the court of Sweden and in Paris. The sober black cloak and grey wall make the face and hands shine out. The effect is grave and refined.', [
    sp(0.466, 0.261, 0.09, 'Confident gaze', 'He regards the viewer steadily with a slight turn of the head.'),
    sp(0.491, 0.595, 0.08, 'Hand on chest', 'The graceful gesture suggests sincerity and cultivated manners. The fingers are long.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/49422'])
A('AIC214269', 'Pastoral Scene with a Shepherdess Milking a Goat', 'A woman in blue and yellow milks a goat beside sheep, a donkey and resting herdsmen.\nBerchem was among the Dutch painters who imagined the Italian countryside. Ruined masonry and a glowing evening sky lend the humble chores a golden, southern atmosphere. Every animal is observed with affection, from the dozing sheep to the patient donkey.', [
    sp(0.559, 0.757, 0.08, 'Milking', 'She bends over the bowl, her blue skirt the richest colour in the scene.'),
    sp(0.224, 0.43, 0.08, 'Herdsman', 'Leaning on his staff beside the donkey, he watches the flock.'),
], ['Art Institute of Chicago: Pastoral Scene with a Shepherdess Milking a Goat', 'https://www.artic.edu/artworks/214269'])
A('AIC66022', 'Portrait of a Man', 'A young man with flowing hair and a white cravat rests one hand on a ledge and the other on his hip.\nMijtens was a fashionable portraitist in The Hague. The loose satin drapery and full linen sleeves show the elegance favoured by his clients. A cloudy sunset sky opens behind him at the side.', [
    sp(0.506, 0.157, 0.09, 'Face', 'Fine features and a thin moustache are smoothly modelled against dark foliage.'),
    sp(0.221, 0.918, 0.07, 'Resting hand', 'The relaxed fingers on the stone convey ease and assurance.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/66022'])
A('AIC31176', 'Portrait of a Man', 'A man in a broad black hat turns to fix the viewer with raised brow and curled moustache.\nJan Baptist Weenix is best known for Italian harbour scenes and game pieces. Here he works with restraint, using greys and blacks so that the keen face becomes the whole event. The effect is immediate and vivid.', [
    sp(0.453, 0.323, 0.09, 'Sharp glance', 'The sidelong look is lively, as if he has just been addressed.'),
    sp(0.138, 0.897, 0.09, 'Gloves', 'A gloved hand holds a second glove at the lower edge.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/31176'])
A('AIC244013', 'Shipwreck near a Rocky Coast', 'A battered ship pitches in heavy grey seas while a small boat struggles away toward cliffs.\nBirch, born in England, became a leading marine painter in the United States. The cold, limited colour and rows of breaking crests convey the danger without any dramatic flourish. The sky is as restless as the water below.', [
    sp(0.417, 0.56, 0.08, 'Stricken ship', 'With torn rigging she leans into the waves near the rocks.'),
    sp(0.655, 0.709, 0.05, 'Open boat', 'Survivors crowd a tiny craft that rides low among the crests.'),
], ['Art Institute of Chicago: Shipwreck near a Rocky Coast', 'https://www.artic.edu/artworks/244013'])
A('AIC10281', 'Portrait of a Man', 'A bearded man in dark slashed clothes and a fur-lined cloak stands with a hand on a covered table.\nThe portrait is attributed to Antonis Mor, painter to the courts of the Netherlands and Spain. The restrained pose and sharp observation express rank without show. The dark green ground adds to the gravity.', [
    sp(0.412, 0.167, 0.09, 'Watchful face', 'A small ruff sets off the bearded head and level eyes.'),
    sp(0.91, 0.626, 0.07, 'Hand', 'Lit against the dark, it rests with quiet authority beside the sword hilt.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/10281'])
A('AIC55655', 'Portrait of a Lady', 'A woman in white satin edged with gold sits in a carved chair before a view of the sea.\nThe picture is attributed to Fasolo, who worked in the manner of Veronese. The sumptuous dress, pearls and dark hanging display the wealth of a family from the Venetian lands. The sea glints behind.', [
    sp(0.542, 0.146, 0.07, 'Pearls and face', 'Braided fair hair and pearls frame her composed expression. It catches the light.'),
    sp(0.411, 0.605, 0.14, 'Satin gown', 'Gleaming white fabric and gold braid dominate the lower canvas.'),
], ['Art Institute of Chicago: Portrait of a Lady', 'https://www.artic.edu/artworks/55655'])
A('AIC59960', 'Portrait of a Man', 'A man with a thick brown beard and a broad fur collar looks to one side.\nThe work is attributed to Martin Schaffner, a painter from Ulm in southern Germany. The close view, firm modelling and dark ground give the sitter a solid, earnest presence. His hand rests against the front of the coat.', [
    sp(0.503, 0.313, 0.11, 'Bearded face', 'Short hair and a dense beard are painted with patient attention.'),
    sp(0.344, 0.543, 0.11, 'Fur collar', 'Soft tawny fur spreads across the shoulders in broad patches.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/59960'])
A('AIC75988', 'Portrait of a Gentleman', 'A man with a long red beard and a spotted fur mantle rests his hand on a pile of books.\nMarescalchi worked in and around Feltre in northern Italy. The curtain, gold chain and heavy volumes present the sitter as a person of learning and consequence. His gaze is level and thoughtful.', [
    sp(0.504, 0.157, 0.08, 'Face and beard', 'The deep auburn beard falls over the chain upon his chest.'),
    sp(0.789, 0.772, 0.08, 'Books', 'His spread hand on the closed volumes signals scholarship. It suggests wide reading.'),
], ['Art Institute of Chicago: Portrait of a Gentleman', 'https://www.artic.edu/artworks/75988'])
A('AIC57829', 'Two Peasants Looking at a Mirror', 'A grinning man and a laughing woman in a white headcloth peer together into a small round mirror.\nThe picture follows Jan Massys, who often mocked human folly. The exaggerated faces poke fun at vanity and foolishness, while inviting the viewer to laugh along and perhaps reflect. The joke is shared and very human.', [
    sp(0.285, 0.639, 0.08, 'Mirror', 'The red-rimmed glass shows a small reflection that amuses them both.'),
    sp(0.549, 0.49, 0.09, 'Laughing woman', 'Her open mouth and creased eyes are pushed almost to caricature.'),
], ['Art Institute of Chicago: Two Peasants Looking at a Mirror', 'https://www.artic.edu/artworks/57829'])
A('AIC80548', 'Young Man in a Turban', 'A young man in a large striped turban gazes out from deep shadow.\nThe painting follows Rembrandt, who enjoyed dressing models in exotic costume to study light and texture. Thick paint builds up the folds of cloth, while the face emerges softly from the warm darkness. Gold threads glint in the dark robe.', [
    sp(0.483, 0.209, 0.12, 'Turban', 'Heavy strokes of cream and rose describe the wound fabric.'),
    sp(0.458, 0.501, 0.09, 'Eyes', 'Large dark eyes hold a calm and slightly wistful expression.'),
], ['Art Institute of Chicago: Young Man in a Turban', 'https://www.artic.edu/artworks/80548'])
A('AIC48776', 'Man in Armour', 'A young man with dark brows wears a leather coat and steel neck plate, one hand on his hip.\nAntonio Puga was a Spanish painter from Galicia who worked in Madrid. Muted browns, striped sleeves and a sword hilt make a sober yet jaunty image of a soldier. He seems proud of his dress.', [
    sp(0.498, 0.261, 0.08, 'Smiling face', 'A faint smile and level eyes give the sitter a self-assured air.'),
    sp(0.834, 0.897, 0.07, 'Sword hilt', 'The openwork guard of the weapon projects at the lower right.'),
], ['Art Institute of Chicago: Man in Armour', 'https://www.artic.edu/artworks/48776'])
A('AIC16417', 'The Flageolet Player', 'A young man plays a small pipe in a tavern while an old woman holds a sheet of music.\nTeniers was the most celebrated Flemish painter of peasant life. A man peeps in at the door, and the earthenware jug and plain table set a relaxed, homely scene. The mood is quiet and attentive.', [
    sp(0.555, 0.508, 0.08, 'The player', 'His fingers cover the holes of the pipe as he concentrates.'),
    sp(0.098, 0.581, 0.06, 'Jug', 'The glazed pot on the table catches a gleam of light.'),
], ['Art Institute of Chicago: The Flageolet Player', 'https://www.artic.edu/artworks/16417'])
A('AIC111614', 'Portrait of a Man', 'An elderly man in a black skullcap and white collar holds an eyeglass to his chin.\nThe portrait is attributed to Nicolaes Maes, a pupil of Rembrandt. Warm light on face and hand against a soft brown ground gives the sitter a thoughtful, searching presence. The mood is quiet, serious and very personal.', [
    sp(0.505, 0.313, 0.09, 'Thoughtful face', 'Lined skin and steady eyes are rendered with sympathy. They draw the viewer in.'),
    sp(0.548, 0.511, 0.07, 'Raised hand', 'He lifts the small glass as if pausing in mid thought.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/111614'])
A('AIC86782', 'Portrait of a Woman', 'An older woman in a black cap and broad white collar sits with folded hands.\nThis portrait, attributed to Nicolaes Maes, pairs sober dress with a flash of red at the cuff. The frontal pose and direct gaze express steadiness and plain Dutch respectability. Nothing in the plain background competes with her presence.', [
    sp(0.481, 0.313, 0.09, 'Face', 'Framed by the close cap, it is painted with unflinching care.'),
    sp(0.599, 0.887, 0.09, 'Folded hands', 'Her resting fingers and the red sleeve warm the dark costume.'),
], ['Art Institute of Chicago: Portrait of a Woman', 'https://www.artic.edu/artworks/86782'])
A('AIC35175', 'Travellers Halting at an Inn', 'Riders, horses, dogs and villagers gather outside a gabled inn under a cloudy sky.\nThe painting is in the style of Isaac van Ostade, who made such halts a favourite subject. A low, warm light picks out the white horse and the busy group by the door. Daily life fills the foreground.', [
    sp(0.569, 0.647, 0.06, 'White horse', 'It bends its head to feed, shining at the centre of the crowd.'),
    sp(0.681, 0.324, 0.07, 'Church tower', 'The steeple rises behind the trees and anchors the village.'),
], ['Art Institute of Chicago: Travellers Halting at an Inn', 'https://www.artic.edu/artworks/35175'])
A('AIC16410', 'The Housekeeper', 'A woman works at a tub in a crowded back room filled with pots, baskets and a strutting cockerel.\nSorgh painted kitchens and market scenes in Rotterdam. The jumble of earthenware and copper lets him show off the textures of everyday household things. The light falls softly from the left across the clutter and the floor.', [
    sp(0.539, 0.369, 0.08, 'The woman', 'She glances aside while her hands stay busy at the barrel.'),
    sp(0.112, 0.847, 0.07, 'Cockerel', 'The bird struts in from the left among the scattered vessels.'),
], ['Art Institute of Chicago: The Housekeeper', 'https://www.artic.edu/artworks/16410'])
A('AIC28167', 'Rebecca Welcomed by Abraham', 'A young woman in red and white is greeted before a house while camels kneel behind her.\nThe work is attributed to Barent Fabritius. It shows the end of a long journey in Genesis, when Rebecca arrives to marry Isaac and join the family of Abraham. The evening sky darkens behind the ruins.', [
    sp(0.539, 0.477, 0.08, 'Rebecca', 'Her bright dress makes her the focus of the meeting.'),
    sp(0.386, 0.389, 0.08, 'Camel', 'The animal that carried her turns its long neck above the baggage.'),
], ['Art Institute of Chicago: Rebecca Welcomed by Abraham', 'https://www.artic.edu/artworks/28167'])
A('AIC96190', 'Portrait of a Man', 'A man in a tall hat and black cloak holds his gloves and extends an open hand.\nMaes painted this in Dordrecht, early in his career, under the lingering influence of Rembrandt. Glowing light on face, collar and hands stands out from the deep shadow. The pose feels alert and natural.', [
    sp(0.428, 0.323, 0.08, 'Ruddy face', 'Fresh colour and a small moustache give the sitter vitality.'),
    sp(0.374, 0.877, 0.07, 'Open hand', 'The gesture reaches toward the viewer as if in conversation.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/96190'])
A('AIC111667', 'Festival in Piazza Navona', 'A lively crowd in wigs, cloaks and bright coats mills about a garlanded barrier.\nPanini recorded the great festivities of Rome. This quick oil study, probably made while planning a large view of a celebration, catches the gestures of spectators with rapid, confident touches. Dogs and children add to the sense of a holiday crowd.', [
    sp(0.244, 0.419, 0.11, 'Spectators on a stand', 'A group leans together on a raised platform at the left.'),
    sp(0.305, 0.698, 0.1, 'Golden gown', 'A sweep of yellow silk catches the eye among the darker coats.'),
], ['Art Institute of Chicago: Festival in Piazza Navona', 'https://www.artic.edu/artworks/111667'])
A('AIC75390', 'Thomas Lister and Family at Gisburne Park', 'A family group with a deer and horses poses on a lawn before a long country house.\nDevis was the master of the small outdoor group portrait. Each figure stands apart with doll-like poise, and the estate stretching behind them is as much a subject as the people. The mood is orderly and calm.', [
    sp(0.385, 0.71, 0.1, 'Ladies and deer', 'Two young women in pale silks stroke a tame fawn.'),
    sp(0.362, 0.501, 0.08, 'Country house', "The long facade declares the family's standing and property. It stretches across the middle distance."),
], ['Art Institute of Chicago: Thomas Lister and Family at Gisburne Park', 'https://www.artic.edu/artworks/75390'])
A('AIC88372', "Portrait of the Artist's Father, Ismael Mengs", 'An older man with cropped grey hair and an open white shirt looks steadily out.\nAnton Raphael Mengs painted his father, a court artist who trained him with severity. The informal dress and close view make this an intimate and searching likeness. The plain brown ground and fur-edged coat keep every attention on the lined, forceful face.', [
    sp(0.524, 0.334, 0.11, 'Penetrating gaze', 'Heavy brows and dark eyes fix the viewer with a demanding look.'),
    sp(0.538, 0.643, 0.09, 'Open collar', 'The loose white linen suggests a private moment at home.'),
], ["Art Institute of Chicago: Portrait of the Artist's Father, Ismael Mengs", 'https://www.artic.edu/artworks/88372'])
A('AIC70135', 'Freeman Flower', 'A man in a brown velvet coat and satin waistcoat stands with one hand tucked at his waist.\nHighmore painted this as a companion to the portrait of Mrs. Flower. The powdered wig, lace cuffs and stone urn give him a polished, gentlemanly air. A dark tree and evening sky set off the pale silks and warm velvet.', [
    sp(0.506, 0.193, 0.09, 'Composed face', 'The powdered wig frames a frank and self-possessed expression. The mouth is firm.'),
    sp(0.336, 0.751, 0.1, 'Satin waistcoat', 'Pale silk gleams beneath the open velvet coat. Buttons run down it.'),
], ['Art Institute of Chicago: Freeman Flower', 'https://www.artic.edu/artworks/70135'])
A('AIC110873', 'Portrait of a Sculptor', "A young man in a gold cap and shimmering gown turns from his work to look at the viewer.\nSanterre was a French painter admired for soft, polished figures. The chisel in his hand and the pale carved stone identify the sitter's art, while the silk catches every light. The effect is elegant.", [
    sp(0.389, 0.292, 0.09, 'Knowing look', 'He glances over his shoulder with a slight, confident smile.'),
    sp(0.829, 0.71, 0.09, 'Working hands', 'His fingers hold a tool against the stone at the lower right.'),
], ['Art Institute of Chicago: Portrait of a Sculptor', 'https://www.artic.edu/artworks/110873'])
A('AIC27160', 'Portrait of a Naval Officer', 'An officer in a blue coat with tan facings holds a long telescope, with a ship beyond.\nWollaston was an English painter who worked in the American colonies and elsewhere. The almond eyes and gleaming fabric are typical of his hand. The sea and distant sails remind the viewer of the service in which he made his name.', [
    sp(0.51, 0.219, 0.08, 'Face', 'A powdered wig and ruddy colour frame a composed, direct gaze.'),
    sp(0.144, 0.626, 0.09, 'Telescope', 'The dark tube marks his seafaring profession. It runs diagonally across the left side.'),
], ['Art Institute of Chicago: Portrait of a Naval Officer', 'https://www.artic.edu/artworks/27160'])
A('AIC28102', 'Thomas Walker and Peter Monamy', 'Two men in wigs stand on a carpet beside a framed picture of ships on an easel.\nHamilton shows the marine painter Peter Monamy displaying his work to the collector Thomas Walker. It is a rare glimpse of art being discussed and admired in the eighteenth century. The room is plain and dim.', [
    sp(0.732, 0.449, 0.11, 'Painting on the easel', 'A gilt frame holds a calm view of ships, the object of their talk.'),
    sp(0.354, 0.417, 0.1, 'The painter', 'Holding a palette, he gestures toward the canvas he has made.'),
], ['Art Institute of Chicago: Thomas Walker and Peter Monamy', 'https://www.artic.edu/artworks/28102'])
A('AIC70133', 'Portrait of a Man in a Tricorn Hat', 'A stout man in a plum coat and gold-edged hat poses within a painted oval, one hand in his waistcoat.\nJohn Russell later became famous for pastels. This early oil shows his lively colour, setting the rosy face against an evening sky. The painted stone oval frames him like a window, and gold buttons gleam against the cloth.', [
    sp(0.549, 0.282, 0.1, 'Cheerful face', 'Bright cheeks and a half smile give the sitter a genial air.'),
    sp(0.464, 0.720, 0.1, 'Gold braid', 'Rich trimming and buttons run down the front of the coat.'),
], ['Art Institute of Chicago: Portrait of a Man in a Tricorn Hat', 'https://www.artic.edu/artworks/70133'])
A('AIC28876', 'Portrait of a Girl', 'A young woman with a headband and gauzy veil turns her head and smiles at something beyond the frame.\nThe picture is attributed to Francesco Solimena, the leading painter of Naples. Its quick, sympathetic handling suggests a study from life. The warm dark ground sets off her face, shoulders and the soft white veil around them.', [
    sp(0.529, 0.25, 0.1, 'Sidelong glance', 'Her eyes and slight smile give the impression of a passing moment.'),
    sp(0.432, 0.73, 0.11, 'Bodice', 'A laced olive bodice and pale sleeves are brushed in freely.'),
], ['Art Institute of Chicago: Portrait of a Girl', 'https://www.artic.edu/artworks/28876'])
A('AIC58050', 'Jacopo Butera', 'A man in a long dark wig and black gown sits at a red table with letters and an inkwell.\nSolimena sets the sitter before a great crimson curtain. The lace band, gloves and papers suggest a man of law or public office in Naples. The effect is stately and rich in colour.', [
    sp(0.483, 0.303, 0.08, 'Face', 'Framed by the massive wig, it looks out with shrewd composure.'),
    sp(0.228, 0.824, 0.09, 'Letters', 'Folded papers and writing things lie ready on the red cloth.'),
], ['Art Institute of Chicago: Jacopo Butera', 'https://www.artic.edu/artworks/58050'])
A('AIC60804', 'John Van der Wall', 'A young man in a golden satin suit stands with a mask in one hand and a coral cloak on his arm.\nHudson often had sitters wear costume modelled on the portraits of Van Dyck, a fashion for masquerades. The glossy silks are painted with great flourish. He poses with youthful assurance.', [
    sp(0.249, 0.912, 0.07, 'Mask', 'Held loosely at his side, it hints at a masked ball.'),
    sp(0.795, 0.647, 0.11, 'Cloak', 'The warm coral drapery sweeps over his arm in deep folds.'),
], ['Art Institute of Chicago: John Van der Wall', 'https://www.artic.edu/artworks/60804'])
A('AIC27134', 'Mrs. Thomas Sprigg', 'A woman in a silver satin gown rests her hand on a stone balustrade and holds a blue drape.\nHesselius painted the leading families of Maryland. The grand pose, borrowed from English portraits, gives her an elegant setting of tree and distant hills. Cool greys and blues give the picture its distinctive harmony and quiet grandeur.', [
    sp(0.534, 0.188, 0.07, 'Face and cap', 'A small white cap crowns her calm, rosy features. The expression is mild.'),
    sp(0.63, 0.877, 0.11, 'Blue drapery', 'The bright silk loops across the pale skirt. It adds vivid colour.'),
], ['Art Institute of Chicago: Mrs. Thomas Sprigg', 'https://www.artic.edu/artworks/27134'])
A('AIC16385', 'The Hollow Road', 'A sandy track winds between steep, broken banks, with carts, cattle and travellers under a blue sky.\nCornelis Huysmans was known for rugged wooded landscapes near Brussels and Antwerp. Strong light on the yellow earth makes a dramatic contrast with the shaded foliage. Tiny figures and animals show the scale of this rugged and broken ground.', [
    sp(0.638, 0.530, 0.08, 'Cart', 'A covered wagon labours up the road between the high banks.'),
    sp(0.875, 0.671, 0.11, 'Sunlit bank', 'The raw ochre slope blazes in the light at the right.'),
], ['Art Institute of Chicago: The Hollow Road', 'https://www.artic.edu/artworks/16385'])
A('AIC15701', 'Portrait of a Young Woman', 'A young woman with flowers in her dark hair and on her bodice smiles sideways at the viewer.\nAlessandro Longhi, son of Pietro Longhi, was a sought-after portraitist in Venice. Light, powdery touches render lace and blossoms with the charm of the period. The plain dark ground lets the pale skin, earrings and flowers glow softly.', [
    sp(0.472, 0.365, 0.09, 'Smile', 'Arched brows and a slight smile give her a playful expression.'),
    sp(0.406, 0.864, 0.09, 'Posy', 'Pink and red blossoms enliven the pale lace of her dress.'),
], ['Art Institute of Chicago: Portrait of a Young Woman', 'https://www.artic.edu/artworks/15701'])
A('AIC31819', 'Pierrot Catching a Fly', 'A man in a floppy hat and white frill bends intently over a tiny insect on his hand.\nThe work is attributed to Philippe Mercier, a French painter active in England. The stock clown of the theatre is caught in a moment of complete, comic concentration. The plain dark ground keeps the eye on him.', [
    sp(0.519, 0.285, 0.09, 'Lowered face', 'All his attention is fixed downward on his small quarry.'),
    sp(0.498, 0.868, 0.07, 'Fly', 'The little insect sits on the back of his hand.'),
], ['Art Institute of Chicago: Pierrot Catching a Fly', 'https://www.artic.edu/artworks/31819'])
A('AIC250456', 'Appenine Landscape', 'Ruined buildings climb a rocky hillside above a stream, where two figures rest among the boulders.\nLe Moyne, best known for great ceiling paintings, visited Italy and here imagines its mountains. Soft evening light warms the broken walls and distant tower. A broad, pale sky fills the upper part of the picture and calms the rugged scene.', [
    sp(0.685, 0.845, 0.07, 'Resting pair', 'Two small figures lie together on the rocks by the water.'),
    sp(0.823, 0.615, 0.11, 'Bare tree', 'Its twisted branches rise against the ruins at the right.'),
], ['Art Institute of Chicago: Appenine Landscape', 'https://www.artic.edu/artworks/250456'])
A('AIC9255', 'William Brown', 'A man with powdered hair and a black coat sits at a desk with a quill and papers.\nThe portrait is attributed to John Trumbull, better known for scenes of the American Revolution. Leather volumes and a steady upward gaze suggest a life of study or law. The plain wall keeps the mood serious.', [
    sp(0.511, 0.292, 0.09, 'Face', 'Clear light falls on a calm face turned slightly aside.'),
    sp(0.148, 0.917, 0.1, 'Papers', 'He holds loose sheets as though interrupted while reading. The quill stands ready.'),
], ['Art Institute of Chicago: William Brown', 'https://www.artic.edu/artworks/9255'])
A('AIC87056', 'Monsieur Tortoni', 'A man with curling hair and side whiskers stands before a stormy coast, hand tucked in his coat.\nThe work is attributed to François Gérard, portraitist of Napoleonic and Restoration society. The windswept setting lends the sitter a romantic air. His confident pose and fine dark coat stand out against the clouds, water and distant hills.', [
    sp(0.498, 0.23, 0.09, 'Face', 'Rosy and assured, it is lit brightly against the dark clouds.'),
    sp(0.141, 0.841, 0.1, 'Coast', 'Waves break on rocks far below the standing figure. Spray rises among them.'),
], ['Art Institute of Chicago: Monsieur Tortoni', 'https://www.artic.edu/artworks/87056'])
A('AIC35262', "The Earl of Coventry's Horse", "A pale grey horse stands in an open stable, outlined against warm walls and a timber roof.\nBenjamin Marshall was a leading English painter of sporting subjects. He studied the animal's build closely, letting soft daylight model its long legs and sleek coat. The empty yard and open doorway beyond give the portrait of the animal a calm setting.", [
    sp(0.356, 0.635, 0.12, 'Grey horse', 'The fine head and slender legs show a well bred animal.'),
    sp(0.631, 0.335, 0.11, 'Rafters', 'Rough beams and tiles are painted with a plain, honest eye.'),
], ["Art Institute of Chicago: The Earl of Coventry's Horse", 'https://www.artic.edu/artworks/35262'])
A('AIC33552', 'Thomas Abthorpe Cooper (1776-1849)', 'A man with dark tousled hair and a high white cravat looks out beside a column and red curtain.\nCooper was a celebrated tragic actor on the American stage. Chester Harding, a self-taught painter who won great success, gives him a warm and lively presence. The classical column hints at the dignity of the theatre.', [
    sp(0.5, 0.344, 0.09, "Actor's face", 'Bright eyes and a faint smile suggest ease before an audience.'),
    sp(0.487, 0.553, 0.07, 'Cravat', 'Crisp white folds stand out against the black coat. It is tied high.'),
], ['Art Institute of Chicago: Thomas Abthorpe Cooper (1776-1849)', 'https://www.artic.edu/artworks/33552'])
A('AIC48535', 'Portrait of a Lady', "A woman with piled curls, a white band and a golden wrap looks upward within an oval.\nDuplessis was a distinguished portraitist in France in the last years of the monarchy. The soft blue ground and warm drapery flatter the sitter's fresh complexion. The effect is graceful, soft and gently theatrical, like a scene from a play.", [
    sp(0.484, 0.318, 0.1, 'Raised eyes', 'Her upward look gives the portrait a sense of reverie.'),
    sp(0.774, 0.711, 0.1, 'Golden wrap', 'A rich ochre shawl sweeps across one shoulder. It warms the composition.'),
], ['Art Institute of Chicago: Portrait of a Lady', 'https://www.artic.edu/artworks/48535'])
A('AIC84707', 'Sir Thomas Rumbold, Bt.', 'A man in a scarlet coat pauses with a quill over his papers and turns to one side.\nReynolds, first president of the Royal Academy, shows Rumbold, who had governed Madras, as a man of affairs. The red curtain and carpet covered table add weight. The window opens onto trees and a pale sky.', [
    sp(0.609, 0.305, 0.08, 'Turned head', 'His glance away suggests he is weighing what to write.'),
    sp(0.327, 0.751, 0.07, 'Quill', 'The pen rests on the sheet, ready to continue. The ink stands nearby.'),
], ['Art Institute of Chicago: Sir Thomas Rumbold, Bt.', 'https://www.artic.edu/artworks/84707'])
A('AIC95420', 'Portrait of a Man', "A white-haired man in black sits by a crimson curtain holding an open paper.\nBenjamin West, born in Pennsylvania, became painter to George III and president of the Royal Academy. A glowing landscape and writing things on the table frame the sitter's dignity. The warm reds and golds give the whole scene a stately richness and depth.", [
    sp(0.488, 0.23, 0.08, 'Face', 'Brightly lit, it meets the viewer with a mild and alert look.'),
    sp(0.818, 0.657, 0.07, 'Document', 'He holds the pages open as if about to speak of them.'),
], ['Art Institute of Chicago: Portrait of a Man', 'https://www.artic.edu/artworks/95420'])
A('AIC16281', 'John Philip Kemble', 'A dark-haired man in a black coat and white cravat turns his head sharply, one hand raised.\nKemble was the foremost tragic actor in London. Shee, born in Dublin, gives him a theatrical intensity through the sideward gaze and strong light. The dark background and red cloth below add to the sense of drama and performance.', [
    sp(0.505, 0.306, 0.1, 'Intense gaze', 'His eyes look off as though following something on a stage.'),
    sp(0.405, 0.668, 0.08, 'Raised hand', 'The expressive fingers cross his chest in a measured gesture.'),
], ['Art Institute of Chicago: John Philip Kemble', 'https://www.artic.edu/artworks/16281'])
A('AIC251126', 'Theophilia Gwatkin', 'A young woman with powdered hair, a turban-like cap and lace bodice looks thoughtfully downward.\nReynolds painted this with a soft, warm touch. Her lowered eyes and dark wrap give the portrait a quiet, pensive mood unlike the grander poses of society. The muted colours of brown, cream and blue-green suit this gentle mood very well.', [
    sp(0.548, 0.303, 0.09, 'Downcast eyes', 'The gentle profile conveys a reflective and private moment. The mouth is relaxed.'),
    sp(0.573, 0.157, 0.1, 'Headdress', 'Ribbon and beaded trim crown the high piled hair. It catches the light.'),
], ['Art Institute of Chicago: Theophilia Gwatkin', 'https://www.artic.edu/artworks/251126'])
A('AIC216794', 'Young Clergyman Reading', 'A young man in black leans against a bed and reads beside an open window.\nRørbye, a Danish painter, travelled in Italy, and records this plain room with crystalline clarity. The sunlit hills, tiled floor and water jug make a scene of perfect stillness. A small cross hangs on the bare wall, the only ornament in the room.', [
    sp(0.481, 0.449, 0.08, 'Absorbed reader', 'His bent head under the broad hat shows complete attention.'),
    sp(0.195, 0.803, 0.06, 'Jug', 'A pale earthenware pot stands on the floor below the window.'),
], ['Art Institute of Chicago: Young Clergyman Reading', 'https://www.artic.edu/artworks/216794'])
A('AIC72953', 'Mrs. George Lingen', 'A woman in a wide straw bonnet with green ribbons smiles from within an oval.\nThomas Sully was the most fashionable portrait painter in Philadelphia. His fluid brush and golden tones give the sitter grace, with the brim casting a gentle shade. Her soft shawl and pale dress melt into the warm landscape behind.', [
    sp(0.565, 0.334, 0.09, 'Face', 'Dark eyes and a slight smile shine beneath the broad brim.'),
    sp(0.457, 0.157, 0.11, 'Bonnet', 'The great pale hat circles her head like a halo.'),
], ['Art Institute of Chicago: Mrs. George Lingen', 'https://www.artic.edu/artworks/72953'])
A('AIC61136', 'Lady in Brown', 'A woman in a tawny gown, lace collar and striped ribboned cap holds a sprig in one hand.\nFrederick Spencer was a New York portrait painter. The minute rendering of lace, jewellery and embroidery against a dark ground gives the figure an almost enamelled finish. A white shawl slips from one shoulder.', [
    sp(0.526, 0.209, 0.11, 'Ribboned cap', 'Lace frills and striped bows rise high above her curls.'),
    sp(0.213, 0.918, 0.07, 'Sprig', 'She holds a small flower stem between ringed fingers. It adds fresh colour.'),
], ['Art Institute of Chicago: Lady in Brown', 'https://www.artic.edu/artworks/61136'])
A('AIC80480', 'Mr. James Mackie', 'A young man in a black coat and high stock sits with one arm resting on a table.\nWaldo ran a successful New York studio in partnership with William Jewett. Smooth light on face and hands contrasts with the dark background. His calm pose and steady eyes suggest a confident young man making his way in the world.', [
    sp(0.506, 0.313, 0.09, 'Face', 'Strong brows and clear features give him a poised, direct look.'),
    sp(0.922, 0.814, 0.06, 'Snuffbox', 'A small object gleams in the hand at the right.'),
], ['Art Institute of Chicago: Mr. James Mackie', 'https://www.artic.edu/artworks/80480'])
A('AIC8528', 'Junius Brutus Booth', 'A man with tousled brown hair and a fur-trimmed red robe gazes intently past the viewer.\nBooth was an English-born tragedian who became a star in America and father of actors. Robert Matthew Sully stresses the brooding eyes against a soft ground. The loose, soft handling of the background gives the head a sense of emotion.', [
    sp(0.495, 0.323, 0.1, 'Brooding eyes', 'The fixed look suggests the passion for which his acting was known.'),
    sp(0.457, 0.647, 0.11, 'Fur collar', 'Dark fur frames the bare throat above the red robe.'),
], ['Art Institute of Chicago: Junius Brutus Booth', 'https://www.artic.edu/artworks/8528'])

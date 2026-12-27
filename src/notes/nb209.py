# Batch 206: paintings from the Cleveland Museum of Art.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('CMA157147', 'Mandala of Nairatma', 'Concentric rings of fire, lotus petals and tiny figures surround a square palace with a deity at its heart.\nThis Tibetan painting of about 1375 is a diagram of an enlightened realm, centred on Nairatma, who dances in the middle. The outer band holds scenes of cremation grounds, and the whole design guides the meditating mind inward.', [
    sp(0.497, 0.49, 0.05, 'Central deity', 'The dancing figure at the very middle anchors the whole design.'),
    sp(0.497, 0.334, 0.08, 'Palace walls', 'A square enclosure with gateways frames the inner circle of deities.'),
    sp(0.108, 0.104, 0.07, 'Corner roundels', 'Small seated figures in red circles fill each of the four corners.'),
], ['Cleveland Museum of Art: Mandala of Nairatma', 'https://clevelandart.org/art/1993.4'])
A('CMA162461', 'Lakshmi and Sarasvati', 'Two goddesses stand on lotus blooms, one holding a flower and the other playing a stringed instrument.\nThis Kalighat watercolour from Kolkata pairs Lakshmi, who brings fortune, with Sarasvati, patron of music and learning. Curling lotus stems frame the pair, and bright flat colour stands out against the pale blue ground.', [
    sp(0.177, 0.386, 0.07, 'Lakshmi', 'Dressed in red, she holds a lotus bud beside her hip.'),
    sp(0.808, 0.417, 0.08, 'Sarasvati', 'Clad in black, she cradles the long neck of her instrument.'),
    sp(0.5, 0.323, 0.06, 'Lotus', 'A pink bloom rises on a tall stem between the two goddesses.'),
], ['Cleveland Museum of Art: Lakshmi and Sarasvati', 'https://clevelandart.org/art/2003.121'])
A('CMA162499', 'Gajalakshmi, Lakshmi with Elephants', 'A four armed goddess sits on a blue lotus while two white elephants raise their trunks to anoint her.\nThe subject shows Lakshmi as giver of prosperity and beauty. Kalighat painters built the figures from rounded washes and dark outlines, giving a clear, symmetrical image suited to quick devotion. The scene rewards a slow look.', [
    sp(0.471, 0.511, 0.08, 'Lakshmi', 'Seated in a yoga posture, she wears a red and white garment.'),
    sp(0.141, 0.417, 0.09, 'Elephant', 'The great grey animal pours water from above with raised trunk.'),
    sp(0.471, 0.835, 0.1, 'Lotus stems', 'Curving stalks and leaves spread beneath the goddess like a throne.'),
], ['Cleveland Museum of Art: Gajalakshmi, Lakshmi with Elephants', 'https://clevelandart.org/art/2003.149'])
A('CMA314231', 'A Waiting Heroine', 'A lady sits on a low golden seat on a white terrace while a companion stands before her.\nPainted in the Pahari hills around 1740, the scene may show a heroine whose beloved is away on a journey. The bright band of yellow sky and the pale pavilion set off the quiet mood of waiting.', [
    sp(0.389, 0.626, 0.08, 'Seated lady', 'Wrapped in red, she turns her head down in thought.'),
    sp(0.748, 0.689, 0.07, 'Companion', 'A woman in yellow and lilac leans in to speak.'),
    sp(0.494, 0.23, 0.11, 'Pavilion', 'A white arched kiosk rises above the terrace screens in this painted scene.'),
], ['Cleveland Museum of Art: A Waiting Heroine', 'https://clevelandart.org/art/2018.100'])
A('CMA162450', 'Krishna Quells the Serpent Kaliya', 'The blue god Krishna stands on the coils of a great serpent, playing the flute, while two women plead.\nKaliya had poisoned the Yamuna river, and the god subdued the snake. Its wives beg for mercy in this swift Kalighat painting, where long sweeping strokes make the looping body move across the page.', [
    sp(0.519, 0.157, 0.07, 'Krishna', 'Crowned with a peacock feather, the young god raises a flute.'),
    sp(0.506, 0.689, 0.1, 'Serpent coils', 'Broad blue green bands twist into a tangle below his feet.'),
    sp(0.152, 0.25, 0.08, 'Pleading wife', 'A red veiled figure joins her hands in supplication on the painted page.'),
], ['Cleveland Museum of Art: Krishna Quells the Serpent Kaliya', 'https://clevelandart.org/art/2003.113.b'])
A('CMA314364', 'Shiva Enthroned among Mountains', 'Shiva sits on a coil of serpents set on a golden throne amid rose coloured crags.\nThis Pahari painting of about 1755 places the god in the Himalayan landscape that is his home. Snakes form both his seat and his ornaments, and the row of trees above closes off the quiet scene.', [
    sp(0.531, 0.49, 0.08, 'Shiva', 'Pale and calm, he sits cross legged with hair piled high.'),
    sp(0.31, 0.48, 0.05, 'Trident', 'The weapon stands upright at his side with a small drum.'),
    sp(0.488, 0.689, 0.1, 'Serpent seat', 'Coils of a great snake spread like a cushion on the throne.'),
], ['Cleveland Museum of Art: Shiva Enthroned among Mountains', 'https://clevelandart.org/art/2018.113'])
A('CMA314125', 'Women Worshipping Shiva', 'Two women offer flowers and a garland at a small dark linga on a tall pedestal.\nThe picture belongs to a series illustrating musical modes, here Devagandhari Ragini. By removing any temple, the painter turns the flat red ground into a silent space where only the act of devotion matters.', [
    sp(0.311, 0.563, 0.08, 'Kneeling devotee', 'She holds up a white blossom in both hands within the whole picture.'),
    sp(0.816, 0.616, 0.07, 'Second woman', 'She tosses petals while a garland swings from her fingers.'),
    sp(0.556, 0.595, 0.05, 'Linga', 'The dark emblem of the god rests in a shallow basin.'),
], ['Cleveland Museum of Art: Women Worshipping Shiva', 'https://clevelandart.org/art/2018.87'])
A('CMA314470', 'Falcon on a Perch', 'A grey falcon sits on a red perch against a flowering tree.\nThis Rajput painting of about 1610 may portray a favourite bird of a ruler, for falcons were prized in royal hunts. The talons are tied with cords, and the soft green ground makes the slate plumage stand out.', [
    sp(0.369, 0.334, 0.07, 'Head', 'A hooked yellow beak and bright eye face to the left.'),
    sp(0.443, 0.72, 0.07, 'Red perch', 'The bird grips a curved support with tethered talons in this painted scene.'),
    sp(0.222, 0.271, 0.11, 'Blossoms', 'Small pink flowers scatter across the slender branches on the painted page.'),
], ['Cleveland Museum of Art: Falcon on a Perch', 'https://clevelandart.org/art/2018.165'])
A('CMA314500', 'Royal Woman Holding a Flower', 'A richly dressed woman stands in profile, holding up a small flower.\nPainted in Rajasthan in the manner of Mughal court portraits, the figure is modelled with care, especially in the face and fine textiles. The dark green ground and stormy sky give a quiet grandeur to the lone sitter.', [
    sp(0.406, 0.407, 0.06, 'Profile', 'Her face is shaded softly, with hair drawn back into a knot.'),
    sp(0.318, 0.449, 0.04, 'Flower', 'She lifts a tiny bloom before her eyes within the whole picture.'),
    sp(0.424, 0.157, 0.1, 'Cloudy sky', 'Pink and white clouds roll above the dark horizon in this painted scene.'),
], ['Cleveland Museum of Art: Royal Woman Holding a Flower', 'https://clevelandart.org/art/2018.194'])
A('CMA171926', 'Sagittarius', 'A crowned archer with the body of a horse trots across a green landscape, framed by a floral border.\nThis Pahari painting of about 1810 personifies the sign of the zodiac. The half human figure is modelled in white and orange, while hills and small riders recede behind it in soft detail.', [
    sp(0.423, 0.235, 0.07, 'Crowned rider', 'A slender bow is held by the upright human half.'),
    sp(0.542, 0.584, 0.09, 'Horse body', 'The white animal body wears a bright orange saddle cloth.'),
    sp(0.75, 0.292, 0.09, 'Distant hills', 'Trees, buildings and horsemen fill the far landscape on the painted page.'),
], ['Cleveland Museum of Art: Sagittarius', 'https://clevelandart.org/art/2014.651'])
A('CMA162520', 'The Goddess Ganga', 'A four armed goddess sits upright on a great pink fish among lotus petals, with a halo of dark rays.\nGanga is the sacred river of India imagined as a woman. Kalighat painters of Kolkata gave her a rounded, glowing form and placed her on a water creature, her mount, so that devotees would know her at once.', [
    sp(0.539, 0.23, 0.07, 'Face', 'Calm features and a jewelled crown sit within a red halo.'),
    sp(0.437, 0.501, 0.09, 'Seated goddess', 'A red garment drapes her as she rests cross legged.'),
    sp(0.437, 0.814, 0.09, 'Fish mount', 'The curling creature with a large eye carries her forward.'),
], ['Cleveland Museum of Art: The Goddess Ganga', 'https://clevelandart.org/art/2003.158'])
A('CMA314438', 'A Brahmin Brings Krishna a Message', 'In a red chamber, Krishna sits on a low stool and reads a letter brought by a priest.\nThe scene comes from the story of Rukmini, who chose Krishna as her husband. A river with fish runs along the bottom, while turrets and domed roofs frame the palace in bold flat colour.', [
    sp(0.651, 0.473, 0.08, 'Krishna', 'Blue skinned and crowned, he holds up the written invitation.'),
    sp(0.447, 0.497, 0.07, 'Brahmin messenger', 'A man in a white turban gestures as he speaks.'),
    sp(0.488, 0.817, 0.11, 'River', 'Wavy bands with small fish flow beneath the palace within the whole picture.'),
], ['Cleveland Museum of Art: A Brahmin Brings Krishna a Message', 'https://clevelandart.org/art/2018.133'])
A('CMA162478', "Krishna Stroking Radha's Feet", 'Radha sits coyly on a chair while the blue Krishna kneels and gently holds their foot.\nIn popular stories Radha longs for Krishna and sometimes scolds them, and they win back favour with devotion. This lively Kalighat painting shows the moment of reconciliation beneath a rounded blue tree. The mood is calm and clear.', [
    sp(0.790, 0.168, 0.07, 'Radha', 'Holding the veil, the goddess looks aside from their throne.'),
    sp(0.312, 0.48, 0.08, 'Krishna', 'Kneeling low, the god bows their head in tender service.'),
    sp(0.378, 0.167, 0.08, 'Rounded tree', 'A dense blue green crown sits above the couple in this painted scene.'),
], ["Cleveland Museum of Art: Krishna Stroking Radha's Feet", 'https://clevelandart.org/art/2003.133.b'])
A('CMA142520', 'Raja Mandhata as a Yogi', 'A bearded ruler with a lotus crown sits cross legged on a red cloth against a golden ground.\nThis portrait of Raja Mandhata of Nurpur presents the king in yogic practice. Small figures of deities on the torso mark the knots of the subtle body that the breath is said to pierce.', [
    sp(0.557, 0.25, 0.07, 'Face and crown', 'A clear profile with a moustache rises under lotus buds.'),
    sp(0.543, 0.522, 0.06, 'Small deities', 'Tiny figures are painted along the chest and waist on the painted page.'),
    sp(0.557, 0.772, 0.11, 'Folded legs', 'Red cloth spreads around the crossed legs on the ground.'),
], ['Cleveland Museum of Art: Raja Mandhata as a Yogi', 'https://clevelandart.org/art/1966.27'])
A('CMA165315', 'Portrait of Hafiz Abd al-Rahim Khan', 'A seated nobleman smokes a hookah, with an elderly man before him and an attendant behind.\nThe picture comes from a set of portraits made for William and James Fraser in Delhi. Company style artists paid close attention to faces, costumes and objects, seen clearly against an open sky. The scene rewards a slow look.', [
    sp(0.593, 0.449, 0.08, 'Nobleman', 'Dressed in a dark patterned coat, he holds the smoking tube.'),
    sp(0.39, 0.699, 0.08, 'Seated elder', 'An old man with a white beard sits in profile.'),
    sp(0.915, 0.689, 0.08, 'Hookah', 'A long coiled pipe loops from a tall stand within the whole picture.'),
], ['Cleveland Museum of Art: Portrait of Hafiz Abd al-Rahim Khan', 'https://clevelandart.org/art/2007.220'])
A('CMA314233', 'Gosain Narottam Das', "A holy man sits in quiet profile, with a long bead necklace and a staff laid before them.\nThis Pahari portrait of about 1720 to 1730 is drawn mainly in line with light washes. The few objects and large areas of bare paper focus attention on the sitter's calm and thoughtful face.", [
    sp(0.424, 0.386, 0.06, 'Head in profile', 'A white turban and grey beard frame a steady gaze.'),
    sp(0.385, 0.584, 0.07, 'Bead necklace', 'A long dark string hangs to the lap where hands rest.'),
    sp(0.771, 0.762, 0.08, 'Fan and staff', 'Simple belongings lie on the ground beside the sitter in this painted scene.'),
], ['Cleveland Museum of Art: Gosain Narottam Das', 'https://clevelandart.org/art/2018.102'])
A('CMA314495', 'Draupadi Rescued from Abduction', 'Two men in short breeches fight like wrestlers while brothers and attendants look on.\nThis scene from the Mahabharata epic shows Bhima striking the man who tried to carry off Draupadi. Bold yellow ground and lively gestures make the contest clear to the eye at once. The effect is vivid and direct.', [
    sp(0.488, 0.495, 0.08, 'Bhima', 'The taller fighter wears a necklace and raises an open hand.'),
    sp(0.671, 0.521, 0.07, 'Opponent', 'The other man bends forward, ready to grapple on the painted page.'),
    sp(0.305, 0.56, 0.08, 'Draupadi', 'She stands among the men watching the struggle within the whole picture.'),
], ['Cleveland Museum of Art: Draupadi Rescued from Abduction', 'https://clevelandart.org/art/2018.189'])
A('CMA314463', 'Krishna and Radha Quarrelling', 'At the door of a palace, the blue Krishna and Radha argue with raised hands under a night sky.\nThe page illustrates the Rasikapriya, a poetic study of lovers. Returning at dawn, Krishna is met with sharp questions, and the painter gives the dispute a vivid stage of turrets and bright walls.', [
    sp(0.555, 0.71, 0.06, 'Krishna', "The god in a tall crown defends the night's absence."),
    sp(0.772, 0.720, 0.06, 'Radha', 'With a gesture of reproach, she confronts the late arrival.'),
    sp(0.74, 0.313, 0.1, 'Verses', 'Lines of script on yellow give the poem above in this painted scene.'),
], ['Cleveland Museum of Art: Krishna and Radha Quarrelling', 'https://clevelandart.org/art/2018.158'])
A('CMA314140', 'Raja Bikram Singh of Guler with a Hookah', 'A bearded ruler rests on cushions smoking a hookah while an attendant waves a fan behind.\nThis is the earliest known portrait of a chief of Guler, painted in Chamba. The deep green ground, striped bolsters and patterned carpet give the sitter a dignified, clear setting. The mood is calm and clear.', [
    sp(0.519, 0.39, 0.07, 'Raja', 'His white robe and turban mark him as the main figure.'),
    sp(0.773, 0.363, 0.07, 'Attendant', 'A servant in yellow waves a fly whisk on the painted page.'),
    sp(0.122, 0.767, 0.06, 'Hookah base', 'A round black vessel sits at the left of the carpet.'),
], ['Cleveland Museum of Art: Raja Bikram Singh of Guler with a Hookah', 'https://clevelandart.org/art/2018.89'])
A('CMA147119', 'Jagannath, Subhadra and Balarama', "Three round eyed deities peer over a balustrade beneath an arch hung with lotus blossoms.\nThe trio of Jagannath, their sister Subhadra and brother Balarama is worshipped in this simple frontal form. The dark, red and white faces mark each one, while worn paint shows the sheet's long use. The effect is vivid and direct.", [
    sp(0.191, 0.48, 0.07, 'Jagannath', 'A dark face with wide eyes looks straight out within the whole picture.'),
    sp(0.78, 0.49, 0.07, 'Balarama', 'The white faced elder brother completes the row in this painted scene.'),
    sp(0.477, 0.271, 0.1, 'Lotus buds', 'Hanging blooms decorate the arch above the shrine on the painted page.'),
], ['Cleveland Museum of Art: Jagannath, Subhadra and Balarama', 'https://clevelandart.org/art/1973.102.b'])
A('CMA314445', 'Prince Amar Singh Drives an Elephant', 'A young prince in yellow rides a great dark elephant, with an attendant seated behind.\nAttributed to the Mewar Stipple Master, this Rajput painting of about 1695 shows the prince as a capable driver. The attendant holds a fly whisk that billows with the movement of the animal. The scene rewards a slow look.', [
    sp(0.478, 0.196, 0.06, 'Prince', "He holds the goad and guides from the elephant's neck."),
    sp(0.264, 0.363, 0.09, 'Head and trunk', 'The massive head and curling trunk lead the forward stride.'),
    sp(0.651, 0.242, 0.06, 'Attendant', 'A second rider lifts the royal whisk aloft within the whole picture.'),
], ['Cleveland Museum of Art: Prince Amar Singh Drives an Elephant', 'https://clevelandart.org/art/2018.140'])
A('CMA124879', 'Krishna and Gopis', "Krishna plays the flute on a golden seat beneath a great tree while women gather around.\nThe scene evokes the god's youth among the cowherds. A white cow rests by the water, and the warm dusty colours of the nineteenth century painting give the grove a hushed air of devotion.", [
    sp(0.48, 0.397, 0.08, 'Krishna', 'The blue god sits with flute raised beneath the branches.'),
    sp(0.209, 0.803, 0.07, 'Listening woman', 'A figure in striped red rests near the water in this painted scene.'),
    sp(0.85, 0.877, 0.07, 'Cow', 'A pale animal lies down at the lower right on the painted page.'),
], ['Cleveland Museum of Art: Krishna and Gopis', 'https://clevelandart.org/art/1946.359'])
A('CMA314466', 'Bouquet of Flowers Rising from the Grass', 'A tall cluster of blooms rises from a tuft of leaves against a worn blue green ground.\nThis Rajput still life of about 1750 follows a taste for flower studies that grew under the Mughal emperor Jahangir from European prints. Red poppies, yellow and pink flowers are stacked in a lively pyramid.', [
    sp(0.568, 0.647, 0.08, 'Red poppy', 'The largest bloom sits low in the mass of colour.'),
    sp(0.527, 0.334, 0.08, 'Upper blossoms', 'Small yellow and red heads climb toward the tip within the whole picture.'),
    sp(0.554, 0.877, 0.09, 'Leaves', 'Feathery green foliage fans out at the base in this painted scene.'),
], ['Cleveland Museum of Art: Bouquet of Flowers Rising from the Grass', 'https://clevelandart.org/art/2018.161'])
A('CMA161910', 'Savant Singh and Bani Thani', 'A prince and lady sit on a patterned carpet outdoors while attendants wait nearby.\nAttributed to Nihal Chand, the Kishangarh court artist, the picture portrays Maharaja Savant Singh with their consort Bani Thani. Flat green lawn and a small pavilion give the meeting a graceful, poetic calm. The scene rewards a slow look.', [
    sp(0.501, 0.553, 0.07, 'Prince', 'Wearing a turban and pink robe, the seated ruler turns to speak.'),
    sp(0.752, 0.605, 0.07, 'Lady', 'Seated opposite, the consort offers attention and a gesture on the painted page.'),
    sp(0.278, 0.48, 0.08, 'Attendants', 'A row of women stands holding offerings at the left.'),
], ['Cleveland Museum of Art: Savant Singh and Bani Thani', 'https://clevelandart.org/art/2001.172'])
A('CMA314489', 'Rati Aims at Krishna', 'A woman confers with a friend in a lit chamber while, below, a kneeling archer bends a bow toward Krishna.\nThe page illustrates the Rasikapriya. Rati, goddess of love, takes aim as Krishna sits in a grove, so that desire itself becomes a character in the story. The mood is calm and clear.', [
    sp(0.257, 0.334, 0.08, 'Heroine', 'Seated in the chamber, she speaks to her companion within the whole picture.'),
    sp(0.154, 0.835, 0.07, 'Rati', 'The goddess kneels and draws the arrow of love in this painted scene.'),
    sp(0.809, 0.793, 0.07, 'Krishna', 'The blue god waits on a low seat beneath the willow.'),
], ['Cleveland Museum of Art: Rati Aims at Krishna', 'https://clevelandart.org/art/2018.183'])
A('CMA153992', 'Radha and Krishna in the Rain', 'Radha and Krishna share a parasol as cows leap about them under a black monsoon sky.\nThis Bundi painting of about 1780 turns the rains, long associated with love, into a tender meeting. Snakes of lightning twist overhead and a lotus pond fills the foreground. The effect is vivid and direct.', [
    sp(0.552, 0.449, 0.09, 'The couple', 'They lean together beneath the shade, held close on the painted page.'),
    sp(0.495, 0.292, 0.09, 'Parasol', 'A green canopy with a red rim shields them from the weather.'),
    sp(0.75, 0.605, 0.07, 'Leaping cow', 'A white animal bounds across the wet grass within the whole picture.'),
], ['Cleveland Museum of Art: Radha and Krishna in the Rain', 'https://clevelandart.org/art/1988.120'])
A('CMA154763', 'Celebrating Holi', 'Krishna and crowds of revellers squirt coloured water and throw powder in front of a white palace.\nThis Pahari painting of about 1800 catches the spring festival of Holi. Women watch from arched balconies while the men below shout and play, filling the scene with noise and colour. The scene rewards a slow look.', [
    sp(0.246, 0.626, 0.07, 'Krishna', 'The blue god in yellow joins the play below in this painted scene.'),
    sp(0.416, 0.357, 0.09, 'Balcony', 'Women look out from arches above the crowd on the painted page.'),
    sp(0.547, 0.772, 0.11, 'Revellers', 'A packed group of men sprays colour and beats drums.'),
], ['Cleveland Museum of Art: Celebrating Holi', 'https://clevelandart.org/art/1989.340'])
A('CMA169253', 'The Marriage of Rukmini', "Inside a golden pavilion Krishna sits in talk with a bearded sage, while a man waits at the door.\nThis Garhwal painting of 1775 belongs to a series on Rukmini's marriage. Gilded walls, arched doors and green lawns make a clear and orderly palace setting. The mood is calm and clear.", [
    sp(0.203, 0.596, 0.07, 'Krishna', 'The blue prince sits crowned within the arched chamber within the whole picture.'),
    sp(0.376, 0.609, 0.07, 'Sage', 'An older man leans forward with raised hands in this painted scene.'),
    sp(0.936, 0.758, 0.06, 'Waiting man', 'A figure in mauve stands by the outer wall on the painted page.'),
], ['Cleveland Museum of Art: The Marriage of Rukmini', 'https://clevelandart.org/art/2011.138'])
A('CMA101357', 'Aurangzeb', 'An emperor stands in profile in a red robe, holding a staff against a soft green ground.\nThis portrait of the Mughal ruler Aurangzeb was painted around 1770, long after their death. A golden halo and fine flowers at their feet follow the dignified formula of earlier imperial likenesses. The effect is vivid and direct.', [
    sp(0.494, 0.399, 0.06, 'Head and halo', 'A grey bearded profile is ringed by a golden glow.'),
    sp(0.536, 0.624, 0.08, 'Red robe', 'The rich coat with a sash falls to the knees.'),
    sp(0.284, 0.692, 0.05, 'Flowers', 'Tiny blooms grow along the ground at the lower edge.'),
], ['Cleveland Museum of Art: Aurangzeb', 'https://clevelandart.org/art/1920.1968'])
A('CMA314437', 'Women Play Music for Radha and Krishna', 'Four women make music and dance before the couple, beneath rounded flowering trees.\nThe page belongs to a Rasikapriya series, where a heroine type is imagined as a lover of music and art. Bold bands of red, blue and yellow set off the slender figures. The scene rewards a slow look.', [
    sp(0.81, 0.605, 0.07, 'Krishna', 'The blue god stands among the women with a lotus.'),
    sp(0.483, 0.616, 0.07, 'Dancer', 'She turns with a full skirt at the centre within the whole picture.'),
    sp(0.412, 0.282, 0.11, 'Flowering crowns', 'Dense flowering crowns stand in a row against dark blue.'),
], ['Cleveland Museum of Art: Women Play Music for Radha and Krishna', 'https://clevelandart.org/art/2018.132'])
A('CMA146119', 'Dining Scene with European Elements', 'Figures share a meal around a round table beside a tall tower, with a dog and a horse below.\nThis Mughal painting of about 1590 borrows from European prints, shown in the costumes, the architecture and the distant city. It blends foreign motifs with the fine detail of the Indian workshop.', [
    sp(0.4, 0.449, 0.09, 'Diners', 'Seated and standing figures gather around the red table in this painted scene.'),
    sp(0.486, 0.657, 0.06, 'Dog', 'A small white hound waits beneath the table on the painted page.'),
    sp(0.508, 0.793, 0.08, 'Horse and groom', 'A servant tends a horse in the lower strip within the whole picture.'),
], ['Cleveland Museum of Art: Dining Scene with European Elements', 'https://clevelandart.org/art/1971.303'])
A('CMA154755', 'The Love Torn Heroine', 'A woman in pink leans against a tree, clutching the trunk, beside a pond of lotus flowers.\nThe Kangra painter pictures a heroine pining for an absent lover. Trailing blossoms and tender greens echo the longing, while the buds on the water suggest hopes not yet fulfilled. The effect is vivid and direct.', [
    sp(0.49, 0.48, 0.09, 'Heroine', 'Head bowed, she embraces the slender trunk for comfort in this painted scene.'),
    sp(0.505, 0.835, 0.11, 'Lotus pond', 'Pink flowers and broad leaves crowd the foreground on the painted page.'),
    sp(0.505, 0.146, 0.11, 'Overhanging boughs', 'Blossom laden boughs arch over the lonely figure within the whole picture.'),
], ['Cleveland Museum of Art: The Love Torn Heroine', 'https://clevelandart.org/art/1989.335'])
A('CMA151939', 'Man Smoking in a European Chair', 'A young man with a sleek moustache sits back in a chair, holding the tall stem of a smoking pipe.\nKalighat artists often poked fun at fashionable city dandies of nineteenth century Kolkata. Bold outlines, striped shawl and black shoes give a sharp and witty portrait. The mood is calm and clear.', [
    sp(0.602, 0.219, 0.07, 'Face', 'Glossy hair and a curled moustache mark the man of fashion.'),
    sp(0.309, 0.209, 0.07, 'Pipe', 'A tall stem rises with a small hanging ornament at top.'),
    sp(0.688, 0.772, 0.09, 'Chair', 'A dark wooden seat supports the crossed legs in this painted scene.'),
], ['Cleveland Museum of Art: Man Smoking in a European Chair', 'https://clevelandart.org/art/1984.221'])
A('CMA153375', 'Raja Sansar Chand and Courtiers', 'A young ruler in pink sits on a red dais while bearded men and courtiers kneel around him.\nSansar Chand of Kangra, shown here at about eighteen, has not yet grown a beard. The plain grey sky and pale robes draw attention to the ring of attentive faces. The effect is vivid and direct.', [
    sp(0.601, 0.427, 0.08, 'The raja', 'Seated cross legged in rose, he raises one hand on the painted page.'),
    sp(0.165, 0.501, 0.09, 'Courtiers', 'Men in white turbans sit with their hands joined within the whole picture.'),
    sp(0.896, 0.668, 0.08, 'Attendants', 'More figures crowd the right side of the dais in this painted scene.'),
], ['Cleveland Museum of Art: Raja Sansar Chand and Courtiers', 'https://clevelandart.org/art/1986.63'])
A('CMA314459', 'The Goddess Mangala', 'A four armed goddess sits on a lotus with a sword, discus, bowl and shield, a tiger at her side.\nThis page of about 1660 from Ajmer belongs to a series of forms of the Devi. The dark green ground and banana trees make the bright figures glow. The scene rewards a slow look.', [
    sp(0.378, 0.417, 0.07, 'Face', 'A crowned profile with flowers looks toward the right on the painted page.'),
    sp(0.366, 0.71, 0.1, 'Lotus seat', 'Pink petals form a rounded throne beneath the goddess within the whole picture.'),
    sp(0.756, 0.793, 0.09, 'Tiger', 'The striped mount opens its mouth beside the lotus in this painted scene.'),
], ['Cleveland Museum of Art: The Goddess Mangala', 'https://clevelandart.org/art/2018.154'])
A('CMA146204', 'Two Warriors Ride from Dvaraka', "Two riders gallop across rolling green hills dotted with round bushes and slender trees.\nThis page from the Large Basohli Bhagavata Purana shows Akrura and Kritavarma fleeing Krishna's city late in the story. The open landscape makes their flight feel swift and lonely. The mood is calm and clear.", [
    sp(0.495, 0.564, 0.07, 'Lead rider', 'A man in white on a tan horse looks ahead.'),
    sp(0.572, 0.440, 0.07, 'Second rider', 'His companion follows on a darker mount on the painted page.'),
    sp(0.244, 0.176, 0.1, 'Tree line', 'A row of dark cypresses closes the far hills within the whole picture.'),
], ['Cleveland Museum of Art: Two Warriors Ride from Dvaraka', 'https://clevelandart.org/art/1971.94'])

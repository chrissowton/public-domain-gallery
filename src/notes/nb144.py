# Batch 144: a broad mix of northern European paintings.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url=None):
    if url is None: url = 'https://www.wikidata.org/wiki/' + i
    N[i] = dict(about=about, spots=spots, src=[[('Wikipedia: ' if 'wikipedia' in url else 'Wikidata: ') + title, url]])

A('Q19544603', 'The Woman with Dropsy', "An ailing woman sinks back in her chair as a kneeling girl holds her hand. Behind them a physician raises a flask to the light to judge what it shows.\nGerrit Dou, Rembrandt's first pupil, painted this in Leiden. His tiny, smooth brushwork made him one of the best paid Dutch painters of his day, and grand interiors like this were prized by collectors.", [
    sp(0.544, 0.49, 0.08, "The physician's flask", 'Held up against the window light, the glass is the clue on which the diagnosis depends.'),
    sp(0.476, 0.646, 0.09, 'The patient', 'Pale and listless, she lets the girl at her knee clasp her hand.'),
    sp(0.486, 0.386, 0.08, 'Brass chandelier', 'Each arm and highlight is painted with the minute care for which Dou was famous.'),
])
A('Q19689027', 'Hagar and the Angel', 'In a dim wilderness a white-robed angel appears beside Hagar, who kneels with her hands pressed to her face in grief.\nThe story comes from Genesis: cast out with her son, Hagar is told that help is at hand. Carel Fabritius, a gifted pupil of Rembrandt who died young in 1654, learned from his master how a single fall of light could carry a story.', [
    sp(0.491, 0.198, 0.09, "The angel's face", 'A soft glow surrounds the head and sets the messenger apart from the dark.'),
    sp(0.623, 0.553, 0.11, 'Hagar weeping', 'Bent over clasped hands, she has not yet taken in the comfort offered.'),
])
A('Q47087527', 'Hera Hiding from the Giants', "A woman in a rose-coloured dress lies beside still water among dark rocks and roots, a large parasol fallen behind her and her image mirrored below.\nThe subject is the goddess Hera in hiding while the gods battle the giants. Carel Fabritius painted it around 1643, during or soon after his training in Rembrandt's Amsterdam studio.", [
    sp(0.522, 0.751, 0.1, 'The hiding goddess', 'Stretched low by the water, she seems to hope she will not be noticed.'),
    sp(0.437, 0.616, 0.09, 'The parasol', 'Its pale spokes make a bright wheel against the shadows.'),
    sp(0.522, 0.897, 0.08, 'Reflection', 'The still pool repeats her shape below in broken, warm colour.'),
], 'https://nl.wikipedia.org/wiki/Hera_(Fabritius)')
A('Q24064149', 'Flowers with Two Lizards', 'A tall bouquet of iris, tulip and roses stands in a stone niche, while lizards, a bee and butterflies gather around it.\nRoelant Savery dated this to 1603. It is one of the two earliest surviving flower still lifes from the northern Netherlands. Such bouquets brought together blooms from different seasons that could never have been picked on the same day.', [
    sp(0.605, 0.288, 0.09, 'The flamed tulip', 'Red streaks over pale petals made tulips like this especially desirable.'),
    sp(0.88, 0.888, 0.08, 'A lizard', 'Small creatures on the ledge add movement and a sense of close study of nature.'),
    sp(0.192, 0.386, 0.09, 'Blue iris', 'Its ruffled petals form the coolest and largest shape in the bunch.'),
], 'https://en.wikipedia.org/wiki/Flowers_with_Two_Lizards')
A('Q27557223', 'Perseus Freeing Andromeda', 'Andromeda stands chained to a rock among shells and bones while Perseus sweeps down on a winged horse to fight the sea monster.\nJoachim Wtewael of Utrecht painted this in 1611. It shows the polished, twisting style called Mannerism: a gracefully posed nude, cool flesh tones and a foreground crowded with curiosities that collectors loved to study.', [
    sp(0.807, 0.157, 0.12, 'Perseus in flight', 'The hero and his horse tumble dramatically out of the clouds.'),
    sp(0.741, 0.49, 0.11, 'The sea monster', 'Coiled in the green water, it turns up to meet the attack.'),
    sp(0.101, 0.866, 0.07, 'Skull and shells', 'Remains of earlier victims lie among exotic shells painted with relish.'),
], 'https://en.wikipedia.org/wiki/Perseus_Freeing_Andromeda_(Wtewael)')
A('Q3605052', 'Adam and Eve', 'Adam and Eve stand on two tall panels, facing one another across the divide, each partly covered by leaves. Eve holds the fruit as the serpent twines nearby.\nHans Baldung Grien, the most imaginative follower of Dürer, returned to this story often. In his hands the moment of temptation becomes knowing and sensual, with animals watching from the shadows.', [
    sp(0.717, 0.136, 0.08, 'Eve', 'A steady face and slight smile give her an air of calm self-possession.'),
    sp(0.924, 0.271, 0.07, 'The fruit', 'The red apple in her raised hand marks the moment of choice.'),
    sp(0.624, 0.751, 0.09, 'Watching beast', 'A great cat lies at her feet, one of several creatures in the dark.'),
])
A('Q97669346', 'The Great Vanity', 'Gilded goblets, a lute, books, a globe, armour and a sword are ranged across a table, with a skull at the centre.\nSebastian Stoskopff of Strasbourg painted this in 1641. It is a vanitas, a reminder that wealth, learning, music and military glory all end with death. Each object is rendered with exact, quiet clarity.', [
    sp(0.498, 0.566, 0.08, 'The skull', 'Placed among books and music, it gives the whole collection its meaning.'),
    sp(0.854, 0.661, 0.09, 'Celestial globe', 'Figures of the constellations circle the sphere, a sign of human learning.'),
    sp(0.224, 0.593, 0.11, 'The lute', 'Turned on its face, the instrument lies silent among the other treasures.'),
])
A('Q98755065', 'Glasses in a Basket', "A woven basket brims with delicate wine glasses tumbled at angles, their rims and stems catching the light against a dark wall.\nSebastian Stoskopff specialised in such spare, hushed still lifes. Painting clear glass tested an artist's skill, and the fragile pile, with a broken piece on the table, hints at how easily fine things are lost.", [
    sp(0.478, 0.365, 0.14, 'Tangle of glass', 'Thin lines of white paint are enough to make each transparent vessel appear.'),
    sp(0.224, 0.694, 0.08, 'A broken piece', 'The fragment on the table warns how brittle this luxury is.'),
])
A('Q23008333', 'Self-Portrait at the Easel', 'A woman sits before a large canvas, palette and brushes in hand, and looks directly out at the viewer.\nMichaelina Wautier worked in Brussels and painted large history pictures, portraits and still lifes, a range rare for a woman of her time. Long forgotten and often credited to men, her work has recently been rediscovered. Her fine satin and lace present painting as a dignified profession.', [
    sp(0.345, 0.188, 0.09, 'The painter', 'Her level, direct gaze asserts quiet confidence in her own skill.'),
    sp(0.616, 0.532, 0.09, 'Palette and brushes', 'The working tools sit in her hand, held as proudly as any attribute.'),
    sp(0.868, 0.23, 0.1, 'The waiting canvas', 'Still bare, it stands for the work yet to come.'),
])
A('Q17324463', 'The Jolly Toper', 'A grinning man in a feathered cap tips up an empty jug to show that nothing is left, while pipes and tobacco lie on the table.\nJudith Leyster signed this lively picture in 1629, at about twenty. Its loose brushwork and sense of a passing moment show how closely she had studied the Haarlem manner of Frans Hals.', [
    sp(0.309, 0.282, 0.1, 'The broad grin', 'Flushed cheeks and narrowed eyes catch his merriment in the middle of a laugh.'),
    sp(0.827, 0.386, 0.09, 'The empty jug', 'Turned toward the viewer, it is the point of the joke.'),
    sp(0.088, 0.831, 0.07, 'Smoking things', 'A brazier, pipe and paper of tobacco make a small still life.'),
])
A('Q4869985', 'Battle between Carnival and Lent', 'Two ragged armies clash in a village, swinging kitchen tools and food instead of proper weapons, while one figure sprawls on the ground.\nThe mock battle sets the feasting of Carnival against the fasting of Lent, a favourite comic theme since Bruegel. Jan Miense Molenaer of Haarlem, married to the painter Judith Leyster, packs the oval with noise.', [
    sp(0.366, 0.306, 0.08, 'Kitchen weapons', 'A gridiron raised overhead shows that this war is fought with household things.'),
    sp(0.377, 0.829, 0.08, 'Fallen fighter', 'Sprawled on the earth, one combatant has had the worst of it.'),
])
A('Q17342294', 'The Cannon Shot', 'A warship lies on calm water with sails loosened as a burst of white smoke billows from a gun just fired.\nWillem van de Velde the Younger was the leading Dutch painter of the sea and later worked for the English crown. A single shot could signal departure, give a salute or call boats back, and here it breaks the stillness.', [
    sp(0.483, 0.751, 0.1, 'Gun smoke', 'The soft white cloud rolls across the water and dwarfs the small boats.'),
    sp(0.682, 0.397, 0.11, 'Loosened sails', 'Creamy canvas hangs in heavy folds against the pale, still sky.'),
])
A('Q22262418', 'Cat among Roosters', 'A striped cat arches and snarls over a small bird as roosters and hens flare their feathers and chicks scatter.\nJakob Bogdani, born in what is now Slovakia, trained abroad and settled in London, where he painted birds for wealthy patrons including Queen Anne. This picture of about 1706 to 1710 turns a farmyard into a tense drama.', [
    sp(0.224, 0.613, 0.09, 'The intruder', 'Ears flat and mouth open, the cat stands its ground.'),
    sp(0.61, 0.562, 0.11, "The cockerel's charge", 'Head lowered and ruff raised, the bird meets the threat.'),
    sp(0.447, 0.887, 0.07, 'Fleeing chicks', "The little pale birds hurry to get out of harm's way."),
], 'https://en.wikipedia.org/wiki/Cat_among_roosters')
A('Q22672240', 'Charles Townley in his Sculpture Gallery', "A collector sits with three friends in a room crammed with ancient marble statues, busts and reliefs, a dog dozing at his feet.\nJohan Zoffany, German born and working in Britain, gathered Townley's favourite pieces from around his London house into one imagined room. Townley's marbles later went to the British Museum.", [
    sp(0.835, 0.66, 0.07, 'The seated collector', 'Townley holds a book, at ease among the treasures he gathered in Italy.'),
    sp(0.155, 0.751, 0.11, 'The discus thrower and marbles', 'Ancient figures crowd the foreground as if they were company.'),
    sp(0.537, 0.245, 0.08, 'Great vase', 'A large carved urn presides from the top of the bookcase.'),
], 'https://en.wikipedia.org/wiki/Charles_Townley_in_His_Sculpture_Gallery')
A('Q18936876', 'The Sleepwalking Lady Macbeth', "Lady Macbeth strides out of the dark in her sleep, eyes staring, a torch in one hand and the other flung wide. A doctor and attendant cower behind.\nHenry Fuseli, a Swiss painter who made his career in London, loved Shakespeare's most feverish scenes. Theatrical gesture and harsh light turn guilt into a nightmare.", [
    sp(0.303, 0.261, 0.08, 'Staring eyes', 'Wide open yet unseeing, they convey a mind trapped by memory.'),
    sp(0.829, 0.292, 0.07, 'Outflung hand', 'The stiff gesture seems to push away something only she can see.'),
    sp(0.743, 0.543, 0.09, 'The witnesses', 'Huddled together in the shadow, two onlookers watch her in alarm.'),
])
A('Q18939074', 'Pandemonium', "A vast columned palace glows beside a river of fire, while a tiny armoured figure raises his arms on a rock.\nJohn Martin was famous for immense scenes of catastrophe. Pandemonium is the capital of the fallen angels in Milton's Paradise Lost, and the endless colonnades recall the grand buildings rising in nineteenth century London.", [
    sp(0.61, 0.416, 0.1, 'The endless palace', 'Row upon row of columns stretches away, built on a scale no human could manage.'),
    sp(0.736, 0.509, 0.08, 'Satan', 'Raising spear and shield on his crag, he summons his followers.'),
    sp(0.437, 0.817, 0.09, 'Rivers of fire', 'Streams of molten red supply the only strong light in this underworld.'),
])
A('Q1239316', 'Vesuvius in Eruption', 'A column of fire bursts from the volcano into a churning red sky, with lava running down the slopes and a pale moon at one side.\nJoseph Wright of Derby visited Naples in 1774 and painted the subject again and again from imagination and sketches. It combines scientific curiosity with the taste for awe-inspiring nature.', [
    sp(0.515, 0.399, 0.09, 'The blast', 'A white-hot jet at the centre throws light across the whole scene.'),
    sp(0.061, 0.611, 0.07, 'The quiet moon', 'Its cool glow contrasts with the violence of the eruption.'),
    sp(0.549, 0.736, 0.08, 'Lava on the slopes', 'Glowing streams of lava creep down the slopes toward the dark plain.'),
])
A('Q645120', 'Three Persons Viewing the Gladiator by Candlelight', 'Three men lean around a small copy of an ancient statue of a fighting gladiator, their faces lit by a hidden candle.\nJoseph Wright of Derby made candlelight his speciality. Here he shows connoisseurs studying and drawing a celebrated antique, a serious pursuit in the age of the Enlightenment. A drawing of the statue lies beside them.', [
    sp(0.346, 0.47, 0.11, 'The gladiator', 'The lunging cast catches the full light and seems almost alive.'),
    sp(0.539, 0.47, 0.09, 'Intent faces', 'Warm reflections model the absorbed expression of the man in red.'),
    sp(0.845, 0.397, 0.08, 'The drawing', 'A sheet behind them records the figure from another angle.'),
])
A('Q17030253', 'Vesuvius from Posillipo by Moonlight', 'Seen across the Bay of Naples, the volcano glows orange on the horizon while a full moon lights the clouds above a dark headland.\nJoseph Wright of Derby travelled to Italy in 1773 to 1775. He enjoyed setting two kinds of light against each other, here the cold silver of the moon and the hot glare of the eruption.', [
    sp(0.309, 0.207, 0.08, 'The moon', 'Ringed by bright cloud, it silvers the sky and water.'),
    sp(0.702, 0.637, 0.09, 'Distant eruption', 'Fire and smoke from the volcano colour the whole of the far shore.'),
    sp(0.893, 0.759, 0.07, 'Sailing boat', 'Its dark triangular sail stands out sharply against the lit bay.'),
])
A('Q18202267', 'Neubrandenburg in Flames', 'Smoke rises among the towers and roofs of a town while bands of light fan across a yellow and violet sky.\nCaspar David Friedrich painted this late in life. Neubrandenburg was home to his family, and the glow can be read as fire or as sunrise behind the church. The quiet fields add to the unsettling calm.', [
    sp(0.606, 0.414, 0.08, 'The church tower', 'It stands dark against the radiance, the fixed point of the town.'),
    sp(0.549, 0.343, 0.09, 'Fanning rays', 'Broad beams of light spread upward like a fan from behind the buildings.'),
    sp(0.421, 0.92, 0.08, 'Mounds in the field', 'Heaped shapes in the foreground hold the viewer at a distance.'),
])
A('Q1545495', 'The Port of Greifswald', "Masts and rigging rise from a still harbour under a sky shading from yellow to pale blue, with the town's towers faint in the mist.\nCaspar David Friedrich was born in Greifswald, a small Baltic port. He painted its harbour around 1819, turning an everyday waterfront into something hushed and meditative.", [
    sp(0.49, 0.511, 0.12, 'The tall ship', 'Its fine web of rigging is drawn against the glowing sky.'),
    sp(0.281, 0.595, 0.07, 'Town in the mist', 'The towers of the churches appear only as soft silhouettes through the haze.'),
    sp(0.455, 0.835, 0.08, 'Figures ashore', "Dark, quiet shapes look or work at the water's edge."),
])
A('Q1169612', 'The Reading Room', "Men crowd round a table under a single hanging lamp, buried in newspapers, frowning, squinting and reading over one another's shoulders.\nJohann Peter Hasenclever painted this in 1843, a time of strict censorship and political unrest in Germany. Reading rooms were places to follow events, and he observes the readers with sharp humour.", [
    sp(0.519, 0.26, 0.07, 'The lamp', 'Its cone of light gathers the company and leaves the walls in darkness.'),
    sp(0.386, 0.562, 0.09, 'The open newspaper', 'The broad sheet is the brightest thing on the table.'),
    sp(0.864, 0.577, 0.08, 'Absorbed reader', 'Spectacles and a pursed mouth show a reader in complete concentration.'),
])
A('Q1198247', 'The Intercepted Love Letter', 'A young man in an upper window lets down a letter on a thread to the window below, where a girl bends over her work beside an older woman.\nCarl Spitzweg of Munich was a largely self-taught painter of gentle comedy. Painted around 1860, this picture leaves the viewer to guess who will reach the note first.', [
    sp(0.462, 0.249, 0.07, 'The sender', 'Leaning out in a red cap, he watches the letter descend.'),
    sp(0.531, 0.516, 0.05, 'The letter', 'A small white square dangles just above the lower window.'),
    sp(0.469, 0.662, 0.09, 'The women below', 'Busy at their work, neither of the two has yet looked up.'),
], 'https://en.wikipedia.org/wiki/The_Intercepted_Love_Letter')
A('Q1257006', 'Three Women in Church', 'Three women of different ages sit in a carved pew. The youngest, in a plaid dress and white apron, bends over her prayer book.\nWilhelm Leibl lived among country people in Bavaria and painted them directly, without sentiment. He worked for years to capture every thread, wrinkle and grain of wood with an exactness that recalls Holbein.', [
    sp(0.668, 0.171, 0.09, 'The young woman', 'Her concentrated face under a small hat is painted with calm clarity.'),
    sp(0.259, 0.351, 0.08, 'Old hands and book', 'Worn and knotted fingers hold the pages of the book close.'),
    sp(0.466, 0.689, 0.11, 'Plaid and apron', 'The pattern of the cloth is followed fold by fold.'),
])
A('Q12899116', 'The Murder of Caesar', 'Senators in white togas press around Julius Caesar, seated in red, one kneeling as if to plead while others close in.\nKarl von Piloty of Munich was the leading German painter of dramatic history. He chose the instant before the blow, when the petition is a pretext and the conspirators are about to strike.', [
    sp(0.626, 0.439, 0.07, 'Caesar', 'Wreathed and wrapped in red, he is still unaware of the danger.'),
    sp(0.386, 0.537, 0.09, 'The petitioners', 'Bowed figures crowd in around the seat, holding him firmly in place.'),
    sp(0.773, 0.195, 0.07, 'A raised arm', 'Behind the chair, movement warns of the attack to come.'),
])
A('Q21668586', 'Shulamite and Mary', 'Under a painted arch, one woman nurses a child in a sunny Italian garden while another combs her hair in a quiet northern room.\nFranz Pforr, a founder of the Nazarene brotherhood, painted this for his friend Friedrich Overbeck. The two women stand for the ideal brides of their art, one Italian and one German.', [
    sp(0.194, 0.689, 0.08, 'Southern bride', 'Bathed in daylight with her child, she recalls an Italian Madonna.'),
    sp(0.731, 0.626, 0.08, 'Northern bride', 'Alone in a panelled chamber, she evokes old German painting.'),
    sp(0.498, 0.094, 0.07, 'The figure above', 'A small seated writer, usually identified as Saint John the Evangelist, presides over both scenes.'),
])
A('Q30005101', 'The Hussite Sermon', 'A preacher on a rocky mound raises a chalice high while soldiers and families kneel around him in a forest.\nKarl Friedrich Lessing painted this in 1836. The Hussites were Czech followers of Jan Hus who demanded that lay people receive the cup at communion. Viewers of the time read the scene in the light of their own religious quarrels.', [
    sp(0.428, 0.143, 0.07, 'The raised cup', 'The chalice is the sign of the movement and the highest point of the group.'),
    sp(0.508, 0.273, 0.11, 'The preacher', 'His white gown and outstretched arms blaze against the dark trees.'),
    sp(0.59, 0.694, 0.09, 'Armed listener', 'A kneeling knight shows that faith and war are joined here.'),
])
A('Q50119365', 'Gothic Cathedral by the Water', "A many-towered Gothic cathedral rises on a wooded rock above a river town, with boats and busy figures below.\nKarl Friedrich Schinkel, later Prussia's foremost architect, painted this in 1813, during the wars against Napoleon. The imagined building expressed hopes for a proud German nation rooted in its medieval past.", [
    sp(0.305, 0.245, 0.11, 'The spires', 'Open stone towers and sharp spires climb high into the bright sky.'),
    sp(0.712, 0.762, 0.08, 'Arched bridge', 'It leads the eye back toward a further part of the town.'),
    sp(0.305, 0.884, 0.09, 'Life on the quay', 'Boatmen and townspeople give a human scale to the great church.'),
])
A('Q1397010', 'Memory of Tivoli', 'A barefoot boy plucks a lute while a girl sits above him on a rock, lifting her face as if to sing, with a waterfall beyond.\nAnselm Feuerbach, a German painter who spent many years in Italy, painted this in Rome. The two peasant children become a dreamy, timeless image of music and the southern landscape.', [
    sp(0.347, 0.106, 0.08, 'The singer', 'Her raised head in profile is set calmly against the pale sky.'),
    sp(0.204, 0.553, 0.08, 'The lute', 'The pale rounded body of the instrument links the two.'),
    sp(0.864, 0.188, 0.08, 'Waterfall', 'The thin falling water seems to add its own sound to the music.'),
], 'https://en.wikipedia.org/wiki/Remembrance_of_Tivoli')
A('Q28791001', 'The Hunted Slaves', 'A man swings an axe to fend off savage dogs while a woman shelters behind him among tall reeds, a broken shackle still on his wrist.\nRichard Ansdell, a Liverpool painter known for animals, exhibited this in 1861 as the American Civil War began. It asks the viewer to side with people fleeing slavery.', [
    sp(0.62, 0.136, 0.07, 'The raised axe', 'The raised weapon marks the highest point of a desperate act of defence.'),
    sp(0.214, 0.238, 0.1, 'The pursuing dogs', 'Bared teeth and straining bodies make the danger feel close and immediate.'),
    sp(0.771, 0.219, 0.07, 'The woman', 'Her anxious look follows the fight as she keeps close behind him.'),
], 'https://en.wikipedia.org/wiki/The_Hunted_Slaves')
A('Q97453039', 'The Pipe of Freedom', 'A Black man in a red cloak calmly lights a clay pipe before a brick wall covered in torn posters.\nThomas Stuart Smith painted this in 1869. A notice of a slave sale has been pasted over with the Emancipation Proclamation, which declared people enslaved in the rebel states free. The Royal Academy did not accept it, and Smith showed it nearby.', [
    sp(0.444, 0.198, 0.09, 'A free man', 'Absorbed in his own pleasure, he holds himself with quiet dignity.'),
    sp(0.194, 0.073, 0.08, 'The posters', 'Old and new notices on the wall tell the story of abolition.'),
    sp(0.347, 0.417, 0.07, 'The pipe', 'The small act of lighting it gives the picture its title.'),
], 'https://en.wikipedia.org/wiki/The_Pipe_of_Freedom')
A('Q19826801', 'The Mill', 'Three women dance hand to hand by a mill pond at evening while a musician stands apart and pale bathers gather across the water.\nEdward Burne-Jones worked on this for twelve years, finishing in 1882. No story is told. Inspired by early Italian painting, he aimed for a mood like music, and modelled the dancers on women he knew.', [
    sp(0.342, 0.331, 0.14, 'The dancers', 'Their linked hands and long gowns form a slow, measured rhythm.'),
    sp(0.936, 0.331, 0.1, 'The musician', 'Set apart at the side, the figure provides the unheard tune.'),
    sp(0.254, 0.463, 0.07, 'Bathers', 'Small figures by the water open a second world in the distance.'),
], 'https://en.wikipedia.org/wiki/The_Mill_(Burne-Jones)')
A('Q25256917', 'La Ghirlandata', "A red-haired woman in green plays a harp hung with roses, while two young faces lean in from the upper corners.\nDante Gabriel Rossetti painted this in 1873 at Kelmscott. The model was Alexa Wilding, and the children's faces are based on May Morris. The title means the garlanded one. Flowers, music and dense foliage press close around her.", [
    sp(0.459, 0.292, 0.09, 'The harpist', "Large eyes and red lips hold the viewer's attention from the centre."),
    sp(0.264, 0.198, 0.08, 'Garland of roses', 'Pale blooms crown the instrument and give the work its name.'),
    sp(0.264, 0.772, 0.08, 'Fingers on strings', 'Her hand plucks softly at the strings near the lower edge.'),
])
A('Q132675434', 'Midsummer Eve', "A tall young woman stoops in a dark wood to gaze at a crowd of tiny fairies holding glowing lights around her feet.\nEdward Robert Hughes, who had assisted Holman Hunt, painted this in 1908. Midsummer was traditionally the night when the fairy world came closest, and Shakespeare's play had made it a favourite subject.", [
    sp(0.508, 0.282, 0.08, 'Looking down', 'She bends her wreathed head to gaze in wonder at the ground.'),
    sp(0.313, 0.877, 0.1, 'Fairy lights', 'Dozens of little lanterns spangle the darkness at her feet.'),
])
A('Q133251539', 'Madonna Pietra degli Scrovigni', "A young woman wreathed in flowers holds a flowering branch and a glass globe against a background of dark leaves and pale blossom.\nMarie Spartali Stillman, an artist who also posed for the Pre-Raphaelites, painted this in 1884. It takes its subject from Dante's poems about a lady as cold and unyielding as stone.", [
    sp(0.522, 0.371, 0.09, 'The lady', 'Her level, unsmiling gaze suits the stony heart of the poem.'),
    sp(0.544, 0.892, 0.07, 'The globe', 'A cool, hard sphere rests in her hand, reflecting a small world.'),
    sp(0.627, 0.125, 0.09, 'Blossom', 'A spray of small white flowers brightens the sombre greens around her.'),
])
A('Q97357845', 'Clytemnestra', 'A queen stands in a tall doorway, one hand holding back the curtain and the other resting on a great axe.\nJohn Collier shows Clytemnestra just after she has killed her husband Agamemnon, returned from Troy. From the Greek tragedy of Aeschylus he takes a woman who does not hide what she has done, but faces the world squarely.', [
    sp(0.513, 0.163, 0.07, 'Defiant face', 'She stares straight out without the least sign of remorse or fear.'),
    sp(0.294, 0.699, 0.08, 'The axe', 'Its blade rests by her feet, the only sign needed of the deed.'),
    sp(0.725, 0.23, 0.07, 'Drawn curtain', 'Pulling the hanging aside, she reveals herself and her deed to the city.'),
])
A('Q17582343', 'Lady Godiva', 'In a stone hall, a young woman in white stands on a fur rug with her hand to her breast, while a bearded man by the doorway turns to watch.\nEdmund Blair Leighton specialised in medieval romance. Legend says Godiva agreed to ride unclothed through Coventry to win relief from taxes for its people. He shows the moment of decision.', [
    sp(0.366, 0.433, 0.08, 'Godiva resolving', 'Her downcast, thoughtful face carries the weight of the choice.'),
    sp(0.783, 0.47, 0.09, 'Her husband', 'The earl lingers with his hounds, waiting to see whether she will accept.'),
])
A('Q119729807', "General Gordon's Last Stand", 'A uniformed officer stands calmly at the head of a stair as armed attackers surge up towards him.\nGeorge William Joy imagines the death of General Charles Gordon at Khartoum in 1885, when the forces of the Mahdi took the city. Painted in 1893, it shaped the British image of Gordon as a hero of empire.', [
    sp(0.284, 0.177, 0.08, 'Gordon', 'Upright and still above the crowd, he is presented as unafraid.'),
    sp(0.483, 0.438, 0.08, 'The first spear', 'A raised weapon marks the instant before the attack lands.'),
    sp(0.256, 0.835, 0.09, 'The attackers', 'The crowded figures and their weapons press upward toward him from below.'),
])
A('Q119144308', 'May Morning on Magdalen Tower', 'Choristers in white surplices sing on the roof of a college tower beneath a dawn sky streaked with pink, with flowers heaped at their feet.\nWilliam Holman Hunt records the Oxford custom of greeting the first of May with a hymn. He studied the sunrise from the tower itself and painted it with Pre-Raphaelite intensity.', [
    sp(0.407, 0.432, 0.08, 'The singers', 'Fresh young faces turn in different directions as they sing.'),
    sp(0.59, 0.892, 0.09, 'Spring flowers', 'Baskets and loose blooms scattered across the roof celebrate the season.'),
    sp(0.447, 0.122, 0.09, 'Dawn sky', 'Ripples of pink and blue cloud announce that the sun is rising.'),
])
A('Q119159355', 'Gala Day at Newlyn', 'A procession of children in white, with banners flying, winds up a sunlit Cornish street above a harbour full of boats.\nStanhope Forbes was the leading figure of the Newlyn School, artists who settled in the fishing village to paint outdoors. This work of 1907 shows a community on holiday, with broad patches of light and shade.', [
    sp(0.203, 0.596, 0.1, "The children's procession", 'White frocks and hats make a bright ribbon through the crowd.'),
    sp(0.458, 0.318, 0.08, 'Flags', 'Tall coloured banners lift above the heads and lead the eye downhill.'),
    sp(0.376, 0.808, 0.09, 'Onlookers', 'Dark figures in the foreground watch with their backs to the viewer.'),
])
A('Q119129947', 'Nightfall down the Thames', 'Masts and spars crowd a misty river under a pale moon that casts a long greenish shimmer on the water.\nJohn Atkinson Grimshaw of Leeds made moonlight his trademark. Here the working Port of London, with its ships and barges, becomes still and mysterious, the city only faintly visible behind.', [
    sp(0.458, 0.302, 0.06, 'The moon', 'A small pale disc supplies the light and colour of the scene.'),
    sp(0.254, 0.524, 0.1, 'Forest of masts', 'The masts of moored sailing ships rise in fine dark lines against the sky.'),
    sp(0.641, 0.73, 0.08, 'Barge', 'A low boat glides slowly across the path of light on the water.'),
])
A('Q28547967', "Fantasy Based on Goethe's Faust", "A pale girl in white rises above a great glass bowl while a grinning devil and a swarm of grotesque creatures crowd around her in the dark.\nTheodor von Holst, a London painter of Baltic German family, trained under the influence of Fuseli. This feverish picture of 1834 draws on Goethe's drama of a scholar who bargains with the devil.", [
    sp(0.426, 0.422, 0.08, 'The maiden', 'Still and bright in white, she stands for innocence in great peril.'),
    sp(0.203, 0.292, 0.08, 'The tempter', 'His sharp grin and red cap mark the diabolical guide.'),
    sp(0.234, 0.793, 0.11, 'The glass bowl', 'A luminous glass basin glows among the writhing shapes that surround it.'),
])
A('Q28555475', "The Midsummer Night's Fairies", "Inside a painted arch, Titania sleeps among fairies on a glowing bank while an armoured figure stands behind and tiny creatures confront a snail.\nRobert Huskisson painted this scene from Shakespeare's comedy in 1847, when fairy painting was in fashion. The sculpted frame is painted too, turning the picture into a small theatre.", [
    sp(0.315, 0.321, 0.08, "Titania's bower", 'The fairy queen and her company shine out of the deep blue night.'),
    sp(0.464, 0.718, 0.08, 'The snail', 'Huge beside the little attackers, it sets the fairy scale.'),
    sp(0.525, 0.321, 0.06, 'Armed guardian', 'A small helmeted figure stands keeping watch over the sleepers below.'),
])
A('Q28551493', 'Gordale Scar', "Sheer limestone cliffs close around a narrow gorge where a waterfall tumbles, with evening light catching the upper rim.\nJohn William Inchbold, a painter from Leeds admired by the Pre-Raphaelites' champion John Ruskin, studied rocks and plants closely. This Yorkshire ravine had attracted artists for its overwhelming height since the previous century.", [
    sp(0.401, 0.584, 0.08, 'The waterfall', 'A thin thread of white water breaks over the dark mass of rock.'),
    sp(0.808, 0.083, 0.07, 'Sunlit rim', 'Warm evening light just touches the top of the great cliff.'),
    sp(0.2, 0.866, 0.09, 'Deer', 'Small animals on the rough floor show the size of the gorge.'),
])
A('Q28554610', 'Spanish Landscape with Mountains', 'Rounded golden and red hills roll away in soft swelling shapes toward a jagged blue range, with spiky plants in front.\nDora Carrington, linked with the Bloomsbury circle, painted this around 1924 after visiting Spain. Smoothly simplified forms make the land seem almost like a living body, warm and strange.', [
    sp(0.264, 0.473, 0.1, 'The great hill', 'Its smooth, glowing dome rises in the middle and dominates the view.'),
    sp(0.516, 0.88, 0.09, 'Agave leaves', 'Sharp grey-green blades make a lively contrast with the soft slopes behind.'),
    sp(0.071, 0.841, 0.06, 'Travellers', 'A line of tiny figures moves along the path, giving a sense of scale.'),
])
A('Q28564709', 'Self-Portrait', 'A young man in a dark jacket and pink scarf turns his head to give the viewer a direct, searching look.\nIsaac Rosenberg studied at the Slade School in London and painted this in 1911. He is now remembered above all as one of the finest poets of the First World War, in which he was killed in 1918.', [
    sp(0.522, 0.261, 0.1, 'The gaze', 'Heavy-lidded eyes look out over the shoulder with a wary intensity.'),
    sp(0.453, 0.511, 0.08, 'Pink scarf', 'The one bright colour in the picture lifts the otherwise sober clothes.'),
])
A('Q28565983', 'Primrose Day', 'A girl sits sideways on a wooden chair, making up bunches of yellow primroses from a hat, beneath a portrait on the wall.\nPrimrose Day, the nineteenth of April, honoured the statesman Benjamin Disraeli, who died in 1881 and was said to love the flower. Frank Bramley, a Newlyn painter, shows the custom quietly in 1885.', [
    sp(0.341, 0.16, 0.07, 'The portrait', 'The framed likeness reminds the viewer whom the flowers honour.'),
    sp(0.367, 0.657, 0.07, 'Primroses', 'Fresh yellow blooms pass through her fingers as she sorts them.'),
    sp(0.421, 0.835, 0.08, 'The upturned hat', 'Turned over in her lap, it serves as a basket for the flowers.'),
])
A('Q28555528', 'Bank Holiday on Hampstead Heath', 'An old man with a white beard sits on the grass while a younger figure leans close beside him, newspapers spread at their feet.\nSydney Carline, later a war artist in the air force, painted this in 1915. Flat colours and simplified shapes show a modern taste, turning a holiday scene into something solemn and strange.', [
    sp(0.451, 0.282, 0.08, 'The old man', 'His mask-like face and square white beard look straight out ahead.'),
    sp(0.644, 0.449, 0.08, 'Confiding figure', 'Leaning in with a striped scarf, the companion seems to murmur.'),
    sp(0.601, 0.918, 0.08, 'Newspapers', 'Crumpled pages of newsprint lie discarded on the green grass.'),
])
A('Q119017695', "Lunardi's Balloon Ascending", "A striped balloon lifts into a wide sky above St George's Fields in London, while a huge crowd gazes, jostles and climbs on carts.\nVincenzo Lunardi made the first balloon flights in England in the 1780s and caused a sensation. Julius Caesar Ibbetson records the excitement with many lively small figures.", [
    sp(0.63, 0.238, 0.09, 'The balloon', 'It floats free in the sky, carrying its passenger high above the heads.'),
    sp(0.264, 0.531, 0.09, 'Masts and enclosure', 'The tall poles that held the balloon before launch now stand empty.'),
    sp(0.468, 0.889, 0.11, 'The crowd', 'Spectators of every sort press close together to get a better view.'),
])
A('Q27979523', 'Zerubbabel before Darius', 'A king sits high on a throne as a young man kneels to speak, while radiant figures appear in the clouds above.\nThe story comes from the apocryphal book of Esdras. Three guards debated what is strongest, and Zerubbabel won by praising women and then truth above all. Nikolaus Knüpfer of Utrecht stages it like theatre.', [
    sp(0.295, 0.321, 0.08, 'King Darius', 'Enthroned high above the court, the king judges the contest of wits.'),
    sp(0.667, 0.656, 0.07, 'Zerubbabel', 'Gesturing as he speaks, he makes his case before the whole court.'),
    sp(0.675, 0.214, 0.08, 'Truth revealed', 'A shining figure in the clouds embodies the winning answer.'),
], 'https://en.wikipedia.org/wiki/Zerubbabel_Before_Darius')
A('Q20735396', 'The Triumph of Cleopatra', "A gilded boat crowded with revellers glides to shore under red sails, with Cleopatra reclining beneath a canopy and cupids in the air.\nWilliam Etty drew on Plutarch and Shakespeare for the queen's arrival to meet Mark Antony. First shown in 1821, its many nude figures and rich colour made his name and drew criticism.", [
    sp(0.432, 0.47, 0.08, 'Cleopatra', 'Resting beneath the canopy, she is the calm centre of the bustle.'),
    sp(0.102, 0.286, 0.08, 'Cupids aloft', 'Winged children tumble through the air around the rigging and billowing sails.'),
    sp(0.82, 0.456, 0.09, 'Watching crowd', 'Figures on the quay strain and clamber over one another to see her.'),
], 'https://en.wikipedia.org/wiki/The_Triumph_of_Cleopatra')
A('Q119037124', 'Pandora Crowned by the Seasons', "Pandora stands on a cloud while winged and floating figures reach to set a wreath on her head, with other gods gathered round.\nIn Hesiod's telling, Pandora was the first woman, fashioned by the gods and given their gifts. William Etty, devoted to painting the nude, exhibited this in 1824, and the President of the Royal Academy bought it.", [
    sp(0.545, 0.258, 0.08, 'The crowning', 'A wreath of flowers is lowered gently toward her bowed head.'),
    sp(0.214, 0.554, 0.09, 'Venus and Cupid', 'The goddess of love sits close with her son and his bow.'),
    sp(0.803, 0.747, 0.09, 'The smith god', 'A crouching, powerful figure recalls Vulcan, the smith god who shaped her.'),
], 'https://en.wikipedia.org/wiki/Pandora_Crowned_by_the_Seasons')
A('Q52250453', 'The Murder of the Princes in the Tower', "Two boys sleep in each other's arms while two men lean over them holding a pillow and cloth, one in armour.\nJames Northcote painted this in 1786, taking the story as told in Shakespeare's Richard III. The young Edward the Fifth and his brother vanished in the Tower of London. Lamplight and red hangings heighten the dread.", [
    sp(0.256, 0.803, 0.08, 'The sleeping princes', 'Their peaceful faces make what is coming harder to bear.'),
    sp(0.512, 0.397, 0.08, 'The hesitating men', 'One of them peers down at the sleepers from under a steel helmet.'),
    sp(0.199, 0.918, 0.05, 'Prayer book', "Left lying on the bed, the book underlines the boys' piety and innocence."),
])
A('Q66817034', 'Dido Elizabeth Belle and Lady Elizabeth Murray', 'Two young women appear in a park. One in pink silk holds a book, while the other, in white with a feathered turban, carries fruit and touches her cheek.\nDavid Martin painted the cousins around 1778. Both were raised at Kenwood by Lord Mansfield, a judge whose rulings limited the slave trade. Showing a Black woman as family was very unusual.', [
    sp(0.183, 0.296, 0.08, 'Dido Belle', 'Smiling and apparently in motion, she engages the viewer directly and warmly.'),
    sp(0.6, 0.32, 0.08, 'Lady Elizabeth', 'She sits more formally and reaches out a hand toward her cousin.'),
    sp(0.625, 0.803, 0.06, 'The book', 'The open volume in her lap is a sign of her education.'),
], 'https://en.wikipedia.org/wiki/Dido_Elizabeth_Belle_and_Lady_Elizabeth_Murray')
A('Q21727956', 'Crossing the Berezina', "A vast snowbound plain seethes with soldiers, horses, wagons and smoke under a heavy sky.\nPeter von Hess, a Munich painter of battles, was commissioned by the Russian emperor to record the campaign of 1812. At the Berezina river Napoleon's retreating army struggled across with terrible losses. Thousands never reached the other side.", [
    sp(0.504, 0.501, 0.08, 'Gunfire', 'A pink burst of smoke above the crowd marks where fighting continues.'),
    sp(0.712, 0.36, 0.09, 'Burning horizon', 'Fires burning in the distance throw their colour up into the clouds.'),
    sp(0.529, 0.83, 0.1, 'The crush', 'Men, horses and abandoned vehicles are tangled in the snow.'),
])
A('Q10701584', 'Tre Kronor Castle', 'A great castle with towers and steep roofs rises behind a long wall, with small figures and carriages passing in front.\nGovert Camphuysen, a Dutch painter who worked in Sweden, shows the royal palace of Stockholm. The building burned down in 1697, so views like this are valuable records of how it looked.', [
    sp(0.539, 0.194, 0.1, 'The great tower', 'The round keep bore the three crowns that named the castle.'),
    sp(0.295, 0.426, 0.09, 'Turrets and gables', 'Roofs and turrets of many different dates crowd closely together.'),
    sp(0.549, 0.89, 0.1, 'Passers-by', 'Figures and a coach show everyday life below the walls.'),
])
A('Q17338051', 'Allegory of the Victory at Gibraltar', 'On a shore, figures in Dutch and Spanish dress pull at either end of a rope while others look on, with a naval battle raging behind.\nAdam Willaerts refers to the Dutch defeat of a Spanish fleet off Gibraltar in 1607. The tug of war turns politics into a picture puzzle that viewers of the time could enjoy decoding.', [
    sp(0.356, 0.61, 0.09, 'The tug of war', 'Two figures strain against each other, standing for the warring powers.'),
    sp(0.366, 0.328, 0.11, 'The sea battle', 'Crowded ships and clouds of gun smoke fill the whole of the bay.'),
    sp(0.671, 0.223, 0.09, 'The Rock', 'The great rocky headland tells the viewer exactly where the action happens.'),
])
A('Q17276214', 'Two Tortoises', "Two tortoises with domed, patterned shells meet head to head against a plain warm ground.\nAlbert Eckhout travelled to Dutch Brazil with Johan Maurits of Nassau and recorded its people, plants and animals. These are South American tortoises, studied with a naturalist's eye for every scale and plate. The study sets them out almost life-like and clear.", [
    sp(0.336, 0.496, 0.11, 'The shell', 'Yellow centres mark each of the ridged plates that cover the shell.'),
    sp(0.529, 0.54, 0.07, 'Face to face', 'The two heads nearly touch, giving the study a sense of drama.'),
])
A('Q20380797', 'Don Miguel de Castro', 'A man in a broad black hat with a red plume, white collar and richly patterned sleeves looks steadily at the viewer.\nDon Miguel de Castro was an envoy from the Kingdom of Kongo who travelled by way of Dutch Brazil to the Netherlands in the 1640s. The portrait shows an African diplomat in the dress of his rank.', [
    sp(0.537, 0.316, 0.09, 'The envoy', 'His composed and watchful face is painted with a strongly individual character.'),
    sp(0.521, 0.72, 0.09, 'Silver-worked sash', 'A heavy embroidered band across the chest signals his high status.'),
    sp(0.153, 0.344, 0.08, 'Red plume', 'The soft red feather adds a flourish of splendour behind the broad hat.'),
])
A('Q3873328', 'Vanitas', 'A tulip in a glass flask, a skull and an hourglass stand in a row on a stone ledge against black.\nPhilippe de Champaigne, born in Brussels, became a leading painter in France. With just three objects he sets out life, death and passing time. The severity suits his ties to the strict religious community of Port-Royal.', [
    sp(0.193, 0.279, 0.08, 'The tulip', 'Bright and costly, the striped flower will all too soon fade and fall.'),
    sp(0.492, 0.504, 0.11, 'The skull', 'It faces the viewer squarely and simply cannot be ignored or avoided.'),
    sp(0.82, 0.491, 0.09, 'The hourglass', 'Sand runs down as a measure of the time left.'),
])

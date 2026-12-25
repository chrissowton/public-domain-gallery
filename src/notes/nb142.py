# Batch 142: paintings from Tate.
M = 'https://www.tate.org.uk/art/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Tate: ' + title, M + slug]])

A('Q139830218', 'siberechts-a-view-from-richmond-hill-t15998', 'A View from Richmond Hill', 'The River Thames winds through broad meadows toward a hazy horizon, seen from high ground where a coach, riders and walkers make their way.\nSiberechts was a Flemish landscape painter who moved to England in the 1670s and painted country houses and wide prospects for English patrons. Dated 1677, this is an early panoramic view of a spot that later attracted many artists.', [
    sp(0.61, 0.613, 0.09, 'The winding Thames', "The river's curves lead the eye from the foot of the hill far into the flat distance."),
    sp(0.213, 0.828, 0.08, 'Coach and riders', "Small travellers on the road give life to the foreground and a measure of the landscape's size."),
])
A('Q18689500', 'dobson-endymion-porter-n01249', 'Endymion Porter', 'A courtier in a golden jerkin rests a gun against his arm as a boy offers him a hare and a dog looks up. A marble bust and carved figures stand behind.\nPorter served Charles I and helped him collect art. Dobson painted him around 1642 to 1645, during the Civil War, combining the look of a sportsman with signs of a love of the arts.', [
    sp(0.539, 0.292, 0.12, 'Porter', 'His weathered face and direct gaze sit above a lace collar, the focus of the whole design.'),
    sp(0.184, 0.125, 0.1, 'The marble bust', "Classical sculpture suggests learning and the sitter's interest in the arts."),
    sp(0.169, 0.76, 0.1, 'Boy, hare and dog', 'The game brought to him presents Porter as a successful hunter.'),
])
A('Q28564068', 'hogarth-ashley-cowper-with-his-wife-and-daughter-t00809', 'Ashley Cowper with his Wife and Daughter', 'In a shady park, a man with a tall staff pats a leaping greyhound while his wife, in white satin, turns to their little daughter.\nHogarth painted this in 1731, when he was making a name with small group portraits known as conversation pieces. Ashley Cowper was a lawyer and official, and an uncle of the poet William Cowper.', [
    sp(0.39, 0.346, 0.07, 'Ashley Cowper', 'Upright and elegant in dark coat, he stands as the head of the family.'),
    sp(0.699, 0.671, 0.08, 'Mother and child', 'The shared gesture between the seated woman and the girl gives the scene its warmth.'),
    sp(0.203, 0.678, 0.08, 'The greyhound', 'Reaching up to its master, the dog adds movement to a carefully posed group.'),
])
A('Q28547667', 'hogarth-portrait-of-george-osborne-later-john-ranby-jnr-t07121', 'George Osborne, later John Ranby', "A bright-eyed boy in a blue coat and red waistcoat looks out from a painted oval of carved stone, trimmed with flowers.\nThe child was a son of John Ranby, surgeon to George II and a friend of Hogarth, who painted the boy and his sister around 1748 to 1750. The fresh, direct handling shows Hogarth's gift for painting children.", [
    sp(0.492, 0.397, 0.13, "The boy's face", 'Rosy cheeks and a steady look make him seem close and alive.'),
    sp(0.703, 0.835, 0.09, 'The painted frame', 'Curling stonework, painted to look solid, makes the boy appear to sit behind a window.'),
])
A('Q28547868', 'stubbs-mares-and-foals-in-a-river-landscape-t00295', 'Mares and Foals in a River Landscape', 'Mares and their foals gather beneath an oak beside a calm river, the white horse standing out against the darker coats.\nStubbs had studied the anatomy of the horse in great detail, and aristocratic breeders prized his work. In the 1760s he painted several groups of mares and foals, arranging them with the measured grace of a classical frieze.', [
    sp(0.661, 0.551, 0.13, 'The white mare', 'Pale against the sky and water, it anchors the right side of the group.'),
    sp(0.254, 0.705, 0.11, 'A foal', 'The young horse, drawn close to its mother, gives the gathering its tenderness.'),
])
A('Q28540578', 'turner-the-battle-of-trafalgar-as-seen-from-the-mizen-starboard-shrouds-of-the-victory-n00480', 'The Battle of Trafalgar from the Victory', 'Masts, sails and gun smoke crowd the scene, seen from high in the rigging of HMS Victory. Below, on the deck, men gather round the fallen Nelson.\nTurner began the picture soon after the battle of 1805, having sketched the Victory on its return and questioned those aboard. He exhibited it in 1806 and reworked it by 1808.', [
    sp(0.368, 0.826, 0.09, 'Nelson falls', 'Officers and marines cluster about the wounded admiral on the crowded deck.'),
    sp(0.396, 0.214, 0.12, 'Sails and rigging', 'The tall mast and torn canvas fill the upper half and convey the crush of ships.'),
])
A('Q28540695', 'turner-spithead-two-captured-danish-ships-entering-portsmouth-harbour-n00481', 'Spithead: Captured Danish Ships', 'Warships under sail ride a choppy sea off Portsmouth while small boats struggle in the foreground waves.\nThe ships had been seized after the British attack on Copenhagen in 1807, and Turner saw them brought in. He gave as much attention to the restless water and towering sky as to the event, finishing the picture by 1809.', [
    sp(0.722, 0.462, 0.13, 'The captured ship', 'Sunlit sails make the vessel the clearest form against the dark clouds.'),
    sp(0.213, 0.756, 0.08, 'Boatmen at work', 'A crowded small boat brings human effort into the heaving sea.'),
])
A('Q28548475', 'mulready-the-rattle-t01899', 'The Rattle', 'In a plain, dim room a young man kneels and holds up a rattle for a small child sitting on the floor among scattered cards.\nMulready, born in Ireland and trained in London, made his name with scenes of everyday life influenced by Dutch painting. He showed this one in 1808, early in his career.', [
    sp(0.386, 0.501, 0.09, 'The rattle', "Raised between the two, the toy holds the child's attention and links the pair."),
    sp(0.901, 0.234, 0.1, 'The stairway', 'Light from above picks out the wooden steps and opens up the small interior.'),
])
A('Q28549229', 'wright-a-view-of-catania-with-mount-etna-in-the-distance-t01278', 'Catania with Mount Etna', 'A white city lies across a dark field of hardened lava, with the snowy cone of Etna smoking gently behind it.\nJoseph Wright of Derby travelled in Italy from 1773 to 1775 and became fascinated by volcanoes. Here the calm evening sky and neat buildings contrast with the rough black rock, a reminder of what the mountain can do.', [
    sp(0.661, 0.368, 0.1, 'Etna smoking', 'A plume drifts from the summit across the pale sky.'),
    sp(0.63, 0.886, 0.07, 'Travellers on the lava', 'Tiny figures on the rough ground show the scale of the scene.'),
])
A('Q28549193', 'fildes-applicants-for-admission-to-a-casual-ward-t01227', 'Applicants for Admission to a Casual Ward', "On a cold night a line of poor people waits along a wall for tickets to a night's shelter. Families, old men and children huddle together.\nFildes first drew the subject for the magazine The Graphic in 1869 and exhibited a large painting in 1874. This later version returns to a scene that had moved the Victorian public.", [
    sp(0.234, 0.625, 0.1, 'A mother and children', 'Near the centre of attention, a woman holds a small child close while another stands beside her.'),
    sp(0.732, 0.625, 0.1, 'Waiting children', 'Thin, ragged youngsters make the hardship of the queue plain.'),
])
A('Q28549341', 'hughes-the-woodmans-child-t00176', "The Woodman's Child", 'A little girl sleeps in the grass among wild flowers while a squirrel and a robin keep watch nearby. Far behind, her parents work among felled trees.\nHughes painted this in 1860, working in the Pre-Raphaelite manner, with every leaf and blade given sharp attention and rich, glowing colour throughout the scene.', [
    sp(0.711, 0.648, 0.11, 'The sleeping child', 'Her flushed face and loose curls rest on a dark cloth at the heart of the picture.'),
    sp(0.285, 0.4, 0.07, 'The squirrel', 'It sits upright close by, quite unafraid of the little sleeper.'),
    sp(0.407, 0.097, 0.07, 'Parents at work', 'Small figures among the trees show why the child has been left to rest.'),
])
A('Q28551512', 'hunt-cornfield-at-ewell-t05468', 'Cornfield at Ewell', 'A field of golden corn rises to a band of deep blue sky, with sheaves stacked in the foreground and a lone reaper at work.\nHolman Hunt painted it in 1849, the year after helping to found the Pre-Raphaelite Brotherhood. He worked from nature in the open air, recording the strong colours of harvest with unusual freshness.', [
    sp(0.224, 0.399, 0.07, 'The reaper', 'A single figure in red bends among the corn and sets the scale of the field.'),
    sp(0.803, 0.812, 0.13, 'Stacked sheaves', 'Bundled stalks are painted closely and lead the eye into the view.'),
])
A('Q28554657', 'grimshaw-liverpool-quay-by-moonlight-t00902', 'Liverpool Quay by Moonlight', "Ships' masts rise on one side of a wet cobbled street, while lit shop windows glow on the other under a greenish night sky.\nJohn Atkinson Grimshaw, from Leeds and largely self-taught, became known for moonlit streets and docks. In this work of 1887 the gaslight and damp pavement turn a busy port into something quiet and atmospheric.", [
    sp(0.203, 0.442, 0.13, 'Masts on the quay', 'Fine dark rigging stands out sharply against the hazy green sky.'),
    sp(0.854, 0.762, 0.11, 'Lit shop fronts', 'Warm yellow windows and their reflections brighten the cool night.'),
])
A('Q28552412', 'hicks-womans-mission-companion-of-manhood-t00397', "Woman's Mission: Companion of Manhood", "A man covers his eyes in distress while his wife clings to his arm and looks up at him. A black-edged letter suggests news of a death.\nThis was the centre of a set of three pictures of 1863 showing woman's duties as mother, wife and daughter. It reflects a Victorian ideal of the wife as her husband's support.", [
    sp(0.247, 0.146, 0.08, 'A hidden face', 'The raised hand conveys a shock too great to show.'),
    sp(0.48, 0.292, 0.11, "The wife's gaze", 'Her upturned face and hands on his arm offer comfort.'),
    sp(0.434, 0.532, 0.06, 'The letter', 'The paper with its dark edge explains the sudden family drama.'),
])
A('Q28553193', 'solomon-waiting-for-the-verdict-t03614', 'Waiting for the Verdict', 'A family waits anxiously on a bench outside a courtroom. The old man bows his head, a young woman stares ahead and a child sleeps at her knee.\nSolomon painted this in 1857 along with a companion picture showing the acquittal. The pair told a modern story with strong feeling and became widely known through prints.', [
    sp(0.606, 0.459, 0.08, 'The young woman', 'Her tense, fixed look expresses the strain of not knowing.'),
    sp(0.803, 0.357, 0.09, 'The doorway', "Beyond it, the court where the family's fate is being decided."),
    sp(0.508, 0.74, 0.08, 'The sleeping child', 'Unaware of the trouble, the child adds to the pathos.'),
])
A('Q28563792', 'clausen-the-farmers-boy-t12867', "The Farmer's Boy", 'In a shadowy barn a young labourer pauses with a broad winnowing basket of grain and looks straight out.\nClausen was one of the leading British painters of farm work, influenced by French naturalism. By 1895, when this was painted, he was especially interested in the effects of light falling into dim interiors.', [
    sp(0.71, 0.198, 0.09, "The boy's face", 'Catching the light, his steady look gives the worker dignity.'),
    sp(0.287, 0.616, 0.17, 'The winnowing basket', 'Grain is tossed in the wide shallow tray to separate it from the chaff.'),
])
A('Q28552891', 'gainsborough-the-rev-john-chafy-playing-the-violoncello-in-a-landscape-t03895', 'The Rev. John Chafy Playing the Cello', 'A clergyman in black sits under a leaning tree with a cello between his knees, beside a stone monument and urn.\nGainsborough, who loved music, painted this around 1750 to 1752, when he was working in his native Suffolk on small portraits set in landscape. The outdoor setting is an imagined one, giving the amateur musician a poetic air.', [
    sp(0.332, 0.355, 0.09, 'The player', 'He looks out calmly at us, as if pausing between musical phrases.'),
    sp(0.396, 0.647, 0.14, 'The cello', 'The warm wood is the brightest colour against his dark coat.'),
])
A('Q28548520', 'wilson-rome-st-peters-and-the-vatican-from-the-janiculum-t01873', "Rome: St Peter's from the Janiculum", "Tall dark trees frame a wide view across Rome, with the dome of St Peter's and the Vatican lit softly beneath an open sky.\nRichard Wilson, a Welsh painter, lived in Italy during the 1750s and there turned from portraits to landscape. Painted around 1753, the view borrows the calm order of the French painter Claude.", [
    sp(0.226, 0.637, 0.07, "St Peter's dome", 'Small but unmistakable, the dome marks the heart of the city.'),
    sp(0.559, 0.852, 0.08, 'Figures in the foreground', 'Visitors resting by a fallen stone invite contemplation of the past.'),
])
A('Q28548591', 'devis-a-lady-in-blue-t01884', 'A Lady in Blue', 'A young woman in a shining blue dress sits beneath a tree holding an open music book, with a stringed instrument on the table beside her.\nArthur Devis specialised in small, neat portraits of the English gentry. In this picture of 1757 the music suggests accomplishment, and the crisp folds of satin show the care he gave to costume.', [
    sp(0.381, 0.209, 0.08, 'The sitter', 'Her poised head and level gaze express calm good breeding.'),
    sp(0.697, 0.553, 0.08, 'The instrument', 'Resting on the table, it speaks of her musical skill.'),
    sp(0.402, 0.626, 0.17, 'Blue satin', 'Light ripples over the wide skirts, the richest passage in the painting.'),
])
A('Q28555658', 'highmore-the-good-samaritan-t00076', 'The Good Samaritan', "A wounded man, stripped and bandaged, lies on the ground as a bearded traveller takes his arm to help him. Two others move away in the distance.\nThe story comes from the Gospel of Luke, in which a priest and a Levite pass by before a Samaritan stops. Highmore painted it in 1744, giving an English painter's answer to Italian religious art.", [
    sp(0.181, 0.401, 0.09, 'The injured man', 'His bandaged head and limp body show what he has suffered.'),
    sp(0.625, 0.47, 0.07, 'The helping hand', 'The clasp of hands is the moral centre of the story.'),
    sp(0.185, 0.188, 0.08, 'Those who passed by', 'Far off, the figures who did not stop go on their way.'),
])
A('Q28555659', 'lely-two-ladies-of-the-lake-family-t00058', 'Two Ladies of the Lake Family', 'Two women in rich satins sit side by side, one playing a guitar and the other resting a hand on her dress.\nPeter Lely, born to Dutch parents, became the leading portrait painter in England and was made court painter to Charles II. Painted around 1660, this wide canvas was enlarged from a single portrait to include the second sitter.', [
    sp(0.163, 0.644, 0.14, 'The guitar', 'Her fingers on the strings bring a sense of music and leisure.'),
    sp(0.742, 0.301, 0.1, 'The second sitter', 'Her direct look balances the movement of the player beside her.'),
])

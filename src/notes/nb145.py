# Batch 145: a broad mix of paintings, with sources.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, url):
    N[i] = dict(about=about, spots=spots, src=[['Wikipedia: ' + title, url]])

A('Q119119099', 'Applicants for Admission to a Casual Ward', 'Ragged men, women and children queue on a wet pavement in failing light, waiting for tickets that will buy one night in a workhouse ward.\nLuke Fildes showed this in 1874, developing a magazine engraving he had made five years earlier. The crowds at the Royal Academy were large: comfortable Londoners were being asked to look straight at the homeless.', [
    sp(0.244, 0.638, 0.1, 'The widow and child', 'Dressed in black, she shields her face while a small child clings on.'),
    sp(0.661, 0.419, 0.1, 'A sick infant', 'A parent holds a baby close against the cold among the waiting crowd.'),
    sp(0.938, 0.476, 0.08, 'The man at the end', 'A figure in red stands out, recalling an invalid soldier waiting with the rest.'),
], 'https://en.wikipedia.org/wiki/Applicants_for_Admission_to_a_Casual_Ward')
A('Q119071445', 'Cymon and Iphigenia', 'A young huntsman in a leopard skin leads a pale girl in white out of the woods, surrounded by her companions.\nJohn Everett Millais painted this at eighteen, taking the story from Dryden and ultimately Boccaccio, shortly before he helped found the Pre-Raphaelite Brotherhood. The Royal Academy turned it down, and he later disowned its soft, rich manner.', [
    sp(0.376, 0.325, 0.09, 'Iphigenia', 'She touches her fingers to her lips, shy and curious at once.'),
    sp(0.549, 0.15, 0.08, 'Cymon', 'His russet hair and red cloak make him the warmest figure in the group.'),
    sp(0.702, 0.775, 0.09, 'The hound', 'A shaggy grey dog pads beside its master, head lowered and tongue out.'),
], 'https://en.wikipedia.org/wiki/Cymon_and_Iphigenia_(Millais)')
A('Q119118192', 'The Moorish Proselytes of Archbishop Ximenes, Granada, 1500', "In a columned church, Archbishop Ximenes sits at the left while Muslim converts bow their heads to be baptised at a great stone font.\nEdwin Long painted the scene in 1873. After the fall of Granada the city's Muslims had been promised toleration, but that promise was soon overturned, and the reluctance on many faces tells the rest.", [
    sp(0.092, 0.521, 0.09, 'The archbishop', 'Seated in rich vestments, he watches the ceremony with a hard, fixed expression.'),
    sp(0.407, 0.625, 0.1, 'The font', 'A broad stone basin receives each bowed head in turn.'),
    sp(0.742, 0.744, 0.1, 'Waiting converts', 'Kneeling and crouching, they show little joy at what is about to happen.'),
], 'https://en.wikipedia.org/wiki/The_Moorish_Proselytes_of_Archbishop_Ximenes,_Granada,_1500')
A('Q119137942', 'Anno Domini', 'A procession of Egyptian worshippers carrying sacred objects meets a quiet family travelling the other way with a donkey.\nEdwin Long painted this huge canvas in 1883 and exhibited it on its own in Bond Street, where crowds paid to see it. The Holy Family, fleeing into Egypt, pass by the old gods without a glance.', [
    sp(0.6, 0.39, 0.12, 'The Holy Family', 'Mary cradles the child on the donkey while Joseph walks alongside.'),
    sp(0.142, 0.781, 0.1, 'Seated women', 'Figures on the ground display wares and idols as the travellers approach.'),
    sp(0.234, 0.164, 0.1, 'Temple gateway', 'Massive sloping towers set the scene firmly in ancient Egypt.'),
], 'https://en.wikipedia.org/wiki/Anno_Domini_(painting)')
A('Q119135868', 'Prince Arthur and Hubert', "A fair boy in white clings to a hooded man in black, looking up into a troubled face.\nThe scene comes from Shakespeare's King John: Hubert has orders to blind the young prince Arthur, and Arthur is pleading with him. William Frederick Yeames, painting in 1882, chooses the moment when the jailer wavers and nothing has yet been done.", [
    sp(0.354, 0.397, 0.08, "Arthur's appeal", "The boy's wide eyes search his jailer's face for any sign of pity."),
    sp(0.657, 0.334, 0.09, 'Hubert', 'Under the dark hood his brow is knotted with doubt.'),
    sp(0.826, 0.877, 0.1, 'The ropes', 'Lying ready on the floor, they show what was meant to happen.'),
], 'https://en.wikipedia.org/wiki/Prince_Arthur_and_Hubert')
A('Q119085119', 'On the Road from Waterloo to Paris', 'Napoleon sits hunched by a cottage fire, lost in thought, while a peasant family watches him from a few paces away.\nMarcus Stone painted this imagined halt in 1863. Defeated at Waterloo, the emperor has left his army behind and is heading for Paris, where he would soon give up his throne for the last time.', [
    sp(0.305, 0.534, 0.09, 'Napoleon', 'Still in uniform, he stares into the fire with his hands clasped.'),
    sp(0.763, 0.337, 0.09, 'Mother and baby', 'Holding her child close, she gazes at the unexpected guest with concern.'),
    sp(0.6, 0.562, 0.08, 'The boy', 'He stands very still, unsure what to make of the visitor.'),
], 'https://en.wikipedia.org/wiki/On_the_Road_from_Waterloo_to_Paris')
A('Q15368812', 'Feast of Herod with the Beheading of Saint John the Baptist', "A crowded banquet stretches across nearly ten metres of canvas, packed with guests in the dress of the seventeenth century.\nBartholomeus Strobel, working in Silesia during the Thirty Years War, gave many of the diners the faces of real people. The Baptist's death, shown at the right, may be a plea on behalf of a country ravaged by fighting.", [
    sp(0.356, 0.647, 0.14, 'The banquet', 'Courtiers in ruffs and satins crowd round tables laden with dishes.'),
    sp(0.938, 0.787, 0.14, 'The executed saint', "At the far right the Baptist's body shows the price of the entertainment."),
    sp(0.081, 0.539, 0.14, 'Soldiers and nobles', 'Armour, plumes and sashes recall the war going on around the painter.'),
], 'https://en.wikipedia.org/wiki/Feast_of_Herod_with_the_Beheading_of_St_John_the_Baptist')
A('Q4462828', 'The Ages and Death', 'A young woman, an old woman and a skeletal figure of Death stand linked together, with a sleeping baby at their feet.\nHans Baldung returned again and again to the theme of passing beauty. Here Death holds an hourglass and grips the old woman, who in turn draws the young one along: nobody in the chain can step out of it.', [
    sp(0.777, 0.209, 0.14, 'Death with the hourglass', 'His upraised glass shows that the time allowed is running out.'),
    sp(0.509, 0.261, 0.13, 'The old woman', "She plucks at the younger woman's drapery and pulls her onward."),
    sp(0.75, 0.866, 0.14, 'The sleeping child', "Life's beginning lies on the bare ground, unaware of what follows."),
], 'https://en.wikipedia.org/wiki/The_Ages_and_Death')
A('Q5416129', 'Eve, the Serpent and Death', "Eve stands pale against a black forest, while a decaying man grips her arm and a serpent coils round the tree to bite his wrist.\nBaldung turns the Fall into something unsettling. The dead figure is often read as Adam, now become Death itself, and Eve's sidelong smile suggests she knows very well what she is doing.", [
    sp(0.348, 0.209, 0.13, "Eve's glance", 'Lowered eyes and a faint smile make her complicit rather than innocent.'),
    sp(0.553, 0.449, 0.12, 'Bite and grasp', "The serpent's head closes on the wrist of the hand that holds Eve."),
    sp(0.452, 0.063, 0.1, 'The apple', 'High up, the rotting figure reaches for the forbidden fruit.'),
], 'https://en.wikipedia.org/wiki/Eve,_the_Serpent_and_Death')
A('Q40706278', 'Heracles and Antaeus', 'A bearded hero locks his arms around a pale giant and hoists him clear of the ground against a black backdrop.\nAntaeus drew strength from his mother the Earth and could not be beaten while he touched her. Hans Baldung, painting in 1531, shows the moment when Heracles has found the answer and is squeezing the life out of him.', [
    sp(0.19, 0.209, 0.13, "Antaeus' face", 'With head thrown back and mouth open, the giant is losing the struggle.'),
    sp(0.643, 0.313, 0.14, 'Heracles', "Crowned by the lion's skin, he concentrates all his strength into the hold."),
    sp(0.476, 0.833, 0.14, 'Feet off the ground', 'Lifted from the earth, the giant can no longer draw new strength.'),
], 'https://en.wikipedia.org/wiki/Hercules_and_Antaeus_(Hans_Baldung)')
A('Q97097631', 'Death and the Maiden', "A brown, ragged corpse seizes a naked young woman by the hair while she wrings her hands and weeps.\nThis small panel of 1517 is one of Hans Baldung's fiercest treatments of early death. The words above read Hie must du yn, meaning here you must go, and Death points down to the grave waiting at her feet.", [
    sp(0.201, 0.157, 0.14, 'Death', 'His grinning head presses close behind as he drags at her hair.'),
    sp(0.491, 0.167, 0.12, 'Her face', 'Reddened eyes turn upward as she pleads for a little more time.'),
    sp(0.112, 0.616, 0.09, 'The pointing hand', 'One bony finger directs her downward towards the waiting tomb.'),
], 'https://en.wikipedia.org/wiki/Death_and_the_Maiden_(Baldung)')
A('Q19872639', 'The Destroying Angel and Daemons of Evil Interrupting the Orgies of the Vicious and Intemperate', 'A winged angel sweeps through a classical temple as demons seize revellers, who scream, flee or lie senseless on the steps.\nWilliam Etty exhibited this in 1832, partly to answer critics who called his nudes indecent. The mass of bodies is as lavish as ever, but now it arrives wrapped in a moral about vice and its punishment.', [
    sp(0.539, 0.194, 0.11, 'The angel', 'Wings spread and arm raised, it bursts down from above the feast.'),
    sp(0.305, 0.71, 0.1, 'Panic', 'A figure twists away with arms flung up in terror.'),
    sp(0.478, 0.852, 0.1, 'The fallen', 'Bodies sprawl across the steps in the foreground, stunned or dead.'),
], 'https://en.wikipedia.org/wiki/The_Destroying_Angel_and_Daemons_of_Evil_Interrupting_the_Orgies_of_the_Vicious_and_Intemperate')
A('Q28041963', 'The Battle of Meanee', 'Redcoats charge with bayonets into a mass of Sindhi fighters, while an officer on horseback urges them on through the smoke.\nEdward Armitage painted the battle of February 1843, part of the British conquest of Sindh. Queen Victoria bought the picture, which celebrates the victory from the winning side and shows the cost mostly among their opponents.', [
    sp(0.254, 0.283, 0.09, 'The commander', 'General Charles Napier, mounted on horseback, waves his troops forward.'),
    sp(0.386, 0.614, 0.1, 'Hand to hand', 'Muskets, swords and shields clash at the centre of the fighting.'),
    sp(0.61, 0.866, 0.1, 'The white horse', 'A fallen rider and plunging horse lead the eye into the struggle.'),
], 'https://en.wikipedia.org/wiki/The_Battle_of_Meeanee')
A('Q28038344', 'The Penny Wedding', 'Dancers skip across the floor of a barn while a fiddler plays and guests of all ages look on.\nAt a penny wedding each guest paid towards the feast. David Wilkie painted this for the Prince Regent in 1818, dressing his Lowland Scots in the fashions of an earlier generation, a warm picture of customs that were already fading.', [
    sp(0.681, 0.667, 0.1, 'The reel', 'A man kicks up his heels as his partner holds out her skirt.'),
    sp(0.163, 0.5, 0.09, 'The fiddler', 'Raised above the crowd, he sets the pace for the whole room.'),
    sp(0.254, 0.773, 0.09, 'Tying a shoe', 'A young woman stoops to fasten her slipper before joining in.'),
], 'https://en.wikipedia.org/wiki/The_Penny_Wedding')
A('Q4014797', "The Physician's Visit", "A doctor takes the pulse of a languid woman who rests her head on her hand, in a room hung with fine pictures.\nJan Steen painted many such visits. Dutch viewers would have suspected that this patient's trouble was love or longing rather than fever, and Steen scatters small clues about the room for them to enjoy.", [
    sp(0.718, 0.511, 0.08, 'The patient', 'Propped on her hand, she looks more wistful than seriously ill.'),
    sp(0.499, 0.605, 0.08, 'Taking the pulse', "The doctor's fingers at her wrist are the centre of the scene."),
    sp(0.11, 0.908, 0.09, 'Boy with arrows', 'Playing on the floor, he hints that Cupid may be to blame.'),
], 'https://en.wikipedia.org/wiki/The_Physician%27s_Visit')
A('Q1856045', 'Wine is a Mocker', 'A well-dressed woman, helplessly drunk, is being loaded into a wheelbarrow outside an inn while neighbours grin.\nThe title comes from the biblical proverb that wine is a mocker, which appears above the door. Jan Steen, who knew taverns as a keeper of one, shows that drink makes a fool of anyone, whatever their station.', [
    sp(0.437, 0.58, 0.1, 'The drunken woman', 'Slumped with eyes closed, she has no idea of the spectacle she makes.'),
    sp(0.732, 0.704, 0.08, 'Red stockings', 'Her outstretched legs draw every eye, including those of the helpers.'),
    sp(0.285, 0.84, 0.08, 'The dog', 'A little spaniel adds to the commotion in the street.'),
], 'https://en.wikipedia.org/wiki/Wine_is_a_Mocker')
A('Q29353421', 'The Bean Feast', "A household in high spirits crowds round the table for Twelfth Night, with a small boy standing on a bench wearing a paper crown.\nWhoever found the bean in the cake was king for the evening. In Jan Steen's version of 1668, fools, noise makers and a tipsy mother make sure that nobody stays solemn for long.", [
    sp(0.254, 0.403, 0.08, 'The little king', 'Crowned in paper, the child is offered a drink by one of his subjects.'),
    sp(0.386, 0.51, 0.1, 'The merry mother', 'Leaning back in her chair, she watches him with hazy pride.'),
    sp(0.763, 0.47, 0.09, 'The jester', 'A man in a striped costume plays up his part for the company.'),
], 'https://en.wikipedia.org/wiki/The_Bean_Feast')
A('Q17322404', 'Children Teaching a Cat to Dance', 'Children hold a kitten upright on the table and make it dance to the squeal of a pipe, while a dog barks below.\nJan Steen catches the whole uproar at its height. The cat is clearly unhappy and an old man at the window disapproves, but the young people are having far too much fun to care.', [
    sp(0.254, 0.428, 0.08, 'The unwilling dancer', 'Held up by its front paws, the cat protests loudly.'),
    sp(0.459, 0.083, 0.08, 'The disapproving neighbour', 'An old man leans in at the window to scold them.'),
    sp(0.435, 0.783, 0.1, 'The barking dog', 'With its head raised, it joins the din from beside the table.'),
], 'https://en.wikipedia.org/wiki/Children_Teaching_a_Cat_to_Dance')
A('Q5849319', 'Esther and Mordecai', "An old man leans forward, gesturing with one hand, while a richly dressed woman listens beside an open book.\nArent de Gelder, one of Rembrandt's last pupils, painted this in 1685. In the biblical story, Mordecai urges his cousin Queen Esther to risk her life to save their people; the painter makes it a quiet, urgent conversation.", [
    sp(0.334, 0.351, 0.1, 'Mordecai', 'His bent head and raised fingers show him pressing his case.'),
    sp(0.705, 0.234, 0.1, 'Esther', 'Veiled and jewelled, she listens with a grave, thoughtful look.'),
    sp(0.73, 0.822, 0.09, 'The open book', 'Its open pages lie on the red cloth between the two of them.'),
], 'https://en.wikipedia.org/wiki/Esther_and_Mordecai')
A('Q71828563', 'Supper at Emmaus', "Around a single candle, two travellers start back in amazement as the man opposite them breaks bread.\nMatthias Stom shows the instant in Luke's gospel when the disciples recognise the risen Christ. Working in Italy under the spell of Caravaggio, he lets darkness swallow everything except faces and hands caught by the flame.", [
    sp(0.501, 0.536, 0.04, 'The candle', 'One small flame on the table lights the whole company from below.'),
    sp(0.631, 0.481, 0.09, 'Raised hands', "A disciple's open palms express his sudden and complete astonishment."),
    sp(0.763, 0.342, 0.08, 'Christ', 'Calm in the midst of their surprise, he breaks the loaf.'),
], 'https://en.wikipedia.org/wiki/Supper_at_Emmaus_(Stom,_Grenoble)')
A('Q7766701', 'The Storm at Sea', 'Small ships heel and labour on dark green waves beneath a black sky, with birds wheeling over the water.\nThe panel has been given both to Pieter Bruegel the Elder and to Joos de Momper. A whale plays with a barrel thrown overboard, giving one crew time to escape, and a distant church offers hope of safety.', [
    sp(0.458, 0.743, 0.09, 'The struggling ship', 'Tossed between the swells, it carries the drama of the picture.'),
    sp(0.722, 0.757, 0.07, 'Whale and barrel', 'The sea creature turns aside to play, leaving the ship alone.'),
    sp(0.092, 0.35, 0.06, 'Church on the horizon', 'A tiny spire on the horizon stands for refuge beyond the storm.'),
], 'https://en.wikipedia.org/wiki/The_Storm_at_Sea')
A('Q101008723', 'Village at Full Moon', 'A full moon rises behind broken cloud over a village, where travellers and riders are still out on the road.\nJoos de Momper, a painter from Antwerp, sets cool moonlight against a warm glow on the other side of the scene. The small figures may have been added by Jan Brueghel the Elder, who often worked with him.', [
    sp(0.793, 0.163, 0.07, 'The moon', 'Its pale disc silvers the edges of the drifting broken clouds.'),
    sp(0.183, 0.439, 0.1, 'The warm glow', 'A second, fiery light picks out the buildings on the left.'),
    sp(0.569, 0.764, 0.08, 'Riders', 'Horsemen make their way toward the bridge in the half dark.'),
], 'https://en.wikipedia.org/wiki/Village_at_Full_Moon')
A('Q52254163', 'Law and Gospel', "A tree divides the panel in two. On one side Death and a devil drive a naked man toward the flames; on the other he is shown the crucified Christ.\nLucas Cranach devised this image in 1529 to set out Luther's teaching in pictures: the law condemns, while grace alone saves. Texts along the bottom spell out each half.", [
    sp(0.203, 0.612, 0.09, 'Driven to hell', 'Arms raised in terror, Adam flees from Death toward the fire.'),
    sp(0.651, 0.568, 0.08, 'John the Baptist', 'He points the man toward the cross as his one hope.'),
    sp(0.834, 0.117, 0.09, 'The risen Christ', 'Rising above the empty tomb, he shines in a golden cloud.'),
], 'https://en.wikipedia.org/wiki/Law_and_Grace_(Gotha)')
A('Q28555034', 'Lady Macbeth Seizing the Daggers', "Two ghostly figures meet in darkness: a man holds bloodied daggers at arm's length, and a woman rushes at him with a finger to her lips.\nHenry Fuseli knew Macbeth intimately, having translated it into German. In this late work of 1812 the murder of King Duncan has just been done, and only the glowing figures emerge from the black.", [
    sp(0.224, 0.343, 0.08, "Macbeth's horror", 'His staring eyes and rigid pose show a man appalled by himself.'),
    sp(0.407, 0.394, 0.08, 'The daggers', 'Still bloody, they are held out as though he cannot bear them.'),
    sp(0.549, 0.342, 0.09, 'Hush', 'Lady Macbeth signals for silence as she moves to take charge.'),
], 'https://en.wikipedia.org/wiki/Lady_Macbeth_Seizing_the_Daggers')
A('Q30128349', 'Joan of Arc Kissing the Sword of Deliverance', 'Joan of Arc presses her lips to the blade of a great sword, her long hair falling over a richly patterned robe.\nDante Gabriel Rossetti painted this in 1863 in dense reds and golds, filling every corner with ornament. The soldier saint is shown at prayer before an altar, rapt, rather than in the heat of battle.', [
    sp(0.667, 0.282, 0.07, 'The kiss', 'Lifted chin and parted lips turn the weapon into an object of devotion.'),
    sp(0.726, 0.574, 0.09, 'Clasped hands', 'Her strong fingers close tightly around the hilt of the sword.'),
    sp(0.881, 0.803, 0.07, 'White lilies', 'Flowers of purity, linked with France, rest at the edge.'),
], 'https://en.wikipedia.org/wiki/Joan_of_Arc_Kissing_the_Sword_of_Deliverance')
A('Q46419709', 'The Blue Bower', "A red-haired woman looks out from a wall of blue tiles and blossom as her fingers rest on the strings of a long instrument.\nThe sitter is Fanny Cornforth, Rossetti's model and lover. Painted in 1865, it tells no story at all: colour, pattern, flowers and a Japanese koto combine into something meant simply to be savoured.", [
    sp(0.497, 0.271, 0.11, 'Fanny Cornforth', 'Her level, heavy-lidded gaze holds the centre of the design.'),
    sp(0.273, 0.803, 0.09, 'The koto', 'She plucks idly at the strings of this Japanese musical instrument.'),
    sp(0.595, 0.95, 0.045, 'Cornflowers', "The blue blooms are a play on the model's surname."),
], 'https://en.wikipedia.org/wiki/The_Blue_Bower')
A('Q28796769', 'The Martyr of the Solway', 'A young woman with loose red hair stands chained to a rock, eyes lowered, as dark water rises behind her.\nMargaret Wilson was a Covenanter who refused to give up her Presbyterian faith and was drowned in the Solway Firth. John Everett Millais, painting in 1871, shows no executioners, only her quiet resolve as she waits for the tide.', [
    sp(0.497, 0.25, 0.11, 'Her face', 'Sorrow and quiet steadiness mingle in her face as she looks down.'),
    sp(0.562, 0.751, 0.09, 'The chain', 'Iron links across her waist show that she cannot escape.'),
    sp(0.196, 0.824, 0.1, 'The rising sea', 'Dark waves rising behind her bring the end steadily closer.'),
], 'https://en.wikipedia.org/wiki/The_Martyr_of_the_Solway')
A('Q4925439', "Blasting St Vincent's Rock, Clifton", 'Pale cliffs rise beside a calm river, where sailing boats drift and a puff of broken rock bursts from the heights.\nJohn Sell Cotman of Norwich painted this watercolour in 1830, when limestone was being blasted away to make room for the Clifton Suspension Bridge. It records a view of the Avon gorge just before it changed.', [
    sp(0.773, 0.274, 0.06, 'The blast', 'Rock flies from the cliff as the charge goes off.'),
    sp(0.681, 0.651, 0.08, 'Boat under sail', 'Its tall pale sail stands out clearly against the calm reflections.'),
    sp(0.895, 0.394, 0.1, 'Sunlit limestone', 'Warm washes of colour model the great rock face of the gorge.'),
], 'https://en.wikipedia.org/wiki/Blasting_St._Vincent%27s_Rock,_Clifton')
A('Q5302434', 'Dovedale by Moonlight', 'A river winds through a steep Derbyshire valley under a green-tinged sky, with a small full moon above the trees.\nJoseph Wright of Derby painted Dovedale several times, often pairing a day view with a night one. He admitted that he seldom studied moonlight directly, preferring to build the effect in the studio from memory and sketches.', [
    sp(0.642, 0.184, 0.05, 'The moon', 'A small bright disc lights the edges of the clouds.'),
    sp(0.173, 0.344, 0.1, 'Rock pinnacles', 'Sharp limestone towers rise steeply out of the dark wooded slope.'),
    sp(0.579, 0.876, 0.09, 'The shining river', 'Moonlight on the water leads the eye into the valley.'),
], 'https://en.wikipedia.org/wiki/Dovedale_by_Moonlight')
A('Q5794826', 'Cupid Untying the Zone of Venus', 'Venus reclines beneath a red curtain, shading her face with one arm, while little Cupid tugs at the sash below her breast.\nJoshua Reynolds first showed the composition in 1784 and painted further versions, one of them for the Russian prince Potemkin. The goddess was modelled on Emma Hart, later famous as Lady Hamilton.', [
    sp(0.645, 0.344, 0.1, 'A sly look', 'She peeps out from the shadow of her raised arm.'),
    sp(0.237, 0.626, 0.09, 'Cupid', 'Her small son concentrates hard on his piece of mischief.'),
    sp(0.553, 0.657, 0.08, 'The sash', 'The girdle of Venus, said to stir desire, is coming undone.'),
], 'https://en.wikipedia.org/wiki/Cupid_Untying_the_Zone_of_Venus')
A('Q29840005', 'The Souliot Women', "Women and children huddle on a mountain ledge, some pleading to the sky, others collapsed in despair.\nAry Scheffer shows the women of Souli in 1803, who threw themselves from the heights rather than be taken as slaves by Ali Pasha's troops. Painted during the Greek War of Independence, it spoke directly to European supporters of the Greek cause.", [
    sp(0.519, 0.41, 0.07, 'A raised arm', 'One woman reaches upward in appeal at the centre of the group.'),
    sp(0.722, 0.603, 0.09, 'Mother and child', 'She clasps her baby tightly while deciding its fate with her own.'),
    sp(0.305, 0.808, 0.1, 'Collapsed in grief', 'A woman lies face down on the bare rock, overcome.'),
], 'https://en.wikipedia.org/wiki/The_Women_of_Souli')
A('Q7728190', 'The Crossing Sweeper', 'A barefoot boy with a broom touches his cap to a young woman who lifts her skirts as she waits to cross a London street.\nCrossing sweepers cleared a path through mud and horse dung for a coin. William Powell Frith, painting in 1858, sets poverty and comfort side by side, and leaves open whether she means to notice him.', [
    sp(0.283, 0.449, 0.08, 'The sweeper', 'Deferential but insistent, he presses close in hope of a tip.'),
    sp(0.578, 0.23, 0.07, 'Looking past him', 'Her eyes are fixed somewhere else, and perhaps this is quite deliberate.'),
    sp(0.09, 0.824, 0.09, 'The broom', 'The broom is his one tool and the whole of his livelihood.'),
], 'https://en.wikipedia.org/wiki/The_Crossing_Sweeper')
A('Q59297189', "The Salon d'Or, Homburg", 'Fashionable men and women crowd round the gaming tables beneath chandeliers in a gilded room.\nWilliam Powell Frith painted the casino at Bad Homburg in 1871, and the Royal Academy had to put up a barrier to hold back the public. He includes himself and his wife among the onlookers, watching with disapproval.', [
    sp(0.585, 0.639, 0.14, 'The woman in grey', 'Turning from the table, she appears to have lost heavily.'),
    sp(0.285, 0.581, 0.14, 'The woman in red', 'Her bright red dress draws the eye into the packed crowd.'),
    sp(0.224, 0.151, 0.14, 'Chandeliers', 'Glittering lights emphasise the luxury that surrounds all the losses.'),
], 'https://en.wikipedia.org/wiki/Salon_d%27Or,_Homburg')
A('Q28551844', 'View of Heath Street by Night', 'Under a full moon and a green sky, wet pavements in Hampstead gleam as cabs and lone walkers pass by.\nJohn Atkinson Grimshaw made moonlit streets his speciality. He is best known for northern towns, but in this small picture of 1882 he turns the same hushed, damp atmosphere on a corner of London.', [
    sp(0.142, 0.195, 0.07, 'The moon', 'Its pale light seems to tint the whole evening sky green.'),
    sp(0.271, 0.585, 0.07, 'Street lamp', 'A small warm glow of gas answers the cold light above.'),
    sp(0.549, 0.81, 0.1, 'Wet pavement', 'Long reflections smear across the surface of the road after rain.'),
], 'https://en.wikipedia.org/wiki/View_of_Heath_Street_by_Night')
A('Q21401882', 'The Supper at Emmaus', 'Christ appears as a black silhouette against a blaze of hidden light, and the man across the table recoils in shock.\nRembrandt painted this small panel around 1628, when he was in his early twenties. Instead of a calm blessing he stages a jolt of recognition, using light and shadow to make the familiar gospel story strange.', [
    sp(0.854, 0.364, 0.09, 'The silhouette', 'Seen in profile against the glow, Christ is all the more mysterious.'),
    sp(0.488, 0.512, 0.08, 'The startled disciple', 'Wide eyes and a drawn back head register the shock.'),
    sp(0.183, 0.49, 0.07, 'The servant', 'Far behind, someone works by a second light, quite unaware.'),
], 'https://en.wikipedia.org/wiki/Supper_at_Emmaus_(Rembrandt,_Mus%C3%A9e_Jacquemart-Andr%C3%A9)')
A('Q99943072', 'Abishai before David', 'A knight in black armour kneels to offer a golden vessel to a bearded king in a long rose-red robe.\nKonrad Witz painted this around 1435 for a great altarpiece in Basel. Abishai and his companions had slipped through enemy lines to fetch David water from Bethlehem; the king, moved, poured it out as an offering to God.', [
    sp(0.277, 0.25, 0.09, 'King David', 'His raised hand hints at refusal of so costly a gift.'),
    sp(0.712, 0.449, 0.08, 'The golden cup', 'The precious vessel holds water won at the risk of three lives.'),
    sp(0.831, 0.511, 0.09, 'Abishai', "His gleaming armour shows the painter's delight in reflected light."),
], 'https://en.wikipedia.org/wiki/The_Knights_Abishai,_Sibbecai_and_Benaiah_bring_King_David_Water')

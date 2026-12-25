# Batch 129: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275837', '160-a-useless-moral-lesson', 'A Useless Moral Lesson', "A fashionably dressed young woman sits with a small box on her lap from which a bird is about to get free. An old woman raises a warning finger, but her words seem to go unheard.\nGodefridus Schalcken painted this around 1690. He was one of the Dutch fine painters, known for smooth and detailed work, and gave the picture a companion showing a doctor's visit.", [
    sp(0.36, 0.7, 0.09, 'The bird', 'A bird escaping its cage stood for lost virginity. Viewers of the time would have understood the point at once.'),
    sp(0.67, 0.36, 0.09, 'The warning', 'The raised finger cautions against the dangers of love. The lesson is useless because the pupil looks away and is barely listening.'),
])
A('Q17275932', '395-the-triumph-of-bacchus', 'The Triumph of Bacchus', 'Bacchus, god of wine, sits naked on a great barrel drawn by snarling big cats, amid a noisy crowd of drinkers, satyrs and children.\nNicolaes Moeyaert of Amsterdam painted this in 1624. He often arranged his history pictures like scenes in a play, with the figures strung across a shallow stage in front of the viewer.', [
    sp(0.71, 0.4, 0.09, 'The god of excess', 'Plump and at ease, Bacchus presides over the procession. He stood for fertility as well as for unrestrained pleasure.'),
    sp(0.8, 0.5, 0.09, 'A warning', 'A man in armour and an old sufferer from gout follow behind, suggesting that too much drink brings war and sickness.'),
])
A('Q17276260', '1091-allegory-of-summer', 'Allegory of Summer', 'Nude figures and winged children swirl in golden light around a round window, in which the figure of Summer rides a chariot through the harvest, holding sheaves of grain.\nNicolaes Berchem painted this around 1670. He painted the four seasons as pictures to hang above the doors of a house on the Herengracht in Amsterdam. The set was broken up in the late nineteenth century and has since been brought together again.', [
    sp(0.49, 0.2, 0.1, 'Fire', 'Each season is paired with one of the four elements. Summer has fire, shown by the flaming vessel at the top.'),
    sp(0.55, 0.47, 0.13, 'The harvest chariot', 'The personification of Summer advances past reapers and sheep, a small outdoor scene set inside a feigned frame.'),
])
A('Q83645431', '1220-allegory-of-spring', 'Allegory of Spring', 'Gods, women and winged children float on golden clouds around a round opening, where Spring drives past in a chariot under a fresh sky.\nNicolaes Berchem painted this around 1670. He painted the four seasons as pictures to hang above the doors of a house on the Herengracht in Amsterdam. Best known for sunlit Italian landscapes, he could also turn his hand to lively decorative allegory.', [
    sp(0.19, 0.36, 0.1, 'The sun god', 'A radiant young man with a lyre fills the left side, bringing light and warmth back after winter.'),
    sp(0.78, 0.34, 0.09, 'The crescent moon', 'Opposite the sun stands a woman crowned with a crescent, so that day and night frame the season.'),
    sp(0.5, 0.49, 0.12, 'Spring rides in', 'In each picture of the set a season travels in a chariot. Spring is linked with the element of air.'),
])
A('Q83645439', '1221-allegory-of-autumn', 'Allegory of Autumn', "Vines and fruit crowd around a round window, through which a triumphal wagon carries the god of wine as the personification of autumn.\nNicolaes Berchem painted this around 1670. He painted the four seasons as pictures to hang above the doors of a house on the Herengracht in Amsterdam. Each season was also matched with an element, and autumn's is earth.", [
    sp(0.5, 0.49, 0.13, 'Vintage procession', 'Revellers accompany the wagon. Autumn is the time when grapes are picked and pressed, so wine takes the place of honour.'),
    sp(0.77, 0.2, 0.09, 'Bunches of grapes', 'A nude woman lifts grapes high while winged children tumble with more of them, a picture of the earth at its most generous.'),
])
A('Q83645447', '1222-allegory-of-winter', 'Allegory of Winter', 'River gods, nymphs and children recline among streams of pouring water around a round view of a snowy landscape, where Winter rides in a wagon beside a fire.\nNicolaes Berchem painted this around 1670. He painted the four seasons as pictures to hang above the doors of a house on the Herengracht in Amsterdam. Here the season is joined to the element of water.', [
    sp(0.5, 0.48, 0.13, 'A cold ride', 'Inside the circle the sky is grey and the ground white. The smoking fire and muffled figures make the chill easy to feel.'),
    sp(0.82, 0.57, 0.09, 'River god', 'The bearded old man leans on his urn among reeds. Water flows from vessels like this all around the frame.'),
])
A('Q17276248', '1071-armida-binding-the-sleeping-rinaldo-with-flowers', 'Armida Binding the Sleeping Rinaldo with Flowers', "A knight in a blue cloak lies asleep in a glade while a woman leans over him with a garland, surrounded by a swarm of little cupids.\nWillem van Mieris of Leiden painted this in 1709. The story comes from Torquato Tasso's epic Jerusalem Delivered of 1581, a favourite with artists for generations. Like his father Frans, Van Mieris worked with an almost polished smoothness.", [
    sp(0.5, 0.4, 0.09, 'Armida', 'The sorceress came meaning to kill the sleeping man. Seeing his beauty, she fell in love instead and binds him with flowers.'),
    sp(0.21, 0.73, 0.1, 'Disarmed', "Cupids play with the knight's helmet and shield. Love has taken charge of the soldier's equipment while he sleeps."),
])
A('Q17276116', '855-st-barbara', 'St Barbara', 'Saint Barbara turns away in a jewelled headdress, dark green bodice and flowing red skirt, holding a long white feather, with a slender tower behind her.\nAn Antwerp painter known only as the Master of Frankfurt made this around 1510 to 1520, as one wing of an altarpiece. It entered the Dutch state collection of art recovered after the Nazi era.', [
    sp(0.85, 0.2, 0.09, 'The tower', 'Barbara was shut in a tower by her father when she became a Christian. It is the sign by which she is usually known.'),
    sp(0.72, 0.4, 0.11, 'A feather', 'According to the legend, the Christ Child gave her an ostrich feather in a vision. Its pale curve stands out against the stonework.'),
])
A('Q17276125', '866-portrait-of-a-man-aged-forty-four', 'Portrait of a Man, Aged Forty-Four', "A bearded man in a broad black hat, plain dark clothes and a simple white collar looks out from a painted oval.\nGovert Flinck painted this in 1637, a few years after leaving Rembrandt's studio. The sitter's dress was old-fashioned for the time, and he is thought to have been a Mennonite lay preacher.", [
    sp(0.49, 0.4, 0.11, 'Direct gaze', "The light falls on a ruddy, open face framed by hat and beard. Its closeness to Rembrandt's manner is striking."),
    sp(0.9, 0.62, 0.06, 'A false name', "The portrait was long taken for a Rembrandt. Flinck's signature had been removed and replaced with a forged one of his teacher."),
])
A('Q17276262', '1093-a-hunting-nymph-asleep', 'A Hunting Nymph, Asleep', 'A half-dressed huntress sleeps against a bank with her quiver beside her, unaware that two newcomers have appeared on the rocks above.\nDirck van der Lisse of The Hague painted this around 1640 to 1650. He specialised in gentle landscapes with figures from myth, a kind of picture that found favour at court.', [
    sp(0.61, 0.27, 0.1, 'Watch or leave', 'The pair above seem unsure whether to stay and stare or to slip quietly away, which adds a mildly erotic tension.'),
    sp(0.72, 0.82, 0.09, 'Hunting gear', 'The arrows and quiver lie within reach, explaining both who she is and why she is so tired.'),
])
A('Q28113751', '284-the-fall-of-phaeton', 'The Fall of Phaeton', "Gods gather on the clouds while below them nymphs, river gods and mortals suffer in the heat, and a runaway chariot crosses the sky.\nHans Rottenhammer painted this in 1604 on copper, a very smooth surface that suits fine detail and glowing colour. Phaeton had taken the sun god's chariot and lost control of the horses, scorching the earth.", [
    sp(0.66, 0.1, 0.08, 'The runaway chariot', 'Pale against the glowing sky, the horses bolt with their inexperienced driver, much too close to the world below.'),
    sp(0.22, 0.09, 0.08, 'The thunderbolt', 'Answering the plea of Mother Earth, the king of the gods raises his thunderbolt to strike Phaeton down and end the disaster.'),
    sp(0.88, 0.82, 0.09, 'Parched river god', 'A river god slumps beside his urn, holding his head. Rivers were drying up as the sun came near.'),
])

# Batch 143: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275778', '82-achilles-discovered-among-the-daughters-of-lycomedes', 'Achilles among the Daughters of Lycomedes', "Women in flowing silks gather round a chest of trinkets as one figure in white starts up and seizes a weapon. It is Achilles, hidden in women's dress to keep him from war.\nThe impulse to take up a sword gives him away. Lairesse painted this around 1680 in the light colours, smooth finish and even lighting then fashionable in Holland.", [
    sp(0.498, 0.336, 0.07, 'Achilles unmasked', 'The figure in white, hand raised to the head, betrays himself in the middle of the group.'),
    sp(0.437, 0.77, 0.07, 'The chest of gifts', 'Ornaments spill around the box in which a weapon was hidden as a test.'),
])
A('Q17275804', '119-portrait-of-amelie-elisabeth-of-hanau-muenzenberg', 'Amalie Elisabeth of Hanau-Münzenberg', "A young woman faces us in a dress heavy with gold embroidery, a tall lace collar framing her head, with pearls at her throat.\nJan van Ravesteyn, a leading portrait painter in The Hague, painted her in 1617, when Amalie Elisabeth was still a girl. She later became Landgravine of Hesse-Kassel and governed as regent during the Thirty Years' War.", [
    sp(0.546, 0.397, 0.12, 'The sitter', 'A calm, pale face looks out from a cloud of fair curls.'),
    sp(0.868, 0.438, 0.1, 'Lace collar', 'The intricate open lace is painted thread by thread against the dark ground.'),
    sp(0.645, 0.762, 0.09, 'Jewelled ornament', 'A large golden clasp crowns the richly worked, embroidered bodice.'),
])
A('Q28113798', '144-portrait-of-an-officer-possibly-adolf-van-meetkerken-d-1625', 'An Officer, possibly Adolf van Meetkerken', 'An officer in dark armour with an orange sash rests one hand on a sword, a plumed helmet beside him.\nThe sitter may be Adolf van Meetkerken. The portrait is one of a long series of officers from the workshop of Jan van Ravesteyn of The Hague, painted in the early 1610s. Orange was the colour of the Princes of Orange, who led the Dutch army.', [
    sp(0.43, 0.19, 0.09, 'The officer', 'A steady, sideways look above a lace collar gives him an air of command.'),
    sp(0.823, 0.292, 0.1, 'White plumes', 'The tall feathers on the helmet stand out vividly against the dark wall.'),
])
A('Q17275945', '420-portrait-of-daniel-de-hertaing-d-1626', 'Daniel de Hertaing', "Daniel de Hertaing stands three-quarter length in studded black armour, an orange sash across his chest and a helmet with coloured plumes at his side.\nPainted in 1612 by Jan van Ravesteyn and his studio, it belongs to a long series of officer portraits that once hung at the Prince of Orange's palace of Honselaarsdijk.", [
    sp(0.424, 0.167, 0.09, 'The sitter', 'His high forehead and pointed beard are modelled with care.'),
    sp(0.823, 0.292, 0.11, 'Plumed helmet', 'Orange, green and white feathers give the dark picture a burst of colour.'),
])
A('Q17275726', '16-theagenes-receiving-the-palm-of-honour-from-chariclea', 'Theagenes Honoured by Chariclea', 'A young man in golden armour kneels before a seated woman in blue, who rewards him with a palm, while a crowd looks on beneath a canopy.\nThe scene comes from an ancient Greek romance by Heliodorus, in which Theagenes wins a race and the priestess Chariclea presents the prize. Abraham Bloemaert of Utrecht painted it in 1626.', [
    sp(0.396, 0.695, 0.1, 'The kneeling victor', 'Theagenes bows low to accept the reward, his eyes on the woman who gives it.'),
    sp(0.722, 0.547, 0.1, 'Chariclea', 'Seated in deep blue, she leans forward with quiet grace.'),
    sp(0.081, 0.516, 0.08, 'The pointing man', 'A figure with a staff directs attention to the ceremony.'),
])
A('Q17276072', '783-triptych-with-the-virgin-and-child-john-the-evangelist-and-mary-magdalene', 'Virgin and Child with Saints', 'The Virgin sits with the Christ Child on her lap in the central panel, with Saint John the Evangelist and Mary Magdalene standing in the wings.\nJan Provoost was a painter active in Bruges in the early sixteenth century. A small hinged altarpiece like this, made around 1520, could be closed and was suited to private prayer.', [
    sp(0.498, 0.463, 0.09, 'Mother and Child', 'The Virgin bows her head tenderly over the infant on her lap.'),
    sp(0.185, 0.47, 0.08, 'Saint John', 'He holds a cup, his traditional sign, recalling a legend of poisoned wine.'),
    sp(0.815, 0.361, 0.08, 'Mary Magdalene', 'She carries the jar of ointment by which she is recognised.'),
])
A('Q17276237', '1056-banquet-still-life', 'Banquet Still Life', 'Ham, crab, peaches and grapes crowd a draped table around tall silver and gilt vessels.\nAbraham van Beijeren specialised in lavish banquet pieces with silver, fine glass and Chinese porcelain, painted after 1655 with a loose brush and closer attention to surfaces. He slipped a small image of himself at his easel into the reflection of the silver jug.', [
    sp(0.585, 0.342, 0.1, 'The silver jug', 'Its polished belly mirrors the room, including the painter at work.'),
    sp(0.183, 0.526, 0.08, 'Porcelain bowl', 'A blue and white Chinese dish heaped with fruit shows off imported luxury.'),
    sp(0.742, 0.489, 0.08, 'The crab', 'Its mottled shell rests on a gleaming silver plate at the table edge.'),
])
A('Q17323505', '1116-allegory-on-the-memory-of-stadholder-frederik-hendrik-1584-1647-with-a-portrait-of-his-widow-amalia-of-solms-braunfels-1602-1675', 'Allegory in Memory of Frederik Hendrik', "Amalia of Solms, in full mourning, sits beside the tomb of her husband, the stadholder Frederik Hendrik, attended by allegorical figures.\nShe ordered this large canvas from Govert Flinck for her palace of Huis ten Bosch, and he finished it in 1654, some years after her husband's death. Hope appears among her companions, with a sprig of orange blossom for the House of Orange.", [
    sp(0.751, 0.553, 0.11, 'The widow', 'Black veil and dress set Amalia apart, pale face turned to one side.'),
    sp(0.64, 0.146, 0.09, 'The tomb monument', 'Tall statues rise above the scene to commemorate the dead prince.'),
    sp(0.121, 0.449, 0.09, 'A radiant companion', 'An allegorical figure in golden draperies gestures upward towards the sky.'),
])
A('Q17276229', '1043-imaginary-landscape-with-st-john-on-patmos', 'Saint John on Patmos', 'A wide blue panorama of sea, harbour and fantastic peaks opens beneath a bright break in the sky. On a rock at the right, the small figure of Saint John sees a vision.\nHans Bol, born in Mechelen, painted it in 1564 in watercolour on cloth. Such large paintings were fragile and few survive.', [
    sp(0.874, 0.475, 0.08, 'The visionary', 'The apostle sits high on the crag, gazing towards the heavens.'),
    sp(0.508, 0.638, 0.11, 'The busy harbour', 'Ships and a city spread along the water far below.'),
    sp(0.325, 0.113, 0.07, 'The heavenly vision', 'In the clouds appears what John sees, described in the Book of Revelation.'),
])
A('Q17324016', '1210-the-drawing-lesson', 'The Drawing Lesson', 'By candlelight, a bearded master in a crown-like cap and a boy in a red beret study plaster casts and sculpture.\nJan ter Borch signed the work on one of the statues in 1634. The strong contrast of light and dark recalls Caravaggio, whose followers in Utrecht ter Borch probably saw while training there.', [
    sp(0.72, 0.521, 0.09, 'The pupil', 'The boy looks up from his paper, lit warmly from the hidden flame.'),
    sp(0.13, 0.57, 0.1, 'The casts', 'Sculptures, among them a seated boy drawing a thorn from his foot, serve as models.'),
])
A('Q17275974', '546-the-princes-of-orange-and-their-families-on-horseback-riding-out-from-the-buitenhof-the-hague', 'The Princes of Orange Riding Out', 'A procession of elegant riders leaves the Buitenhof in The Hague, with the Hofvijver lake and the old government buildings behind.\nThe riders are members of the House of Orange and their families. The work, painted around 1621 to 1622, is probably by Pauwels van Hillegaert, who specialised in battles and horsemen. The Mauritshuis had not yet been built.', [
    sp(0.407, 0.74, 0.1, 'The riders', 'Richly dressed horsemen on prancing mounts form the centre of the cavalcade.'),
    sp(0.823, 0.363, 0.11, 'The Binnenhof', 'Brick buildings and a square tower rise beside the water.'),
])

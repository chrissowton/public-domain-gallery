# Batch 121: ten paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q14577860', '1032-laughing-boy', 'Laughing Boy', """A child with tousled hair grins out of a small round panel, cheeks flushed and teeth showing. The head is turned a little, as if something has just caught his eye, and a rumpled white collar is dashed in below the chin.
Frans Hals painted this around 1625. It is not a portrait of a particular boy but a tronie, a study of a face and an expression. Hals painted several laughing children, some of them in series on the five senses, and the many copies show how popular they were. The Mauritshuis bought this one in 1968.""", [
    sp(0.45, 0.48, 0.09, 'One stroke for a nose', 'The paint went on quickly and directly, yet every touch is controlled. The bridge of the nose is built from a single, well placed stroke of white.'),
    sp(0.45, 0.6, 0.09, 'A hard thing to paint', 'Laughter is difficult to capture, and laughing faces are rare in painting. A laugh this broad does not appear in the portraits Hals made for paying sitters.'),
])
A('Q17275817', '137-cows-reflected-in-the-water', 'Cows Reflected in the Water', """It is a warm summer day in the Dutch countryside. Cattle drink and stand in the shallows, sheep lie on the bank under willows, a woman milks near the farmhouse and, far off, people enjoy the water.
Paulus Potter signed this panel in 1648, when he was in his early twenties. He made farm animals the true subject of his pictures and painted them with close attention, at a time when they were usually minor details in a landscape. He died in 1654, aged only twenty-eight.""", [
    sp(0.47, 0.9, 0.08, 'The reflected cow', 'Potter clearly enjoyed playing with the mirror image on the pond. The effect is so striking that the painting has the Dutch nickname of the reflected cow.'),
    sp(0.64, 0.77, 0.08, 'Out of scale', 'Each animal is carefully observed, but their sizes do not quite agree, and a sheep looks too large beside the drinking cow. Potter probably studied them separately and then combined them.'),
])
A('Q17275849', '176-the-messenger-known-as-the-unwelcome-news', "The Messenger, known as 'The Unwelcome News'", """In a dim room a young messenger in blue stands before a seated soldier. A young woman leans lovingly against the man, who turns his attention to the visitor while her pink satin skirt spreads across the floor.
Gerard ter Borch dated this panel 1653. The letter being delivered may be a summons back to the front, which would part the couple, and the picture's familiar nickname comes from that reading. Ter Borch was admired for quiet scenes of people caught up in their own concerns, seemingly unaware of being watched.""", [
    sp(0.31, 0.6, 0.09, 'The messenger', 'The trumpet slung at the young man\'s side marks him as a military trumpeter. Trumpeters often carried letters and messages for officers, so his arrival could mean orders.'),
    sp(0.78, 0.86, 0.09, 'Satin', 'Ter Borch was famous for the way he painted materials. The sheen and sharp folds of satin became something of a speciality that other painters tried to match.'),
])
A('Q17276080', '797-woman-writing-a-letter', 'Woman Writing a Letter', """A young woman bends over a sheet of paper, quill in hand, wholly absorbed. She has pushed back the heavy patterned cloth to make room on the bare table, and the curtains of a bed rise in the shadows behind her.
Gerard ter Borch painted this around 1655. It was the first of a whole series of letter scenes and set an example that other painters followed, Vermeer among them. Very little happens, and nothing reveals what she is writing or to whom, so the story is left to the imagination.""", [
    sp(0.23, 0.67, 0.07, 'Writing things', 'A softly gleaming pewter inkstand waits at her side. Writing a letter was becoming a fashionable accomplishment in the Dutch Republic, where literacy was unusually widespread.'),
    sp(0.17, 0.85, 0.1, 'A table carpet', 'Costly carpets imported from the East were too precious to walk on, so well-off households spread them over tables. This one has been folded back to protect it from ink.'),
])
A('Q17275761', '58-the-tomb-of-william-the-silent-in-the-nieuwe-kerk-in-delft', 'The Tomb of William the Silent in the Nieuwe Kerk in Delft', """Tall white columns soar above a tiled floor in the New Church at Delft. Small groups of visitors pause before an ornate marble monument, half hidden by the great pillar in front of it.
Gerard Houckgeest signed and dated this panel in 1651. The monument is the tomb of William of Orange, leader of the revolt against Spain and honoured as father of the fatherland. Houckgeest changed the painting of church interiors: instead of looking straight down or across the building, he took a slanting view that feels natural and almost chance.""", [
    sp(0.64, 0.74, 0.09, 'A national shrine', 'William the Silent was assassinated in Delft in 1584. His tomb, designed by Hendrick de Keyser, became a place of pilgrimage for Dutch patriots and a popular subject for painters.'),
    sp(0.46, 0.83, 0.07, 'Graffiti', 'The white column carries scribbles and drawings, painted as faithfully as the architecture. Dutch churches were busy public places where people strolled, talked and sometimes left their marks.'),
])
A('Q9367602', '966-the-liberation-of-peter', 'The Liberation of Peter', """An angel bends close to an old man and wakes him, pointing upward to show who has sent this help. Saint Peter starts in alarm and clasps his hands, the chain of his prison still hanging from his wrists.
Hendrick ter Brugghen signed and dated the canvas in 1624. He had spent years in Italy and seen the work of Caravaggio in Rome. From it he took the strong contrast of light and shade, the expressive faces and the habit of pushing large figures right up to the viewer. He was one of the leading Utrecht followers of that style.""", [
    sp(0.82, 0.14, 0.08, 'Sent from above', 'In the Acts of the Apostles, King Herod had Peter imprisoned and bound with two chains. An angel came at night, the chains fell away and Peter walked free.'),
    sp(0.75, 0.87, 0.08, 'Chains', 'At first Peter did not believe the rescue was real and thought he was seeing a vision. Only when he stood alone in the street did he understand.'),
])
A('Q17276192', '915-view-of-itamaraca-island-in-brazil', 'View of Itamaracá Island in Brazil', """Under a huge sky, a few figures and horses stand on a sandy shore. Across a broad stretch of water lies the long, low, wooded island of Itamaracá, off the north-east coast of Brazil.
Frans Post painted this in 1637, soon after arriving in Brazil with Johan Maurits, governor of the Dutch colony there. It is Post's earliest known painting and the first painting of Brazil by a European artist. It was presumably among the gifts Johan Maurits sent to Louis XIV in 1679. The Rijksmuseum bought it in 1879 and lends it to the Mauritshuis.""", [
    sp(0.6, 0.78, 0.1, 'Who is standing here', 'The group includes two Portuguese and two enslaved Africans. Their presence shows how rank in the colony was tied to skin colour, something Post records without apparently intending a comment.'),
    sp(0.33, 0.6, 0.09, 'An idyllic colony', 'Enslaved Africans did the hard and dangerous work of the sugar plantations and mills. The calm views Post painted show very little of that reality and present a peaceful land.'),
])
A('Q17276267', '1099-vase-of-flowers', 'Vase of Flowers', """Tulips, lilies, roses, an iris and a poppy burst from a glass vase on a stone ledge, mixed with ears of grain, berries and fruit. Stems curl and spill over the edge against a dark background.
Jan Davidsz de Heem painted this around 1670. Beside the stiff, orderly bouquets of the early seventeenth century it is a floral explosion. De Heem was the most influential flower painter of his day. He worked for long periods in Antwerp, where he absorbed the exuberance of southern Netherlandish painting.""", [
    sp(0.48, 0.76, 0.08, 'A window in the glass', 'The curve of the vase reflects the studio window, with a cloudy sky beyond it and objects standing on the sill, a world outside the picture.'),
    sp(0.58, 0.94, 0.06, 'Visitors', 'A dozen different insects crawl and flutter around the bouquet. Among them is the bristly caterpillar of a tussock moth, painted as precisely as the petals.'),
])
A('Q17275827', '149-tronie-of-a-man-with-a-feathered-beret', "'Tronie' of a Man with a Feathered Beret", """A man twists round to look over his shoulder, lips slightly parted. He wears a feathered beret, a cloak embroidered with gold and a metal gorget, and strong light falls across his face.
Rembrandt painted this between about 1635 and 1640. It is a tronie, a character study rather than a commissioned portrait. The old-fashioned soldier's costume turns the sitter into a type and gave the painter a chance to show feathers, metal and embroidery under dramatic light.""", [
    sp(0.32, 0.58, 0.07, 'The gorget', 'A gorget was a piece of armour protecting the throat. Its polished surface catches the light, and Rembrandt returned to it often when dressing models for studies like this.'),
    sp(0.9, 0.69, 0.07, 'A first name only', 'The signature reads simply Rembrandt. Earlier he had long signed with the monogram RHL, and using the first name alone set him beside Italian masters such as Raphael and Titian.'),
])
A('Q17276224', '974-the-mariaplaats-with-the-mariakerk-in-utrecht', 'The Mariaplaats with the Mariakerk in Utrecht', """The great bulk of a medieval church fills a quiet square in Utrecht, with sheds built against its walls. A few tiny people go about their business on the pale paving under a clear sky.
Pieter Saenredam finished this panel on 20 November 1659, working from a drawing he had made on the spot one summer twenty-three years earlier. He favoured old buildings and recorded them with great precision. The Mariakerk was already in a ruinous state in the seventeenth century and was later demolished, so views like this preserve its appearance.""", [
    sp(0.58, 0.86, 0.06, 'A dated awning', 'Saenredam wrote on the edge of the awning, recording the day he completed the painting. Such exact notes of dates were a habit of his, on drawings as well as pictures.'),
    sp(0.27, 0.45, 0.1, 'A painter of churches', 'Saenredam was among the first artists to make accurate portraits of real buildings his speciality. He measured and drew carefully, then composed the painting later in the studio.'),
])

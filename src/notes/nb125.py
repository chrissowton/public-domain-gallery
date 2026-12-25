# Batch 125: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q28060310', '1111-the-fortune-teller', 'The Fortune Teller', 'Outside a ruined arch, a lady in pale satin holds out her hand to a fortune teller who carries a small child. Country people rest nearby, one mother picks lice from her child and a meal cooks over a fire.\nJan Steen painted this in the early 1650s. Fortune telling was linked with deceit and frowned upon, and the picture suggests that these elegant townspeople should not be mixing with such company.', [
    sp(0.29, 0.74, 0.08, 'Reading a palm', 'The lady, painted with great care, borrows from the satin-clad women of Gerard ter Borch. Her polish sets her sharply apart from everyone around her.'),
    sp(0.22, 0.2, 0.09, 'An imagined country', 'The mountains and ruins are nothing like the flat land around Leiden, where Steen was born. They lend the meeting an air of somewhere remote and lawless.'),
])
A('Q83644700', '1219-st-john-the-baptist-preaching', 'St John the Baptist Preaching', 'A crowd of all ages and stations presses round John the Baptist, who stretches out his arms as he speaks. Some listen intently, others sit on the ground with children, and a horse and dog wait at the edge.\nPieter Lastman painted this in 1627. He specialised in scenes from the Bible and antiquity, and separated the layers of his crowd by putting the front figures in sunlight and those behind in shade.', [
    sp(0.43, 0.25, 0.08, 'The message', 'John announces the coming of the Messiah. In the Gospels he preaches in the wilderness of Judaea and baptises his followers in the Jordan.'),
    sp(0.8, 0.75, 0.09, "Rembrandt's teacher", 'Lastman is best remembered today as the most influential teacher of Rembrandt, who trained with him for a time to learn history painting.'),
])
A('Q17275791', '106-a-boy-blowing-bubbles', 'A Boy Blowing Bubbles', 'A boy leans from an arched window and blows a bubble from a shell of soapy water. A woman with a small dog watches from the shadows, under a vine hung with leaves, beside a sunflower in a glass.\nFrans van Mieris the Elder painted this in 1663. His highly finished, minute manner made him one of the Leiden fine painters, whose work collectors prized above almost any other in the eighteenth century.', [
    sp(0.54, 0.64, 0.07, 'Bubbles', 'A soap bubble drifts and bursts in a moment. It was a familiar image of how short life is, and a prompt to enjoy the present.'),
    sp(0.5, 0.91, 0.08, 'A date in stone', 'The year 1663 is shown in Roman numerals as if carved into the sill, a witty way of dating a picture full of convincing surfaces.'),
])
A('Q17275786', '93-the-huntsman', 'The Huntsman', 'A man in a fine red jacket sits at an arched window, raises a glass and gives a playful, knowing look. A hunting horn and a dead pigeon lie on the sill beside a gleaming jug.\nGabriel Metsu painted this small panel in 1661. Born in Leiden, he was formed by the precise manner of the fine painters around Gerrit Dou. Prince William V bought it in 1768, and it spent some twenty years in Paris after the French seized it.', [
    sp(0.41, 0.82, 0.08, 'A double meaning', 'In Dutch, words for hunting and for catching birds could also mean courting and lovemaking. Viewers of the time would have understood the sly invitation.'),
    sp(0.83, 0.82, 0.07, 'The shining jug', 'The reflections on the metal jug show off the fine painting that Metsu learned in Leiden, where Gerrit Dou was the great model.'),
])
A('Q17276254', '1077-flowers-in-a-glass-flask', 'Flowers in a Glass Flask', 'Tulips, irises, roses and many smaller blooms rise from a glass flask set in a stone niche. A butterfly and other small creatures keep them company.\nJacques de Gheyn painted this on copper in 1612. Born in Antwerp and working in The Hague, he may have been the first Dutch master to paint a still life made of flowers alone, soon after 1600.', [
    sp(0.62, 0.39, 0.09, 'Never all in bloom', 'These flowers open at different times of the year, so no such bunch could have stood before the painter. He assembled it from separate studies.'),
    sp(0.28, 0.53, 0.09, 'Portraits of flowers', 'Each choice blossom is placed towards the front so that it can be seen clearly, like a sitter in a portrait. Rare tulips were especially prized.'),
])
A('Q28113283', '1129-peasants-dancing-outside-a-bohemian-inn', 'Peasants Dancing outside a Bohemian Inn', 'Crowds eat, drink, dance and embrace in the shade of a great tree outside an inn. Touches of bright red carry the eye from group to group and away into the distance.\nRoelant Savery painted this around 1610, while he was court painter to the Emperor Rudolf II in Prague. He followed the peasant scenes of Pieter Bruegel the Elder, but set his revellers in a landscape that is not Flemish.', [
    sp(0.36, 0.72, 0.09, 'The dance', 'Village festivals were a popular subject in the tradition of Bruegel, enjoyed by educated collectors as lively and sometimes comic pictures of country life.'),
    sp(0.14, 0.2, 0.09, 'Painting for an emperor', 'Rudolf II gathered artists from across Europe to Prague. Savery, born in Courtrai, stayed in his service and later settled in Utrecht.'),
])

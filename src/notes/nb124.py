# Batch 124: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17276268', '1100-river-view-with-church-and-farmhouse', 'River View with Church and Farmhouse', 'A village crowds the bank of a broad river, with a tall church tower, a haystack and low roofs among the trees. Boats move on the still water and the far shore fades into haze under a cloudy sky.\nJan van Goyen painted this in 1653. He was one of the first painters to make the Dutch landscape itself his subject, working quickly and producing a great many pictures with a restrained palette and simple compositions.', [
    sp(0.29, 0.42, 0.09, 'A favourite layout', 'A dark foreground, a riverbank running diagonally into the distance and a misty horizon make up a scheme that Van Goyen used with many variations.'),
    sp(0.7, 0.9, 0.08, 'Signed on a boat', 'The painter put his initials and the year 1653 on the rowing boat. Its dark shape in front also pushes the village and the sky further back.'),
])
A('Q17276218', '969-shipwreck-off-the-coast', 'Shipwreck off the Coast', 'Heavy clouds roll over a rough sea. Fishermen busy themselves with their boats on the beach, others further off try to help the crew of a sinking ship, and a well-dressed couple watches from a dune.\nJan Porcellis painted this in 1631, the year before he died. Born in Ghent, he worked mostly in browns and greys, yet made weather so convincing that the cold, the rain and the confusion of a wreck can almost be felt.', [
    sp(0.52, 0.63, 0.08, 'The wreck', 'Shipwrecks were a real and frequent danger for a trading and fishing nation. Such scenes could also remind viewers how uncertain life and fortune were.'),
    sp(0.8, 0.78, 0.08, 'Onlookers', 'The elegant pair on the dune watch from safety while others labour. Figures like these give the viewer a place from which to take in the drama.'),
])
A('Q28113563', '1125-still-life-with-tazza', 'Still Life with Tazza', 'A laid table looks as though someone has just left it: a tall green glass, pewter plates with a half-peeled lemon and olives, a bread roll, nuts and an ornate silver cup lying on its side.\nPieter Claesz painted this in 1636, and it ranks among his finest works. With Willem Heda he introduced the monochrome banquet piece, painted in a narrow range of greys, browns and greens.', [
    sp(0.87, 0.47, 0.09, 'The fallen tazza', "A tazza is a shallow cup on a high foot, used for wine or sweets. Lying on its side, it shows off the silversmith's work and the painter's skill."),
    sp(0.64, 0.2, 0.09, 'Reflections', 'The large glass, a rummer, catches the light quite differently from the silver and pewter. Rendering each surface was the real test in a picture so sparing of colour.'),
])
A('Q28113412', '705-democritus-the-laughing-philosopher', 'Democritus, the Laughing Philosopher', "A man with a bare shoulder and a dark cap leans over a large globe, grinning broadly and pointing at it with one finger.\nJohannes Moreelse of Utrecht painted this around 1630. The figure is Democritus, the ancient Greek known as the laughing philosopher. Moreelse had spent some years in Rome, where Caravaggio's work led him to paint unidealised half-length figures in strong light and shade.", [
    sp(0.2, 0.75, 0.12, 'Laughing at the world', 'Democritus points at the globe in mockery of human vanity and of how quickly worldly things pass. The whole earth is the butt of his joke.'),
    sp(0.62, 0.38, 0.1, 'A philosopher in a pair', 'Democritus was often matched with Heraclitus, who wept at the same follies. Moreelse painted the two as companions more than once.'),
])
A('Q6728395', '830-madonna-and-child', 'Madonna and Child', 'The Virgin holds the infant Jesus on a table covered with a patterned cloth. The child reaches up and plays with her white veil, and her blue robes spread around them against a dark arched ground.\nJan Gossaert painted this small panel around 1520. He was one of the first artists to bring the style of the Italian Renaissance to the Netherlands, seen here in the classical face and the sculptural modelling of body and drapery.', [
    sp(0.45, 0.44, 0.09, 'Peek-a-boo', 'Mother and child seem to be playing with the veil. The tender, everyday game brings a sacred subject close to the experience of any family.'),
    sp(0.86, 0.6, 0.09, 'Ultramarine', 'The deep blue of the cloak and dress is ultramarine, ground from lapis lazuli. It was among the most expensive pigments a painter could buy.'),
])
A('Q28113565', '1127-brazilian-landscape-with-a-house-under-construction', 'Brazilian Landscape with a House under Construction', 'A palm rises beside a house that is still being built. Below it, people travel along a sandy road through a wide, green, sunlit country that stretches to blue hills.\nFrans Post painted this around 1655 to 1660, long after returning from Brazil, where he had gone with the Dutch governor Johan Maurits. He continued to paint Brazil for European collectors, seen with a European eye.', [
    sp(0.16, 0.46, 0.08, 'A colony being built', 'The unfinished house speaks of settlement and growth. European colonists are shown living alongside Indigenous Brazilians and enslaved Africans.'),
    sp(0.33, 0.77, 0.09, 'What is left out', "Post's views are calm and ideal. They leave out the harsh reality of slavery on which the plantation economy of the colony depended."),
])
A('Q17276079', '796-a-hunting-party-near-the-hofvijver-in-the-hague-seen-from-the-plaats', 'A Hunting Party near the Hofvijver in The Hague', 'Riders, servants and hounds gather by a pond in The Hague. Puddles from a recent shower shine on the ground, and the returning sun lights a white horse and the buildings across the water.\nGerrit Berckheyde painted this around 1690. The hunters belong to the Dutch nobility and carry falcons. Berckheyde mainly painted views of Haarlem and Amsterdam, and made only a few of The Hague.', [
    sp(0.32, 0.78, 0.1, 'Hawking', 'Falconry was an expensive sport reserved largely for the aristocracy. Trained birds, dogs and attendants all advertised the rank of the party.'),
    sp(0.95, 0.1, 0.05, 'A stork', 'The stork is the emblem of The Hague. Berckheyde included it so that there could be no doubt which city this is.'),
])
A('Q17276202', '928-portrait-of-a-man', 'Portrait of a Man', 'A man with loose dark hair and a small moustache turns to look over his shoulder. A broad white collar stands out against his black clothes and the plain olive ground.\nFrans Hals painted this around 1660, when he was about eighty. The leading portrait painter of Haarlem carried on working into old age, probably because money was short, and his brushwork grew freer than ever.', [
    sp(0.55, 0.31, 0.09, 'Alive in the eyes', 'Tiny glints of light in the dark eyes, together with the mobile lips, give the unknown sitter a strong sense of personality and presence.'),
    sp(0.38, 0.74, 0.12, 'Broad strokes', 'The clothing is set down in rapid, sweeping touches. Painters of the nineteenth century, Manet among them, greatly admired this freedom in Hals.'),
])

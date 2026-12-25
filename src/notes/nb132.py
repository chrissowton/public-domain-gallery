# Batch 132: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275961', '463-portrait-of-princess-frederika-sophia-wilhelmina-1751-1820', 'Princess Wilhelmina of Prussia', 'A young woman in a shining green gown with pink ribbons sits on a red sofa with an open book, a slender dog at her side.\nJohann Georg Ziesenis painted this around 1768 to 1769, soon after Wilhelmina married the stadholder Willem V at about sixteen. A niece of Frederick the Great, she proved more decisive than her husband.', [
    sp(0.73, 0.77, 0.09, 'Reading', 'The open book in her lap presents the new princess as cultivated and thoughtful.'),
    sp(0.13, 0.6, 0.09, 'Her companion', 'The elegant hound looks up from beside the sofa, adding a note of liveliness and loyalty to a formal portrait.'),
])
A('Q140807652', '286-portrait-of-frederika-louise-wilhelmina-of-prussia-1774-1837', 'Frederika Louise Wilhelmina of Prussia', 'A young woman with a cloud of powdered curls gazes out from a soft grey oval, her green jacket open over a white frill.\nJohann Friedrich August Tischbein drew this in pastel around 1785 to 1795. Wilhelmina later helped King Willem I to shape the national collection. Several versions of the portrait exist.', [
    sp(0.5, 0.37, 0.11, 'Porcelain skin', 'Pastel gives the face a smooth, powdery delicacy that suited the taste of the time.'),
    sp(0.72, 0.6, 0.1, 'Quick strokes', 'The clothes and background are handled far more loosely than the face, so that all attention goes to the sitter.'),
])
A('Q17276043', '717-portrait-of-cornelis-ten-hove-1658-1694', 'Portrait of Cornelis ten Hove', "A young man with long fair curls poses in a lace shirt and a sweeping blue robe, with an evening sky behind him.\nNicolaes Maes painted this around 1682, to mark the sitter's marriage to Catharina Dierquens, whose portrait is its companion. By then Maes was a sought-after painter whose style had grown elegant and colourful.", [
    sp(0.14, 0.66, 0.11, 'The blue robe', 'Maes lavished particular care on the gleaming folds, which give the pose its sense of ease and wealth.'),
    sp(0.84, 0.22, 0.09, 'A park at dusk', 'The glowing sky and dark trees set the sitter in an imagined park, a fashionable backdrop at the time.'),
])
A('Q17276048', '729-portrait-of-cornelis-ploos-van-amstel-1726-1798', 'Portrait of Cornelis Ploos van Amstel', 'A man in a three-cornered hat and a blue-green silk coat turns in his chair, a chalk holder in one hand and a sheet of paper in the other.\nGeorge van der Mijn painted this in 1758, when the sitter married Elisabeth Troost, daughter of the painter Cornelis Troost. Ploos was a noted Amsterdam art collector.', [
    sp(0.86, 0.58, 0.09, 'A drawing', "He owned some seven thousand drawings. The one he holds was made by the painter's brother, Frans van der Mijn."),
    sp(0.36, 0.25, 0.11, 'Jaunty pose', 'The tilted hat and sideways glance give the portrait an informal, confident air.'),
])
A('Q17276078', '795-portrait-of-a-young-man-presumably-louis-trip-jr-1638-1655', 'Portrait of a Young Man', 'A youth with long hair leans against a stone balustrade in dark dress with wide white cuffs, before a shadowy landscape under a dim sky.\nFerdinand Bol, a pupil of Rembrandt, painted this in 1652. The sitter is probably Louis Trip Junior, of the Amsterdam branch of a leading Holland merchant family.', [
    sp(0.51, 0.52, 0.09, 'Latest fashion', 'Long hair, a flat collar with tasselled strings instead of a ruff, and broad cuffs mark him as up to date.'),
    sp(0.36, 0.66, 0.09, 'At ease', 'Resting on the stone rail, one hand hanging loose, he adopts the relaxed bearing of a young gentleman.'),
])
A('Q17276065', '760-italian-landscape-with-a-young-shepherd-playing-with-his-dog', 'Young Shepherd Playing with his Dog', 'A shepherd lies on the dry ground teasing his dog, while a pale horse grazes beside him and a bare mountain rises into a blue sky.\nKarel Dujardin painted this around 1660 to 1665. He travelled to Italy more than once, and here he makes the southern heat feel almost physical.', [
    sp(0.4, 0.77, 0.11, 'A midday break', 'Food and baskets are laid aside. Lying foreshortened towards the distance, the figure was a tricky thing to draw, which Dujardin managed well.'),
    sp(0.63, 0.66, 0.11, 'The grazing horse', 'Sunlight catches the pale coat, the brightest shape against the brown earth.'),
])
A('Q28113329', '437-putti-bearing-a-cartouche-with-stadholder-frederik-hendrik-s-date-of-birth', "Putti with Frederik Hendrik's Date of Birth", 'Little winged and tumbling children hold up a scroll bearing a Latin inscription, painted to look like a carved stone relief.\nSalomon de Bray painted this in 1651 for the Orange Hall of Huis ten Bosch in The Hague, a room decorated in memory of the late stadholder Frederik Hendrik.', [
    sp(0.52, 0.4, 0.18, 'The inscription', 'The Latin lettering records that Frederik Hendrik of Orange-Nassau was born in Delft in 1584.'),
    sp(0.25, 0.4, 0.16, 'Paint as sculpture', 'Soft shading in warm greys makes the children seem to project from the wall. The canvas once hung above a fireplace.'),
])
A('Q17276258', '1089-double-portrait-of-constantijn-huygens-1596-1687-and-suzanna-van-baerle-1599-1637', 'Constantijn Huygens and Suzanna van Baerle', 'A man seen in profile and a woman who turns to the viewer sit close together, holding a sheet of music.\nJacob van Campen, the architect and painter, made this around 1635 for his friends. Huygens was a poet, composer and secretary to the stadholder. Most marriage portraits of the time were two separate pictures.', [
    sp(0.11, 0.77, 0.1, 'Music', 'The open score points to a shared love of music and suggests harmony within the marriage.'),
    sp(0.36, 0.3, 0.1, 'Her gaze', 'While her husband looks ahead in profile, Suzanna leans forward and meets our eyes.'),
])
A('Q17276163', '889-portrait-of-elisabeth-bellinghausen-c-1520-after-1570', 'Portrait of Elisabeth Bellinghausen', 'A young woman with an embroidered cap, a heavy gold chain and a dark gown holds a small flowering sprig against a bright blue ground.\nBartholomäus Bruyn the Elder painted this in 1538 to 1539 in Cologne, as half of a pair made for her and Jacobus Omphalius, probably on their engagement.', [
    sp(0.13, 0.72, 0.09, 'Bittersweet', 'The sprig she holds is bittersweet, a sign in Cologne portraits of a couple not yet married.'),
    sp(0.6, 0.27, 0.09, 'Visible braids', 'Her plaits show beside her face. Married women wore them tucked under their caps.'),
])
A('Q17275728', '17-the-feast-of-the-gods-at-the-wedding-of-peleus-and-thetis', 'The Wedding Feast of Peleus and Thetis', 'Gods and goddesses crowd a table under a red canopy, while cupids fly overhead and a figure in the clouds throws down a golden apple.\nAbraham Bloemaert painted this in 1638. The apple, sent by Eris, goddess of strife, led to the judgement of Paris and in the end to the Trojan War. Prince William V bought the work at twenty-three.', [
    sp(0.36, 0.36, 0.09, 'The apple of discord', 'Eris, who had not been welcome, tosses her prize into the party to set the goddesses quarrelling.'),
    sp(0.42, 0.48, 0.09, 'The judge who declined', 'Jupiter would not choose the fairest and passed the task to Paris, who picked Venus.'),
])
A('Q17276215', '965-kitchen-scene-with-christ-at-emmaus', 'Kitchen Scene with Christ at Emmaus', 'Cabbages, carrots, fruit, game birds and a great joint of meat are heaped across a kitchen table with jugs and folded linen.\nJoachim Beuckelaer of Antwerp painted this around 1560 to 1565. The sacred story is tucked into the background and the food takes over, a kind of picture that led towards the still lifes of the next century.', [
    sp(0.91, 0.27, 0.07, 'Emmaus', 'Through the doorway the risen Christ walks with two disciples, the religious subject almost lost behind the feast.'),
    sp(0.7, 0.72, 0.11, 'Abundance', 'The raw meat and the piles of produce delight the eye while perhaps warning against caring only for bodily pleasures.'),
])

# Batch 128: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275723', '12-wild-boar-hunt', 'Wild Boar Hunt', 'A hunting party crowds a mountain valley. Mounted nobles look on, hounds strain and scatter, and a kneeling huntsman fires at a wild boar that is running into the open.\nNicolaes Berchem of Haarlem painted this in 1659. Prince William V of Orange bought it in 1768, at the age of twenty, as part of a small and choice collection. A scene of noble sport suited a prince who had grown up with hunting parties at Het Loo.', [
    sp(0.6, 0.71, 0.07, 'The shot', 'The huntsman kneels to steady a long gun, and the puff from its muzzle shows that he has just fired at the fleeing boar.'),
    sp(0.53, 0.89, 0.08, 'A fallen roe', 'A dead roe deer lies across the foreground, a sign that the day has already brought a catch before the boar was roused.'),
    sp(0.36, 0.53, 0.1, 'Elegant riders', 'The richly dressed couple on horseback take no part in the struggle. They give the hunt the air of a social occasion for the well born.'),
])
A('Q17275754', '49-garland-of-fruit-and-flowers', 'Garland of Fruit and Flowers', 'Grapes, apples, apricots and peaches hang in a heavy swag from two blue ribbons, mixed with carnations and orange blossom against a dark ground.\nJan Davidsz de Heem painted this, probably between 1650 and 1660. He was among the most important still-life painters of the century and settled in Antwerp. He is credited as the first to paint decorative garlands of this kind.', [
    sp(0.45, 0.58, 0.1, 'An impossible harvest', 'Snowdrops and chestnuts appear alongside summer fruit, though they belong to very different seasons. No real garland could have looked like this.'),
    sp(0.13, 0.14, 0.09, 'Blue ribbons', 'The bright bows seem to fix the garland to the wall, adding to the illusion that real fruit hangs in front of the viewer.'),
])
A('Q17275776', '77-portrait-of-a-scholar', 'Portrait of a Scholar', "A man in elegant black sits in a dim room beside a table covered with a heavy eastern carpet. He looks up from the books on his lectern as if the viewer has just interrupted him.\nThomas de Keyser painted this in 1631. He specialised in full-length portraits on this modest scale, which were popular with Amsterdam's elite until Rembrandt arrived and became the city's leading portraitist.", [
    sp(0.72, 0.49, 0.09, 'Leafing through', 'His hand rests among the open pages. The small action makes the portrait feel informal and presents him as a man of learning.'),
    sp(0.79, 0.72, 0.11, 'Table carpet', 'Carpets from the East were costly and usually spread over tables, not floors. Painting the intricate pattern also let the artist show his skill.'),
])
A('Q17275781', '86-harbour-on-the-mediterranean', 'Harbour on the Mediterranean', 'Travellers, traders and labourers fill a quay beside tall classical columns, with ships and a hazy port beyond. Above them a rider sits high against banks of cloud.\nJohannes Lingelbach, born in Frankfurt, moved to Amsterdam as a child and later spent several years in Rome. He painted this imagined southern harbour in 1670, about twenty years after returning. Prince William V of Orange later bought it for his gallery.', [
    sp(0.42, 0.46, 0.1, 'Under a parasol', 'A mounted figure shaded by a parasol rises above the crowd. Turbans and rich robes gave Dutch viewers a picture of distant places many would never see.'),
    sp(0.1, 0.25, 0.12, 'Borrowed antiquity', 'The columns and carved stone recall the ruins of Rome, but the scene as a whole is an invention rather than a view of any real port.'),
])
A('Q17275877', '204-self-portrait-as-a-hunter', 'Self-Portrait as a Hunter', 'A young man with long hair lounges at the foot of a tree, his shirt open and his legs bare, holding a dead partridge and a gun while his dog sleeps beside him.\nArie de Vois, a fine painter from Leiden, showed himself in this invented costume around 1660. His pictures are known for a velvety surface that sets them apart from the work of other Leiden painters.', [
    sp(0.11, 0.46, 0.09, 'A double meaning', 'In Dutch, words for hunting and catching birds could also mean courting and making love, so viewers would have read a playful erotic hint.'),
    sp(0.39, 0.62, 0.09, 'The gun', 'The long hunting piece rests casually against his arm. Nothing is tense or active; the sport is over and the hunter is at ease.'),
])
A('Q17275904', '245-allegory-of-autumn', 'Allegory of Autumn', 'Five small, chubby children tumble among vine leaves, grapes, apples and pears, one of them lifting a shallow wine bowl high. Fruit and wine mark out the season of harvest and grape pressing.\nMartinus Geeraerts of Antwerp painted this around 1750 as a decoration to hang above a door. It is done entirely in shades of grey and cream, so that it passes for a carved marble relief.', [
    sp(0.49, 0.23, 0.08, 'The wine bowl', 'The raised cup toasts the new vintage. It turns a playful tangle of children into a picture of what autumn brings.'),
    sp(0.2, 0.76, 0.11, 'Painted stone', 'This trick of imitating marble in paint is called grisaille. Jacob de Wit made such pieces so famous that the Dutch called them witjes.'),
])
A('Q17275910', '260-kitchen-interior', 'Kitchen Interior', 'A woman sits peeling apples in a roomy kitchen, a boy at her side holding a plate. Game, fish, vegetables and pots lie all around, and cooks work by the great hearth behind.\nDavid Teniers the Younger painted this in 1644 on copper, whose smooth surface allows very fine detail. The sitters are said to be his wife, Anna Brueghel, and their son David.', [
    sp(0.13, 0.42, 0.1, 'Swan pie', 'The showy pie carries roses, a burning heart and clasped hands, all emblems of love. Teniers may have made the picture as a tribute to Anna.'),
    sp(0.4, 0.62, 0.09, "A painter's wife", 'Anna was the daughter of the painter Jan Brueghel the Elder. Her family connections helped Teniers to launch his career, and she often posed for him.'),
])
A('Q17275930', '392-merry-company-with-masked-dancers', 'Merry Company with Masked Dancers', 'In a wide room a man in a mask and a fantastic costume bows and scratches his head before a woman in fashionable black, while others look on, talk, eat and make music.\nPieter Codde of Amsterdam painted this in 1636. Scenes of elegant young people enjoying themselves were very popular in the early seventeenth century, and Codde made them his speciality.', [
    sp(0.36, 0.45, 0.1, 'The masker', "His Venetian mask and fool's costume let him play a part. Two companions on the left of the room are masked as well."),
    sp(0.66, 0.6, 0.1, 'Music for the dance', 'A woman sings to her lute and a man plays a recorder, supplying the tune for the pair in the middle of the floor.'),
    sp(0.85, 0.8, 0.09, 'Waiting instruments', 'A large bass viol leans against the table beside another lute and loose music, ready for anyone who cares to join in.'),
])
A('Q17275987', '572-the-five-senses-touch', 'The Five Senses: Touch', 'A woman grips a man by the hair and raises a shoe to strike him, while he grimaces and another man looks on from the table.\nJan Miense Molenaer of Haarlem painted this small picture in 1637 as one of a series on the five senses. Instead of a solemn allegory, he showed touch as a sound beating. Such rough peasant behaviour was entertainment for well-off town collectors.', [
    sp(0.72, 0.09, 0.09, 'The raised shoe', 'The blow is caught just before it lands, so the viewer is left to imagine how it will feel.'),
    sp(0.33, 0.42, 0.1, 'A lesson in feeling', 'His screwed-up face makes the sense of touch instantly understood. The other pictures in the set treat sight, hearing, smell and taste just as comically.'),
])
A('Q17276005', '613-still-life-with-books-and-a-violin', 'Still Life with Books and a Violin', 'Worn books, loose papers, a violin and an inkwell are heaped on a bare table against a plain wall, all in quiet browns and greys.\nJan Davidsz de Heem painted this in 1628, as a young man. He later became famous for brilliantly coloured flower pieces, which he began around 1650, but his early still lifes were simple and restrained like this one.', [
    sp(0.74, 0.48, 0.11, 'Titles about fate', 'Educated viewers would have recognised the books, whose titles turn on fate. They give the humble pile a serious theme.'),
    sp(0.12, 0.53, 0.09, 'Silent music', 'A violin that nobody plays can suggest how quickly pleasures fade. Like the battered pages, it is a reminder that everyone is mortal.'),
])
A('Q17276056', '747-portrait-of-a-boy-in-grey', 'Portrait of a Boy in Grey', "A short-haired boy stands in a grey suit and broad white ruff, a cloak draped over his shoulder like a grown gentleman, within a painted oval.\nJacob Backer painted this in 1634, soon after returning to Amsterdam from his training in Friesland. The boy's name is not known. He probably came from a well-to-do family.", [
    sp(0.5, 0.2, 0.11, 'Touches of red', 'In a picture almost wholly grey and brown, red is kept for cheeks and lips, so the face glows with health above the ruff.'),
    sp(0.33, 0.57, 0.09, 'Small adult', "From about the age of seven boys wore suits cut like a man's. The low viewpoint, usual for adults, makes him seem all the more grown up."),
])
A('Q17276115', '854-st-catherine', 'St Catherine', 'Saint Catherine of Alexandria stands in a richly worked gown, reading a book and holding a great sword, before a detailed landscape of water, trees and crags.\nThis was painted in Antwerp around 1510 to 1520 by an artist whose name is lost, called the Master of Frankfurt. It was one wing of an altarpiece. It was sold to Hermann Goering in 1940 and passed to the Dutch state after the war.', [
    sp(0.25, 0.68, 0.1, 'Sword and wheel', 'The sword and the broken wheel at her feet recall her torture and death, and tell the viewer which saint this is.'),
    sp(0.69, 0.43, 0.11, 'A learned saint', 'Catherine was famed for her learning, which is why she is so often shown with a book. She was among the most popular saints of the late Middle Ages.'),
])
A('Q17276118', '857-portrait-of-a-married-couple', 'Portrait of a Married Couple', 'A young husband and wife stand close together in a bare room, dressed in their finest black with a broad ruff, a lace collar and jewels.\nPieter Codde painted this small double portrait in 1634, using the plain interiors of his scenes of elegant company. The pair were probably recently married.', [
    sp(0.41, 0.5, 0.08, 'Hands together', "The couple join hands, and a wedding ring can be picked out on the woman's index finger, a common place to wear it at the time."),
    sp(0.85, 0.2, 0.1, 'Signed above the door', 'Codde put his monogram and the year by the carved doorway. Its solid frame also closes off the plain grey wall.'),
])
A('Q17276184', '901-italian-landscape-with-inn-and-ancient-ruins', 'Italian Landscape with Inn and Ancient Ruins', 'A woman sits outside an inn plucking a cockerel and looks out amiably, while sheep rest nearby, travellers shelter under a leafy pergola and a long city wall runs into the distance.\nJan Baptist Weenix painted this in 1658. His few years in Italy made him familiar with its ruins and light, and back in the Netherlands he became one of the leading painters of Italian scenes.', [
    sp(0.29, 0.62, 0.09, 'At work', 'Plucking the bird for the table, she turns her attention to the viewer, as though a new guest had just arrived.'),
    sp(0.09, 0.62, 0.08, 'Mischief', 'The boy lashes at the dogs with a riding crop, a small burst of noise in an otherwise drowsy afternoon.'),
    sp(0.8, 0.39, 0.08, 'Roman remains', 'Broken arches on the horizon and a tall column behind the inn set everyday life among the leftovers of antiquity.'),
])
A('Q17276205', '937-the-adoration-of-the-shepherds', 'The Adoration of the Shepherds', 'Mary holds the sleeping child and shows him to shepherds who press in close around them. The tight framing puts the viewer in the front row.\nJacob Jordaens of Antwerp painted this in 1617. The strong light and earthy realism come from Caravaggio. Jordaens never went to Italy, and learned the manner at second hand through painters such as Rubens.', [
    sp(0.73, 0.6, 0.1, 'The sleeping child', 'Light falls most brightly on mother and baby, so the eye goes straight to them among the crowd of faces.'),
    sp(0.24, 0.86, 0.09, 'The brass jug', 'Reflections gleam on its polished belly. Jordaens signed the picture on the handle of this humble vessel.'),
])

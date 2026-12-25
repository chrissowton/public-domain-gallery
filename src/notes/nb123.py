# Batch 123: nine paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17275906', '252-portrait-of-michael-ophovius-1570-1637', 'Portrait of Michael Ophovius', """A bearded man in the black cloak and white habit of the Dominicans looks straight out. His lips are parted and one hand reaches forward, palm open, as though he were in the middle of an argument or a sermon.
Peter Paul Rubens painted this around 1615 to 1617. Michael Ophovius had been prior of the Dominican monastery of Saint Paul in Antwerp since 1608. King William I acquired the portrait for the Mauritshuis in 1822.""", [
    sp(0.2, 0.74, 0.1, 'A speaking hand', 'The gesture suits a member of the Order of Preachers, as the Dominicans are formally known. It gives the portrait the sense of a conversation already under way.'),
    sp(0.5, 0.2, 0.1, 'Prisoner in The Hague', 'Ophovius took the Spanish side in the long war with the Dutch Republic. This later cost him almost two years of imprisonment in the Prison Gate at The Hague.'),
])
A('Q17275902', '242-portrait-of-quintijn-symons-1592-after-1646', 'Portrait of Quintijn Symons', """A man with shoulder-length hair, a moustache and a pointed beard stands in a dark draped cloak and a wide pleated collar, one hand at his waist. A glimpse of sky and trees opens beside him.
Anthony van Dyck painted this around 1634 to 1635. The sitter was a history painter from Brussels. By then Van Dyck had been court painter to Charles I of England since 1632, though he still crossed to the continent and took commissions there.""", [
    sp(0.55, 0.35, 0.1, 'Aristocratic air', 'Van Dyck had refined this elegance painting the nobility in Italy. Here he gives a fellow painter the same poise he offered to aristocrats.'),
    sp(0.45, 0.77, 0.1, 'Expressive hands', 'Long, graceful hands are a hallmark of Van Dyck\'s portraits. They help a sitter seem relaxed and refined without any need for props or symbols of rank.'),
])
A('Q28113691', '1214-roses-in-a-glass-vase', 'Roses in a Glass Vase', """Pink and white roses fill a plain glass on a wooden ledge. A fallen sprig of leaves lies to one side, droplets cling to the foliage and insects have found their way onto the wood.
Jacob van Hulsdonck painted this in Antwerp around 1640 to 1645. Most flower pieces of the century mix many species, but this one keeps to roses alone, which makes it look unusually natural. The Friends of the Mauritshuis acquired it in 2016 and lend it to the museum.""", [
    sp(0.74, 0.88, 0.06, 'A cockchafer', 'The beetle is a cockchafer, or May bug, a familiar pest in gardens. Such details display the painter\'s precision and suggest that freshness does not last.'),
    sp(0.3, 0.13, 0.08, 'Sweet briar', 'The small single flowers are sweet briar, a wild rose. Hulsdonck probably learned flower painting in Middelburg under Ambrosius Bosschaert, a specialist in the genre.'),
])
A('Q17276226', '1033-river-valley', 'River Valley', """A rushing river winds past rough boulders and steep cliffs towards a hazy blue distance. A few tiny travellers, almost lost in the scenery, make their way along a path.
Hercules Seghers painted this small, wide panel around 1620. The landscape is imaginary, built up with loose and expressive brushwork into something grand and mysterious. Seghers was an unusual and inventive artist, known also for his experimental etchings.""", [
    sp(0.31, 0.79, 0.08, 'Small against nature', 'The figures are dwarfed by rock and distance, which makes the scale of the valley felt. Seghers worked in a flat country, far from such mountains.'),
    sp(0.82, 0.3, 0.12, 'A rare survivor', 'Only eleven of his mountain fantasies and town views are known, though there were probably more. Rembrandt admired him and owned eight of his paintings.'),
])
A('Q17276280', '1118-portrait-of-an-elderly-man', 'Portrait of an Elderly Man', """An old man sits at his ease in an armchair, jacket unfastened, collar loose and broad hat pushed back. His ruddy face and heavy hands are turned towards the light.
Rembrandt signed and dated this in 1667, two years before his death. Such informality was unusual, since people who sat for portraits wanted to look their best. The man may have been an acquaintance, and the picture was probably not a formal commission. The Mauritshuis acquired it in 1999.""", [
    sp(0.4, 0.27, 0.07, 'Scratched hair', 'The springy grey hairs under the brim were scratched into the wet paint with the handle of the brush, a bold shortcut that gives them a lively texture.'),
    sp(0.85, 0.87, 0.09, 'Palette knife', 'In places the paint was applied with a knife instead of a brush. The thick, broken surface is typical of the freedom of Rembrandt\'s late work.'),
])
A('Q17275730', '20-italian-landscape', 'Italian Landscape', """A low sun floods a mountain landscape with warm golden light. Travellers and their animals follow a path, slender trees rise against a pink and blue sky, and still water shows between the branches.
Jan Both painted this around 1645. He went to Italy at about twenty and spent some years there, gathering the sunlit mountain scenery that stayed with him. Back in Utrecht he painted dozens of such views for buyers at home.""", [
    sp(0.2, 0.77, 0.09, 'On the road', 'Mule drivers and travellers were favourite figures in Italianate landscapes. They give scale to the hills and suggest a long journey through warm southern country.'),
    sp(0.72, 0.55, 0.11, 'Golden light', 'The light is the chief attraction. Painters such as Aelbert Cuyp, who never saw Italy, took up this glowing effect after seeing the work of Both.'),
])
A('Q17275909', '258-still-life-with-huntsman', 'Still Life with Huntsman', """A huntsman in a red-sleeved shirt hoists a deer towards a hook. The rest of the bag is heaped on the table with a boar's head, grapes, melons and vegetables, while a cat reaches up from below.
Frans Snijders painted this large canvas around 1615. A Flemish specialist in animals, living and dead, he made a speciality of lavish larders like this. It came to the collection of Prince William V with the purchase of the Van Slingelandt paintings.""", [
    sp(0.75, 0.92, 0.07, 'The cat', 'A playful cat is typical of Snijders. This one has fixed on the hanging head of the dead turkey and adds movement to an otherwise motionless feast.'),
    sp(0.74, 0.13, 0.1, 'Noble game', 'Hunting boar and deer was largely a privilege of the nobility, so a table like this spoke of rank and land as much as of plenty.'),
])
A('Q17275810', '128-peasants-at-an-inn', 'Peasants at an Inn', """In a cluttered, dim inn three men gather round a table. One leans in to light his pipe, another lifts a glass and a third tunes a fiddle, while a child and a dog keep their own company nearby.
Adriaen van Ostade painted this in 1662. He worked in Haarlem and specialised in village and peasant scenes, handled in a free style. Well-to-do townspeople enjoyed such pictures and were amused by the rough manners they showed.""", [
    sp(0.56, 0.65, 0.07, 'Tuning up', 'Music was part of tavern life, and a fiddler tuning promises entertainment to come. The fiddle often stood for simple, earthy pleasures.'),
    sp(0.43, 0.75, 0.08, 'Smoking', 'Tobacco from the Americas became a popular habit in the Dutch Republic during the century. Painters often showed pipe smokers as examples of idle enjoyment.'),
])
A('Q11907348', '177-self-portrait', 'Self-Portrait', """A man stands full length against a plain olive-brown ground, wearing a long curling wig, a lace cravat, a voluminous black cloak and shoes tied with ribbons. He looks out with cool composure.
Gerard ter Borch painted himself around 1668 as a gentleman of the governing class. He sat on the town council of Deventer, and the picture seems designed to show his standing. A portrait of his wife, Geertruyd Matthijs, probably hung with it as a pair and is now lost.""", [
    sp(0.46, 0.93, 0.07, 'Fashionable shoes', 'Large ribbon bows on the shoes were an expensive fashion. With the wig and lace they present the painter as a man of means, without brush or palette.'),
    sp(0.47, 0.13, 0.08, 'A small full length', 'Full-length portraits were unusual for people outside the nobility. Ter Borch nevertheless made this small-scale standing format a trademark of his own.'),
])

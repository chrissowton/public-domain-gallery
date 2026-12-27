# Met batch 224: paintings from the Metropolitan Museum of Art (thin sourcing: two hotspots only where there is a real fact to add).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET436125', 'Woman on a Sofa',
  'A woman in a grey-blue dress sits sideways on a sofa with one arm flung along its back, painted on a sheet of salmon-pink paper. The face and the sweep of the skirt are worked up, while the sofa and her feet are only drawn in loose black lines.\nEdgar Degas dated it 1875. He made it with oil thinned with turpentine, touches of pastel and a graphite drawing underneath, and the unfinished look lets us see how he built a figure from a quick outline.',
  [sp(0.25, 0.28, 0.07, 'Unfinished hand', 'The arm stretched along the sofa ends in a hand blocked in with a few touches of white and grey, and Degas leaves it half-drawn while he builds up the face and dress.'),
   sp(0.17, 0.86, 0.08, 'Open drawing', 'At the bottom the dark lines of the shoes and hem are left as raw strokes, so the drawing underneath is part of the final effect.')])

A('MET436958', 'Mademoiselle Isabelle Lemonnier',
  'A young woman in profile turns toward the right against a soft grey-lilac ground, her dark hair piled up and her shoulders bare and pale. A single rose with green leaves tucked into the lower corner is the only colour accent.\nEdouard Manet made this pastel on canvas around 1879 to 1882, a time when failing health sent him toward smaller, quicker works. Rubbing powdery colour directly into the weave gives the skin its velvety bloom.',
  [sp(0.86, 0.9, 0.07, 'Rose in the corner', 'The pale rose and leaves are painted with a few touches and lie almost out of the picture, a bright note that balances the dark hair across the top.'),
   sp(0.12, 0.66, 0.09, 'Powdery ground', 'The background is rubbed pastel with the canvas texture showing through, which gives the whole portrait its soft, matte surface.')])

A('MET437348', 'The River',
  'Women and children rest on a grassy bank at the left while bathers wade into a quiet river at the right and men work around a boat in the middle distance. A pale sky fills the top and the colours are muted greens, creams and pinks.\nPierre Puvis de Chavannes painted this around 1864 on paper mounted on canvas. He preferred calm, flat colour, like a fresco, and this small picture shows the arrangement of figures in a landscape that he later used on large mural walls.',
  [sp(0.63, 0.5, 0.1, 'Bathers', 'The wading figures are simplified into pale, smooth shapes with almost no shading, close to the look of a wall painting.'),
   sp(0.1, 0.5, 0.1, 'Mothers and children', 'The group at the left has the stillness of a classical relief: figures sit or bend in quiet poses with no obvious story.')])

A('MET437379', 'Bouquet of Flowers',
  'Poppies, lilac, daisies and many other blooms burst from a blue vase, some tiny and some large, on a ground of warm brown and rose. The colours are laid on in soft chalk strokes that blend and rub into each other.\nOdilon Redon was known first for dark charcoal drawings and prints, but after about 1890 he turned to brilliant pastels and oils. This flower piece from the early 1900s shows how fully colour took over his work.',
  [sp(0.5, 0.74, 0.1, 'The vase', 'The vase is decorated with a painted flower pattern of its own, so the blue pot is as lively as the bouquet it holds.'),
   sp(0.55, 0.48, 0.06, 'Red poppy', 'The poppies are the strongest red in the bouquet. Redon likes to dot such accents through the blooms so the eye moves around.')])

A('MET459116', 'The Mower',
  'A man in a white shirt bends forward with his scythe through a field of ripe wheat, the dark band of a hedge at the top. The whole panel is covered with short, slanting strokes of gold, yellow and brown.\nGeorges Seurat painted this small oil sketch in 1881 to 1882, a few years before he developed the dotted manner of his famous large pictures. It shows his early interest in peasant labour and in the way light lies on a field.',
  [sp(0.55, 0.78, 0.1, 'Swing of the scythe', 'The curved strokes around the blade follow the arc of the swing, so the painting shows how the work moves as well as how it looks.'),
   sp(0.5, 0.08, 0.08, 'Dark hedge', 'The dark green band across the top presses down on the field and makes the gold below shine all the more.')])

A('MET459095', 'Pines Along the Shore',
  'Tall pines lean across the right of the picture above a pink sandy shore, with blue hills and a bright sea beyond. Every part of the surface is covered in small separate dabs of blue, orange, pink and violet.\nHenri-Edmond Cross painted it in 1896, after he had settled on the Mediterranean coast of France. He used the dotted technique of Seurat and Signac and chose colours for the effect they made together rather than their likeness to nature.',
  [sp(0.82, 0.3, 0.1, 'Orange trunks', 'The tree trunks are built from dabs of orange next to violet and blue, so complementary colours vibrate against each other.'),
   sp(0.4, 0.5, 0.1, 'Hazy coast', 'The far hills are painted in softer, paler strokes of blue and pink, which pushes them back into the distance.')])

A('MET459115', 'The Pond (La Mare)',
  'A heavy, cloud-streaked sky fills nearly half of the picture over a low line of oaks, with a small dark pool in front and tiny figures near the water. Rich greens and golds appear in the trees as the light fades.\nThéodore Rousseau was a leader of the Barbizon painters, who worked in the forest near Fontainebleau and made landscape their subject rather than a backdrop. He painted this in 1855 and gave the ordinary pond and trees real weight.',
  [sp(0.59, 0.74, 0.06, 'Figures by the pool', 'A few tiny figures stand at the water. They give scale to the trees and show that the scene is a place people use, not just wilderness.'),
   sp(0.48, 0.55, 0.1, 'Oak grove', 'The oaks are massed into dark and golden clumps rather than drawn leaf by leaf, the kind of forest scene that Barbizon painters made their own.')])

A('MET459136', 'Madonna and Child',
  'The Virgin tilts her head toward the Child, who sits on her arm in a red robe and grips the edge of her dark mantle. Both figures are set against a glowing ground of beaten gold inside an inlaid frame.\nSimone Martini was the leading painter of Siena in the generation after Duccio and worked for kings and popes. The gold ground was patterned with tools and the halos are punched with fine designs, so the surface shifts in the light.',
  [sp(0.8, 0.57, 0.06, 'The Child\'s grip', 'The Child tugs at his mother\'s mantle, a natural gesture that gives a human touch to the gold-ground formality.'),
   sp(0.84, 0.27, 0.05, 'Punched halo', 'The halo is decorated with tooled ornament pressed into the gold with small punches, a technique that Sienese painters made into an art.')])

A('MET437284', 'The Return from the Hunt',
  'A stony shore opens onto a wide bay with hills and tiny boats, and in the foreground a strange procession moves across the land. A creature with the body of a horse stands at the right, and groups of wild figures crowd round a rough cart, while one man hauls a load at the left.\nPiero di Cosimo painted this around 1494 to 1500 as one of a set of pictures about the early history of humankind. The mixture of tempera and oil and the inventive detail make it one of his most unusual works.',
  [sp(0.8, 0.77, 0.12, 'Half-horse figure', 'The creature with a horse\'s body and a human torso is a centaur, one of the invented beings with which the painter populated an imagined primitive world.'),
   sp(0.3, 0.35, 0.1, 'The bay', 'The pale water and hills in the distance are painted with great delicacy, with tiny boats marking the view out to the horizon.')])

A('MET438028', 'The Crucifixion',
  'This small gold triptych shows Christ on the cross in the centre between the Virgin and Saint John, with Mary Magdalen kneeling at the foot. Each wing shows further figures, among them the Archangel Gabriel at the upper left and the Virgin at the upper right, which together form an Annunciation.\nThe Met catalogues it under the name of Paolo Uccello and dates it to about the 1450s. Small portable altarpieces of this kind were made for private prayer, and the gold ground gives a warm glow to the scene.',
  [sp(0.52, 0.84, 0.08, 'Mary Magdalen', 'The kneeling Magdalen in red with long golden hair clings to the foot of the cross, a standard way of showing her grief.'),
   sp(0.1, 0.14, 0.07, 'Annunciation across the wings', 'The angel in the left wing and the Virgin in the right wing are an Annunciation split across the hinged panels, completed when the triptych is opened.')])

A('MET436803', 'The Adoration of the Magi',
  'In a bare, ruined building, one king kneels in a spreading red robe to greet the Child on his mother\'s lap, while the other two stand by with their gifts and a crowd of attendants waits at the left. The picture is painted with thin colour on canvas, giving it a dry, faded surface.\nJoos van Wassenhove, a Netherlandish painter who worked later in Italy, made it in the early 1470s. The medium, distemper on canvas, is fragile and rarely survives, which makes it a rare example of the early Netherlandish painting on cloth.',
  [sp(0.5, 0.8, 0.12, 'Red robe', 'The kneeling king\'s red robe spreads over the floor and is the largest area of strong colour in the picture, linking him to the seated Virgin.'),
   sp(0.89, 0.72, 0.07, 'Stool', 'A small three-legged stool at the right holds a few round objects. It is the kind of homely, observed detail that Netherlandish painters liked to add.')])

A('MET436984', 'The Adoration of the Magi',
  'The Virgin holds her baby while three kings crowd in around them, one kneeling in an orange robe with gold sleeves, another in red holding up a gold vessel and a third, in green and gold, with an attendant at the right. Behind them a window shows a landscape and a crowd of spearmen.\nQuinten Massys, the leading painter in Antwerp, signed and dated it 1526. The rich costumes, the goldsmith\'s work and the many faces show the Netherlandish taste for crisp detail.',
  [sp(0.67, 0.37, 0.05, 'Gold gift', 'The elaborate golden object held up by the king in red is painted with fine highlights, as though it were a real piece of goldsmith\'s work.'),
   sp(0.75, 0.1, 0.07, 'Window view', 'The opening in the back wall shows distant hills and a group with spears and a banner, adding a second scene behind the main one.')])

A('MET437912', 'The Death of the Virgin',
  'The Virgin lies on a blue cloth in the foreground, surrounded by apostles in brightly coloured robes, while Christ in a deep blue almond-shaped halo appears above in the sky, ringed by cherubs. Rolling green hills with villages and towers stretch away behind.\nBartolomeo Vivarini, a Venetian painter, made this panel in 1484. The arched top tells us it was the upper part of an altarpiece, and the crisp outlines and bold colours are typical of the Venetian workshops of the time.',
  [sp(0.17, 0.88, 0.07, 'Gridiron', 'The deacon at the left holds a gridiron, the instrument of Saint Lawrence\'s martyrdom, which is how his figure can be recognised.'),
   sp(0.47, 0.34, 0.06, 'Christ in the mandorla', 'Christ appears in a blue almond-shaped glory supported by angels. He is there to receive the soul of his mother.')])

A('MET437524', 'The Coronation of the Virgin',
  'The Virgin kneels on a bank of cloud with her hands folded on her chest, while Christ at the left and God the Father at the right hold a crown over her head. Plump cherubs crowd the cloud beneath her feet.\nPeter Paul Rubens painted it around 1632 to 1633 on wood. The loose, free brushwork and the glowing, thinly applied colour give it the look of a sketch for a larger picture, which was Rubens\'s habit when planning an altarpiece.',
  [sp(0.47, 0.2, 0.05, 'The crown', 'The hands meeting above her head form the centre of the composition, and the crown is the point toward which everything leads.'),
   sp(0.47, 0.8, 0.12, 'Cherubs', 'The group of infants at the bottom is swept in with fast, creamy strokes and gives the heavenly cloud its weight and energy.')])

A('MET435650', 'Madame Philippe Panon Desbassayns de Richemont and Her Son, Eugène',
  'A woman in a fine, high-waisted white muslin dress sits turned toward the viewer with her young son pressed against her knee, and an orange shawl is draped over the chair. The dark wall behind them makes the white of her dress stand out.\nMarie Guillemine Benoist painted this in 1802, when she was one of the few women exhibiting in the Paris Salon. The simple dress and plain background reflect the severe taste that followed the French Revolution.',
  [sp(0.9, 0.47, 0.08, 'Orange shawl', 'The warm orange drape over the chair back is the strongest colour in the portrait and offsets the cool white and dark brown.'),
   sp(0.7, 0.62, 0.1, 'Muslin sleeve', 'The sheer sleeve and bodice show how well the painter handled thin cotton, a fabric in high fashion in France around 1800.')])

A('MET436808', 'Edward Smith Stanley, Twelfth Earl of Derby, Elizabeth, Countess of Derby, and Their Son',
  'In a round, columned room, a young woman in blue satin sits with a baby on her knee while her husband, in a red costume of the 1600s with a lace collar, leans in and kisses the child\'s hand. A spaniel dozes at their feet.\nAngelica Kauffmann painted this family portrait around 1776 in London. Dressing the sitters in the clothes of Van Dyck\'s age was a fashionable idea in British portraits, and the picture presents a tender family scene rather than a stiff pose.',
  [sp(0.73, 0.9, 0.08, 'Spaniel', 'The small spaniel at the right is painted with as much care as the people and adds a homely touch to the grand setting.'),
   sp(0.78, 0.67, 0.1, 'Van Dyck costume', 'The slashed red satin and lace collar imitate the clothing in portraits by Van Dyck, a style many British sitters adopted in the 1700s.')])

A('MET438727', 'Brother Philippe\'s Geese',
  'Two elegant young women walk arm in arm beneath a parasol held by a young attendant while a youth in a red coat looks back in surprise, held by an older friar in a white habit. The scene is set on a sunny path beside a ruined wall.\nNicolas Lancret painted it around 1736 on copper, which gives the fine detail a hard, glossy finish. It illustrates a comic tale, told by Boccaccio and later retold by La Fontaine, in which a young man raised without women is told that the women he sees are geese.',
  [sp(0.17, 0.6, 0.1, 'The "geese"', 'In the story the friar tries to keep the young man innocent by calling the women geese. His wide-eyed look shows that the lie has failed.'),
   sp(0.14, 0.14, 0.08, 'Parasol', 'The pink parasol marks a fashionable outing and sits above a young attendant at the edge of the picture.')])

A('MET436906', 'The Temptation',
  'In a green silk-hung room, a woman in a black hood and shawl stands near the door while a man in a blue coat bows toward a table with a seated man and a teapot and cups. A small picture on the wall behind appears to show two reclining figures.\nPietro Longhi painted Venetian everyday life, and this canvas is dated 1746. The title and the picture on the wall suggest a flirtation, but the actual story is left for the viewer to guess.',
  [sp(0.42, 0.17, 0.08, 'Picture on the wall', 'A picture within the picture seems to show two reclining figures, a quiet joke that hints at the flirtation in the room below.'),
   sp(0.22, 0.6, 0.1, 'Table service', 'The set table with its white cloth and small cups is a picture of Venetian social life, with the drinks of the day laid out for guests.')])

A('MET437802', 'Neptune and the Winds',
  'The sea god Neptune raises one hand with his trident while winged children and a billowing red cloak tumble through grey cloud, and a bright blue sky opens above. At the upper right the clouds seem to part around a painted architectural edge.\nGiovanni Battista Tiepolo made this oil sketch in the 1760s as a design for a ceiling. The bright colours and rapid brush strokes show how he planned an airy composition before painting it on a larger scale.',
  [sp(0.53, 0.82, 0.08, 'Red cloak', 'The wind-blown red drapery gives the most vivid colour in the lower half and shows the direction of the blast.'),
   sp(0.79, 0.15, 0.06, 'Ragged edge', 'The loose edge at the top right shows the bare ground colour, a reminder that the sketch is a working design rather than a finished picture.')])

A('MET435623', 'Portrait of a Young Man',
  'A young man in a red coat with gold embroidery stands beside a gilded table, with one hand on his hip and the other extended toward a classical bust and writing materials. A globe, books and a statuette sit on the table, a curtain frames a view of the countryside and a small dog lies on the floor.\nPompeo Batoni was the leading portraitist in Rome and specialised in portraits of foreign visitors on the Grand Tour, who often posed with reminders of antiquity. The identity of this sitter is not given.',
  [sp(0.22, 0.33, 0.08, 'Antique bust', 'The classical bust and statuette are the sort of antique souvenirs a Grand Tour traveller would collect in Rome, and they mark the sitter as a man of education.'),
   sp(0.2, 0.56, 0.1, 'Gilded console', 'The carved and gilded table is in the lavish Roman rococo style, a sign of the rich setting.')])

A('MET10533', 'Mrs. Sylvanus Bourne',
  'An older woman sits in a green upholstered chair wearing a white cap, a thin white shawl and a satin gown of glossy brown, with a small book in her lap. A dark background throws the light fabrics forward.\nJohn Singleton Copley painted this in 1766 in Boston. He was the best portraitist in the American colonies and was famous for his ability to paint textures, from silk to skin, in a precise and almost tangible way.',
  [sp(0.67, 0.73, 0.07, 'Small book', 'The little black book in her lap is probably devotional, a sign of piety and sobriety suited to a woman of her position.'),
   sp(0.2, 0.85, 0.1, 'Satin gown', 'The shine on the brown silk is built with thin streaks of light paint, a skill for which Copley was admired.')])

A('MET10537', 'Samuel Verplanck',
  'A young man with a powdered wig stands against a dark ground in a plain red-brown coat with cloth-covered buttons, one hand holding a black hat and a lace ruffle at his cuff. His look is direct and calm.\nJohn Singleton Copley painted this in 1771. The simple composition and the dark background put all the attention on the sitter and on the fine detail of cloth and lace.',
  [sp(0.45, 0.68, 0.1, 'Buttons', 'The coat\'s round buttons catch the light in small highlights, a detail that gives the dark cloth a tactile quality.'),
   sp(0.8, 0.82, 0.08, 'Hat and cuff', 'The hand with a lace ruffle and black hat is painted with great delicacy and balances the dark coat.')])

A('MET10820', 'Mrs. Mary Arthur',
  'An elderly woman in a black dress and cap looks down at her knitting, the red wool and needles held in her wrinkled hands in the lower corner. The warm brown-gold ground is painted in broad, loose strokes.\nThomas Eakins painted this in 1900. He believed in painting people as they truly looked, and the lined face and plain black clothes are rendered with respect rather than flattery.',
  [sp(0.14, 0.9, 0.08, 'Knitting', 'The red wool and the needles are the only bright spot in the dark picture and show the habit of work that the portrait celebrates.'),
   sp(0.52, 0.12, 0.08, 'Black cap', 'The ribbon of her cap is painted with a few dark strokes against the lighter ground, a good example of how Eakins gave form to black clothing.')])

A('MET21693', 'Clouds',
  'A great white cumulus cloud with a soft grey underside towers over a thin line of low trees and a single small tree on the horizon. The rest of the sky is streaked with blue and grey.\nThomas Cole painted this oil sketch around 1838 on paper later mounted on canvas. Cole and other painters of the Hudson River School made quick studies from nature like this and used them as reference for larger landscapes.',
  [sp(0.6, 0.38, 0.12, 'Cumulus', 'The top of the cloud is built with thick dabs of cream and white, which catch light, while the base is a smooth blue-grey.'),
   sp(0.42, 0.86, 0.06, 'Lone tree', 'The one small tree at the horizon gives scale to the huge cloud and shows the width of the sky.')])

A('MET20639', 'Sketch for View from Mount Holyoke, Northampton, Massachusetts, after a Thunderstorm',
  'A broad river curves through a wide valley below a hillside, with storm clouds clearing at the left and bright sky opening on the right. Rich greens and yellows fill the foreground and a few tiny figures sit at the lower right.\nThomas Cole painted this oil sketch in 1836 as a study for his large picture known as The Oxbow, now also in the Metropolitan Museum. It shows how he planned the composition, including the sweeping bend of the Connecticut River.',
  [sp(0.6, 0.65, 0.1, 'The oxbow', 'The loop of the river is the feature that gave the finished painting its popular name, and here it is already the heart of the composition.'),
   sp(0.8, 0.86, 0.05, 'Tiny figure', 'A small figure with a red parasol sits at the viewpoint. In the finished painting, Cole included a small figure of the painter himself in this position.')])

A('MET10207', 'An Arctic Summer: Boring Through the Pack in Melville Bay',
  'A sailing ship pushes through broken pack ice beneath a towering ice cliff, while a dark storm cloud streams across the upper left and pink light spreads over the horizon. Chunks of ice litter the foreground.\nWilliam Bradford made repeated voyages to the Arctic in the 1860s, and in 1869 he took a steamer to Greenland with photographers to record the ice. This picture, dated 1871, shows that experience in a painted form.',
  [sp(0.73, 0.6, 0.07, 'The ship', 'The small ship in full sail is the only sign of people and gives the vast ice scale and a sense of danger.'),
   sp(0.42, 0.6, 0.1, 'Ice cliff', 'The cliff of ice shines against the dark rock and cloud behind, and the painter exaggerated the contrast to heighten the drama.')])

A('MET16345', 'Conversation Piece',
  'A bearded man dangles a pair of cherries above a baby held on its mother\'s lap while a table behind them is set with a red cloth, decanters and fruit. The mother wears a yellow-striped silk gown and a loose white blouse, and a small doll lies on the floor.\nLilly Martin Spencer painted lively scenes of American family life in the 1850s, and she gave them a humour and warmth that her buyers liked. The title suggests a casual scene of home life rather than a formal portrait.',
  [sp(0.49, 0.25, 0.06, 'Cherries', 'The father holds the cherries just out of reach and the baby stretches for them, the lively moment that makes the whole scene.'),
   sp(0.79, 0.94, 0.06, 'Doll on the floor', 'A small discarded doll at the lower right is a quiet clue that this is a family home with a child in it.')])

A('MET459031', 'Piazza San Marco, Venice',
  'A long view down the great square shows the arcades on both sides, the domes of the basilica at the far end, and the tall bell tower standing at the right. A large crowd of tiny figures in bright coats moves about the square under a cloudy sky.\nLuca Carlevaris painted this around 1709 and is regarded as the first of the Venetian view painters whose work Canaletto and Guardi later developed. The wide panoramic format fits the long, flat shape of the square.',
  [sp(0.48, 0.45, 0.09, 'The Campanile', 'The bell tower collapsed in 1902 and was rebuilt, so old paintings like this one show the original tower.'),
   sp(0.34, 0.6, 0.08, 'Domes of San Marco', 'The basilica\'s domes are shown at the far end of the square in pale colours, with the building seen from a low viewpoint.')])

A('MET459126', 'William Fraser of Reelig',
  'A young man with loose dark hair looks out from a dim brown ground, wearing a dark coat with brass buttons and a high white neckcloth. Warm light falls from the left across his face and the fabric.\nSir Henry Raeburn painted this in 1801 in Edinburgh. He was Scotland\'s leading portrait painter and used broad, square brush strokes and strong light from one side, giving his sitters a lively presence without fussy detail.',
  [sp(0.4, 0.52, 0.09, 'White neckcloth', 'The thick cloth around his neck is painted with big, quick strokes of white, a good place to see Raeburn\'s direct way of working.'),
   sp(0.8, 0.2, 0.1, 'Glowing ground', 'The warm glow of the background comes from thin brown layers and gives the picture its rich, dark mood.')])

A('MET459127', 'Lady Lemon',
  'A woman in a white gown trimmed with pale blue ribbons sits with her hands folded in a woodland setting, with trees and a cloudy sky behind her. Her powdered curls and dark neck ribbon give her a lively, fashionable look.\nGeorge Romney moved to London in 1762 and became one of the most sought-after portraitists in England, a rival of Reynolds and Gainsborough. This portrait dates to the mid to late 1780s and shows his smooth, simple approach to colour and design.',
  [sp(0.53, 0.63, 0.07, 'Blue sash', 'The sash and ribbons are the one strong colour in an almost white costume, and they tie the sitter to the pale sky behind.'),
   sp(0.2, 0.25, 0.1, 'Park setting', 'The trees and sky behind her are painted loosely and sketchily, so that the figure remains the sole subject.')])

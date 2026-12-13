N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
L=["Wikipedia: Carl Larsson","https://en.wikipedia.org/wiki/Carl_Larsson"]
def W(q,*extra): return [["Wikidata: "+q,"https://www.wikidata.org/wiki/"+q],L]+list(extra)

N['Q1800916']=dict(src=W('Q1800916',["Wikipedia: Gustav Vasa Enters Stockholm 1523","https://en.wikipedia.org/wiki/Gustav_Vasa_Enters_Stockholm_1523"]),about="""Gustav Vasa rides into Stockholm on a white horse in 1523, about to rule as king. Townspeople in dark robes wait on one side while soldiers with banners and garlands follow on the other, the whole procession spread beneath a great arch.
Larsson began planning the scene for the Nationalmuseum in Stockholm in 1897 but was not allowed to start work until November 1906. The canvases were largely finished a year later and hung on the museum walls in January 1908. Some fourteen metres wide, it turns a founding moment of Swedish history into a bright, decorative pageant.""",spots=[
sp(.51,.56,.09,"The new king","Gustav Vasa is picked out by his pale horse and light clothing against darker groups. His arrival in 1523 is remembered as the start of an independent Swedish monarchy under the house of Vasa."),
sp(.18,.62,.1,"Waiting dignitaries","The robed figures form a solemn, upright block that contrasts with the movement of the riders. Their stillness makes the approach of the new ruler read as a ceremony of welcome."),
sp(.77,.55,.12,"Soldiers and banners","Banners, lances and marching men give the right side its energy. Larsson's long experience as an illustrator shows in the clear outlines and flat colour that can be read from a distance."),
sp(.5,.2,.12,"Garlands","Green swags and hanging wreaths cross the upper part of the scene. They tie the picture to the architecture around it, as a wall painting made for a particular room must do.")])

N['Q52157977']=dict(src=W('Q52157977'),about="""The painter stands in a white smock and a wide black hat, holding up a grinning doll in red and green. Behind him lie the warm colours of his own home, so that the portrait shows artist, family life and workplace at once.
Larsson grew up in great poverty in Stockholm and became famous for watercolours of the contented household that he and his wife Karin, also an artist, made at Sundborn in Dalarna. This self-portrait of 1906 belongs to the celebrated collection of artists' self-portraits at the Uffizi in Florence.""",spots=[
sp(.48,.28,.11,"Face and hat","Larsson looks directly out through round spectacles. The broad dark brim gives the head a strong shape against the pale wall, a device suited to an artist trained in illustration."),
sp(.23,.7,.17,"The doll","The doll's cheerful face competes with the painter's serious one. It brings the nursery into a formal self-portrait, fitting for a man whose eight children were among his favourite models."),
sp(.47,.55,.14,"White smock","The long painter's smock is modelled with only slight shading. Its pale column runs down the picture and sets off the red cord at the collar and the bright colours of the toy."),
sp(.82,.25,.13,"Room behind","Doorways and furnishings place the sitter at home. The house at Sundborn, decorated by Carl and Karin together, became one of the most famous artists' homes in the world.")])

N['Q10697904']=dict(src=W('Q10697904',["Wikipedia (Swedish): Till en liten vira","https://sv.wikipedia.org/wiki/Till_en_liten_vira"]),about="""Lamplight fills a dining room in the evening while Karin Larsson prepares tea, toddy and liqueur for a game of vira, a Swedish card game. Two of the children sit in the foreground, and the card table waits beyond the doorway.
The room is in Lilla Hyttnäs, the house at Sundborn given to the couple by Karin's father, where they settled for good in 1901, the year of this painting. Larsson called the card table in the background the true sanctuary, arranged by himself. The picture was given to the Nationalmuseum in Stockholm in 1916.""",spots=[
sp(.34,.34,.08,"The lamp","The white globe of the oil lamp is the brightest point and the source of the warm glow. It gathers table, china and faces into one intimate evening scene."),
sp(.84,.28,.1,"Karin at work","Karin Bergöö Larsson was herself a trained artist, whose textiles and interiors shaped the home. Her own creative work went largely unrecognised until researchers took it up in the 1970s."),
sp(.45,.3,.1,"Through the doorway","The opening leads the eye to the further room where the card game will be played. Larsson often composed with one room seen from another, building depth out of everyday architecture."),
sp(.08,.5,.08,"A child at the table","The children of the household appear again and again in the Sundborn pictures. Their presence here suggests the end of the day, shortly before the adults sit down to their game.")])

N['Q17189257']=dict(src=W('Q17189257',["Wikipedia (Dutch): Brita aan de piano","https://nl.wikipedia.org/wiki/Brita_aan_de_piano"]),about="""A grand piano draped in green fills most of the tall sheet, and behind it only the top of a girl's head and a little of her face can be seen. She is Brita, the painter's daughter, at her practice.
Brita was fifteen in 1908, and her father described her in his diary as timid and shy, a character he suggests by letting the instrument almost hide her. The bold cropping, clear outlines and intense colour show the strong influence that Japanese prints had on Larsson after 1900. The watercolour is privately owned.""",spots=[
sp(.53,.22,.11,"Brita","Larsson's fifth child is all but concealed behind the music stand. Making the true subject small and half hidden turns a portrait into a study of her shyness."),
sp(.5,.63,.2,"Green cover","The long fall of green cloth is a large flat shape that dominates the lower half. Set against the orange wood, it gives the sheet its strong complementary colour scheme."),
sp(.71,.2,.11,"Flowers","The small bunch in a vase adds crisp detail and fresh accents near the girl's face. Watercolour allows the paper's brightness to shine through the petals and glass."),
sp(.28,.85,.13,"Gleaming floor","The floor seems to shine like water, unusual for a house of around 1900. The broad washes and open space recall the woodcut methods that the painter admired.")])

N['Q18587379']=dict(src=W('Q18587379'),about="""A dining room is drawn with clear outlines and flat colour: green panelling, a carved and painted table with a plant, small leaded windows and a red door with a motto above it. The room waits empty, apart from a small dark creature on the floorboards.
The watercolour belongs to the series A Home, the views of the family house at Sundborn that Larsson published as an album in 1899. The books made the decorating taste of Carl and Karin Larsson widely known and shaped ideas of Swedish interior design for generations.""",spots=[
sp(.4,.6,.16,"Painted table","The pale table with turned legs is the centre of the room. The Larssons happily mixed old pieces and peasant furniture with new designs, which was central to the look of their home."),
sp(.4,.2,.17,"Window panels","The row of small windows with pointed tracery is filled with figures and colour. Such painted and decorated details turned ordinary parts of the house into works made by the family."),
sp(.82,.45,.16,"Painted door","The framed red door with its small pictures and the French motto above shows how freely the couple decorated surfaces. The house became a showcase for art joined to daily life."),
sp(.56,.85,.06,"Visitor on the floor","A tiny animal near the table is an easy detail to miss. Small touches of life and humour are typical of the album, which presents the house as lived in.")])

N['Q18587412']=dict(src=W('Q18587412'),about="""Two girls stand with their backs half turned, busy at a task by the kitchen window. Around them are yellow panelled walls, a barrel, a red chair, a black iron range and a white cat watching from the right.
This watercolour is one of the sheets in A Home, Larsson's album of 1899 about the house at Sundborn in Dalarna and the family that filled it. He painted his children at everyday tasks, presenting work and domestic order as part of a happy life, far from the hardship of his own childhood in Stockholm.""",spots=[
sp(.4,.46,.15,"The two girls","One girl works while the smaller one watches closely. The children of the household often helped with farm and craft tasks, and their father recorded such moments instead of formal poses."),
sp(.87,.69,.13,"Iron range","The heavy black stove with its pots is drawn in patient detail. It was the working heart of a kitchen and makes a dark counterweight to the pale floor."),
sp(.91,.89,.06,"White cat","The cat sits by the range, a small spot of white that draws the eye into the corner. Its alert shape gives a touch of life to the foreground."),
sp(.56,.2,.14,"Window and curtain","Daylight enters behind the plants and short curtain and outlines the figures. Larsson used the white of the paper and thin washes to keep the whole room airy.")])

N['Q20782044']=dict(src=W('Q20782044'),about="""A young woman in a long white dress stands while an older woman in a blue patterned robe and white headcloth sits to fasten or adjust it. A pale sofa, a table with a lamp and a framed bird picture furnish the salmon-walled room.
The quiet moment of getting ready is painted with the thin outlines and clear watercolour washes for which Larsson is known. By 1908 his scenes of domestic life had made him one of Sweden's most popular artists. The sheet belongs to the Finnish National Gallery and is shown at the Ateneum in Helsinki.""",spots=[
sp(.68,.42,.14,"The bridesmaid","The standing figure in white is the calm vertical around which the scene is arranged. Her lowered eyes and the ribbon in her hair suggest preparations for a wedding."),
sp(.82,.6,.13,"Helper in blue","The seated woman's patterned blue garment is the busiest area of colour. Bent over her task, she turns a portrait-like scene into one of shared work."),
sp(.3,.68,.14,"Table and sofa","The older-style furniture with curved arms reflects the Larssons' liking for earlier Swedish pieces, which they combined with fresh, light colour throughout the rooms of their house."),
sp(.4,.18,.1,"Framed bird","The picture on the wall repeats the upright pose of the young woman in miniature. Pictures within pictures were a natural part of the interiors Larsson portrayed.")])

N['Q20064871']=dict(src=W('Q20064871'),about="""A small boy in a striped blouse sits on the ground with his arms round his knees, seen from behind and a little to one side. His name is lettered at the upper left, and the background is left almost bare.
Esbjörn, born in 1900, was the youngest of Carl and Karin Larsson's eight children and a frequent model for his father. The open ground, firm outline and close attention to the pattern of the cloth show Larsson's gifts as a draughtsman. Instead of a posed likeness, he records a child lost in his own thoughts.""",spots=[
sp(.58,.2,.12,"Turned head","Only the ear, cheek and cropped fair hair are visible. Even without a face, the pose conveys a boy watching something or simply daydreaming."),
sp(.64,.55,.17,"Striped blouse","The blue and white stripes follow the folds of the cloth and model the body with very little shading, a draughtsman's solution to showing volume."),
sp(.07,.17,.08,"Lettered name","Writing the sitter's name into the picture is a graphic touch that recalls Larsson's years as an illustrator and makes the sheet feel like a page from a family album."),
sp(.18,.64,.13,"Worn shoes","The sturdy shoes, tucked in towards the viewer, are drawn with as much care as the head and keep the figure firmly on the ground.")])

N['Q75102600']=dict(src=W('Q75102600'),about="""In a studio with timber walls a model takes a break at a red table and writes a postcard, unclothed between sittings. An easel with a picture stands to the left, a mirror returns her profile and flowers brighten the corner.
The scene shows the working day behind a painting: the pause, not the pose. Larsson combines pencil, ink and colour washes with the crisp contours and strong reds that mark his mature style. The work of 1906 belongs to the Thiel Gallery in Stockholm, formed by the collector Ernest Thiel.""",spots=[
sp(.16,.4,.13,"Picture on the easel","The canvas at the left reminds the viewer that this is a place of work. It sets a painted figure beside the living one, who has turned from posing to her own affairs."),
sp(.52,.18,.1,"Mirror","The reflection gives a second view of the writer's head. Studio mirrors let painters study a sitter from two sides and here deepen the shallow wooden room."),
sp(.36,.4,.09,"Red chair","The bright red chair and table form the strongest colour in the sheet. Their straight lines frame the pose and are characteristic of furniture in Larsson's interiors."),
sp(.84,.33,.12,"Flowers","The cut flowers in a vase give the corner a fresh accent and balance the easel opposite, showing the artist's feeling for decorative arrangement.")])

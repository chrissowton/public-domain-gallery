import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('CMA171586', """In a railway carriage compartment, a man in a top hat, a grey coat and checked trousers leans close to a young woman in a big red hat and a frilly collar, who tilts her face to his. A third hat can be seen through the window of the door behind them, and a rolled newspaper lies on the seat. Their gloves are tossed down beside them, and a small note at the lower right credits the drawing to Steinlen.

The lithograph of 1897 is a colour illustration printed in the magazine Gil Blas illustré for a story called Une curiosité by Alexandre Hepp.""",
[sp(0.27,0.27,0.15,"A couple close together","The man's moustached face and the woman's curls nearly touch. Her red hat and white ruff stand out against his dark top hat."),
 sp(0.78,0.27,0.1,"A hat in the window","On the right, the window shows the crown of another hat. Someone is outside the compartment, near the couple."),
 sp(0.3,0.72,0.15,"Checked trousers and a pink skirt","The man's trousers are drawn in a grid of fine lines. The woman's wide skirt is tinted pale pink.")],
src=S('CMA171586'))
add('CMA79380', """A tall, thin girl in a long, loose coat stands at the right with a baby in her arms, both looking out with wide, serious eyes. Her hair is cut straight and falls over her forehead. At her feet a small shaggy dog lies stretched out looking back at her, and a pair of wooden clogs sits near her feet. The whole print is made of fine drypoint lines in a warm brown on a pinkish paper, and the signature is at the upper left.

Steinlen made the drypoint in 1913 and titled it The Big Sister (La grande soeur). The girl is the baby's elder sister, who is looking after it.""",
[sp(0.7,0.2,0.13,"A girl holding a baby","The two faces are close together, with big eyes and pale skin. The girl's tired look makes her seem older than she is."),
 sp(0.31,0.67,0.12,"A small shaggy dog","The dog lies on the ground with its head up and looks at the viewer. Its fur is drawn with quick, scribbled lines."),
 sp(0.72,0.55,0.15,"A long, loose coat","The coat falls in long vertical lines to her feet. It is much too large for the girl.")],
src=S('CMA79380'))
add('CMA79379', """A young woman in a long, dark skirt and a small hat walks along a street at night, holding her skirt and an umbrella as a strong wind blows across the picture and whips her clothes to the right. Her face is pale and tense against the smoky background of black crayon. Behind her at the upper right, faint figures and building shapes disappear into the dark. The signature is in the lower right.

The lithograph of 1911 is printed on a thin sheet of Chinese paper, mounted onto the heavier sheet, and is titled In the Street (Dans la rue).""",
[sp(0.36,0.22,0.1,"A pale, tense face","She looks straight ahead with wide eyes under her hat. Her face is the lightest part of the picture."),
 sp(0.5,0.62,0.18,"A skirt blown by the wind","The long skirt streams out behind her in black, billowing shapes. The crayon strokes slant in the same direction."),
 sp(0.67,0.27,0.1,"Faint figures in the dark","At the upper right, ghostly shapes of people and buildings are barely visible. They add a feeling of the city at night.")],
src=S('CMA79379'))
add('CMA103315', """In a dark room, a woman sits bent forward on a rush-seated chair, her hair coming loose, holding a sick child in her lap and pressing her cheek to its head. The mother's white blouse is the brightest thing in the picture, and the rest of the scene is built from soft, smoky aquatint tones. A black doorway or wall fills the right side of the plate.

Steinlen made the aquatint in 1902, and titled it The Sick Child. The print is numbered and signed in pencil below the plate.""",
[sp(0.48,0.3,0.12,"A mother bent over her child","The mother's head and shoulders curve over the child. Her white sleeve and blouse are the only bright areas."),
 sp(0.4,0.5,0.08,"A sick child in her lap","The child's small head rests against the mother's arm. It is drawn in a few soft tones."),
 sp(0.78,0.45,0.15,"A black opening","The dark area at the right is a door or a wall in deep shade. It closes in the scene and adds to its gloom.")],
src=S('CMA103315'))
add('CMA79376', """A tall, bearded man in a black hat and a dark coat stands at the right, facing the viewer with a sad, steady gaze. Behind him a stream of people hurry along a Paris boulevard in the dark, a woman in the foreground bending forward in the wind with her skirt blowing, and a line of street lamps glows in the distance. Lettering at the upper right reads Jehan Rictus, and in the lower right les Soliloques du Pauvre, dessins de Steinlen.

The lithograph of 1903 is titled Paris by Night (Paris la nuit), and is a cover design for the poet Jehan Rictus's book of verse.""",
[sp(0.66,0.3,0.15,"A bearded man in a black hat","The man's pale face stands out against the dark coat. His eyes look straight at the viewer."),
 sp(0.22,0.5,0.15,"A woman walking in the wind","The woman in the foreground leans forward as she walks. Her skirt blows behind her in a dark swirl."),
 sp(0.78,0.65,0.13,"Title lettering","The title of the book is lettered in tall, narrow capitals. It sits in the dark area beside the man.")],
src=S('CMA79376'))
add('CMA167931', """A bright, many-coloured poster shows a ballerina in a short white tutu with a loose orange-and-yellow kimono over her shoulders and her hand raised to her hair. Behind her a vast open fan curves across the middle, and a crowd of dancers in white skirts moves toward the right under a night sky with a full moon and pine branches. The whole scene is framed in bamboo poles, with the title LE RÊVE in a panel across the top and Académie Nationale de Musique above it. Credits for the authors and the composer L. Gastinel are lettered in a red band near the bottom.

Steinlen made the colour lithograph in 1891, printed by Gillot for the publisher G. Hartmann.""",
[sp(0.25,0.55,0.17,"A dancer in a kimono","The ballerina wears a tutu under a wide, patterned kimono. Her pose is relaxed and a little playful."),
 sp(0.65,0.4,0.15,"A giant fan","The fan is drawn with bold orange and cream ribs. Small figures in the same colours seem to dance on its surface."),
 sp(0.57,0.15,0.13,"The title in a panel","The words Le Rêve fill a banner at the top. The letters are drawn in an art-nouveau style, with swelling curves.")],
src=S('CMA167931'))
build('st6')

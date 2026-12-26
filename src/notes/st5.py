import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('CMA103317', """Two men in hats hurry along a dark, wet Montmartre street, bent forward against the weather. One is dressed in pale clothes that catch the light, and the other follows in dark. A street lamp throws a glow over a brick wall and a row of low houses at the upper left, and the pavement is a mass of slanting crayon strokes that suggest rain or wind. The signature is in the lower right.

The lithograph of 1896 is titled La rue Caulaincourt, after a street in Montmartre, the district where Steinlen lived and worked.""",
[sp(0.44,0.5,0.17,"Two men hurrying past","The men lean forward as they walk, one lit from the side and the other in shadow. Their hats are pulled low."),
 sp(0.69,0.18,0.1,"A street lamp","The lamp is the main source of light, and it glows against the dark wall behind. Its rays are scratched out of the crayon."),
 sp(0.3,0.17,0.1,"Low houses in the night","Small roofs and fences are drawn in fine lines at the far side of the street. They are only half visible in the dark.")],
src=S('CMA103317'))
add('CMA103314', """A crowd of men, women and children gathers in a circle on a Paris street at night, lit from the middle, where the singers stand. Behind them rise tall apartment blocks with rows of windows, and a few lamps glow in the gloom. The plate is surrounded by a wide margin, and in the lower right an inscription in the artist's hand is dated 30 October 1903.

The etching, from 1902, is titled Little Street Singers. Steinlen often drew the entertainers and the poor people who stopped to listen to them.""",
[sp(0.45,0.62,0.15,"A crowd around the singers","The audience stands tightly packed in a ring, their faces turned toward the centre. A pool of light picks out the heads."),
 sp(0.5,0.3,0.14,"Tall apartment blocks","The buildings are pale rectangles with windows, scratched out of the dark ground. They make a wall around the street."),
 sp(0.78,0.9,0.08,"A handwritten dedication","The inscription is signed by Steinlen and dated 1903. It records a visit of that day.")],
src=S('CMA103314'))
add('CMA144659', """A refugee family walks down a country road lined with tall, bare trees. A father in a cap and long coat carries a child in a blanket on his shoulder, a boy holds a bundle at the left, and a mother in a headscarf, with a baby and two daughters, follows at the right, one with a basket on her arm. The road is drawn with strong diagonal lines, and the whole print is printed in a warm brown.

Steinlen made the etching and aquatint in 1915, early in the First World War, and titled it Refugee Family.""",
[sp(0.38,0.4,0.15,"A father carrying a child","The man holds the sleeping child against his shoulder and looks straight ahead. His long coat is drawn with heavy diagonal lines."),
 sp(0.78,0.5,0.15,"A mother and daughters","The women and girls in shawls and caps walk close together. One carries a basket and another leads a smaller child."),
 sp(0.55,0.12,0.12,"A line of bare trees","The tall tree trunks run along the top of the sheet. Their long vertical lines contrast with the slanting road.")],
src=S('CMA144659'))
add('CMA124712', """A thin boy in pale clothes sits on the grass in the foreground with his hands clasped between his knees and a worn wooden clog beside his bare foot. He looks out with a worried expression, under a darkening sky, and behind him a small factory with a red roof and a line of trees lies on the horizon. At the top, in bold letters, is Le Journal, 5 centimes, and under it the red words Le Coupable. At the bottom: Roman inédit de François Coppée.

The 1896 lithograph is a poster advertising a new novel by François Coppée in the newspaper Le Journal.""",
[sp(0.35,0.36,0.1,"A boy with a worried face","The boy's eyes are wide and his lips are tight. His hair is cropped short, as if he has just been sent away."),
 sp(0.42,0.76,0.12,"A wooden clog","One foot is bare and the other has a heavy clog beside it. The shoes mark him as a child of poor parents."),
 sp(0.5,0.2,0.15,"A title in arched red letters","The words Le Coupable curve across the sky in big red capitals. The title is shaped to follow the boy's head.")],
src=S('CMA124712'))
add('CMA104896', """Two men sit side by side on a bench, drawn in soft black crayon on warm paper. The one at the left, in a cap and a heavy coat, leans back with his eyes closed. The other sits more upright in a cap, with a hooked walking stick between his hands, his long legs stretched out in front of him and his gaze fixed on the distance. The artist has signed and dated the sheet 1915.

The lithograph is titled Convalescents. Its date places it in the first year of the First World War, when many soldiers were recovering from wounds.""",
[sp(0.22,0.35,0.2,"A man at rest","The man on the left slumps back in his thick coat. His face is half in shadow under the cap."),
 sp(0.55,0.15,0.1,"A man looking ahead","The second man's profile is thin, with a sharp nose and a small moustache. He seems lost in thought."),
 sp(0.75,0.78,0.12,"Boots stretched out","The two men's boots reach out at the lower right, heavy and big. The long diagonal of the legs leads across the page.")],
src=S('CMA104896'))
add('CMA124711', """A young woman in a long white gown and a veil that falls from a headband stands at the edge of a Greek temple porch with her hands at her sides, looking serious. Behind her a procession of women in white raise their arms as they walk beside the sea, and rocks and shrubs fill the foreground. A band along the top reads Académie Nationale de Musique, and large lettering at the lower right gives the title HELLÉ, with the composer Alphonse Duvernoy and the librettists C. du Locle and Ch. Nuitter.

The 1896 colour lithograph is a poster for the four-act opera Hellé at the Paris Opéra.""",
[sp(0.27,0.4,0.17,"A veiled woman in white","The heroine's veil and gown fall in long, clean lines. She stands at the front of the porch and looks out at the viewer."),
 sp(0.72,0.38,0.14,"A procession by the sea","A line of women in white walk toward the water with their arms lifted. They are drawn small and pale at the right."),
 sp(0.72,0.77,0.12,"The title in bold lettering","The word Hellé is written in thick black letters with swelling curves. It fills the lower right corner.")],
src=S('CMA124711'))
build('st5')

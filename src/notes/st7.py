import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('CMA124708', """Two men in the lamplight lean close together in conversation. The one at the left has a tall black top hat, a waxed moustache, yellow gloves and a pale checked cape, while the other, in a small cap, a dark jacket and a red scarf, whispers into his ear with a hand to his mouth. A street lamp glows at the upper left, and the background is a speckled grey. The names MOTHU et DORIA are lettered across the top in large capitals and SCÈNES IMPRESSIONNISTES across the bottom.

The colour lithograph, dated 1893, is a poster for a performing duo whose act was billed as impressionist scenes.""",
[sp(0.35,0.28,0.13,"A man in a top hat","The man's moustache is stiffly waxed and his gloves are bright yellow. His elegant cape is patterned with a red check."),
 sp(0.55,0.4,0.13,"A whispering companion","The second man leans in with a hand beside his mouth. A red scarf shows under his jacket."),
 sp(0.47,0.76,0.14,"The act's billing","The words Scènes impressionnistes are drawn in hand-made capitals. The letters are tall, narrow and slightly uneven.")],
src=S('CMA124708'))
add('CMA124709', """At a table, a young woman in a red blouse and a girl with red hair share a cup of chocolate, and a big black cat with a white patch on its chest sits at the table's edge and looks into the girl's saucer. In front of them is a tin of the product, and the girl is spooning her drink with a careful, pleased look. The title fills a golden-brown panel at the top, reading Compagnie Française des Chocolats et des Thés, and the printer's line, Imprimerie Courmont Frères, Paris, is at the bottom.

Steinlen designed the colour lithograph poster in 1895.""",
[sp(0.62,0.42,0.13,"A girl with a cup of chocolate","The girl's rosy cheeks and orange hair stand out. She bends toward her saucer with a serious expression."),
 sp(0.27,0.72,0.13,"A black cat at the table","The cat sits at the edge and watches the girl's cup. Its fur is drawn in thick black lines with a white patch."),
 sp(0.5,0.17,0.15,"A title in curling letters","The company's name is drawn in big letters with swelling curves. The words Chocolats and Thés are the largest.")],
src=S('CMA124709'))
add('CMA133685', """A stout workman in a dark jacket, waistcoat and loose trousers stands on a country road with his cap in one hand and a folded paper in the other, his face heavy and serious. Behind him a wire fence runs beside a field and a factory with tall chimneys sends up smoke on the hill. The drawing is in black crayon with touches of grey wash, and the signature is at the lower right.

Steinlen's lithograph of 1899 is titled L'Honnête ouvrier (The Honest Worker). It was published as the cover of an anarchist paper, La Feuille.""",
[sp(0.38,0.22,0.1,"A workman's heavy face","The man's face is thick-set and moustached. His expression is calm and a little weary."),
 sp(0.78,0.16,0.14,"A factory with smoking chimneys","Chimneys and brick walls fill the horizon at the right. Black smoke rises from them in a thick cloud."),
 sp(0.4,0.6,0.12,"A cap and a folded paper","He holds his cap in one hand and a paper in the other. Both are drawn with a few strokes.")],
src=S('CMA133685'))
add('CMA167909', """A dense crowd of men in dark caps, hats and coats walks toward the viewer, filling the whole sheet from edge to edge. Their faces are lit from the side and worn, one bald man at the left looks sharply to the side, and the rest are in deep shadow. A stick or tool is carried over a shoulder at the lower right. The crowd is drawn in soft black crayon and the signature is in the lower right corner.

Steinlen made the lithograph in 1903. Its title is Ouvriers sortant de l'usine (Workers Leaving the Factory).""",
[sp(0.21,0.27,0.1,"A bald man looking aside","The man's bald head and lined face catch the light. He turns his head to look at something outside the picture."),
 sp(0.55,0.3,0.13,"Faces under caps","A row of faces looks forward from under hat brims. Their eyes are in dark shadow."),
 sp(0.4,0.75,0.17,"A mass of dark coats","The lower half of the picture is made of overlapping black coats. The figures merge into one body of workers.")],
src=S('CMA167909'))
add('CMA79377', """Soldiers in steel helmets march in a thick column across the top of the sheet, their rifles slanting over their shoulders, while in front of them a woman in a headscarf struggles along carrying a huge bundle. A man in a dark hat and heavy coat walks beside her, and the lower half of the sheet dissolves into quick diagonal crayon strokes of movement. A French caption in handwriting runs across the bottom.

The 1916 lithograph belongs to Steinlen's series War Sketches and is titled The Two Processions (Les deux cortèges), a meeting of soldiers and civilians on the road.""",
[sp(0.35,0.28,0.17,"A column of helmeted soldiers","The men's helmets and the lines of their rifles repeat across the top. The soldiers are drawn as one tight mass."),
 sp(0.58,0.5,0.15,"A woman with a bundle","The woman carries her belongings in a huge, pale bundle. Her scarf covers her head and her face is turned to the soldiers."),
 sp(0.68,0.3,0.1,"A man in a dark hat","The man beside her wears a hat instead of a helmet. His heavy coat is a dark patch among the soldiers.")],
src=S('CMA79377'))
add('MIA120322', """Two men talk in a field, drawn in bright, flat colours. At the left, a tall man with a long red beard in a white coat, a straw hat and checked trousers stands with a hand to his chin, while at the right a peasant in a blue smock, with his sleeves rolled up and a green hat, bends over a spade in the ploughed earth. Behind them a green hill rises to a village of white houses under a pale sky. The name Pierre is written at the lower left.

The lithograph of 1893 is titled Le député aux champs (The Deputy in the Fields), a scene of a politician visiting a farm worker.""",
[sp(0.31,0.3,0.12,"A bearded man in a white coat","The deputy wears a white jacket and a bright checked trouser. He listens with his hand at his beard."),
 sp(0.6,0.5,0.12,"A peasant with a spade","The labourer is bent forward, his blue clothes covered in earth. He keeps digging as he talks."),
 sp(0.55,0.2,0.1,"A village on the hill","A cluster of white houses sits on the green hillside. It makes a calm background.")],
src=S('MIA120322'))
build('st7')

import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('NGA166147', """A black cat with a halo of red lace-like rays around its head sits upright on a red block, its fur bristling along its back and its long whiskers curling out from a prim face. Bold hand-lettering fills the poster: PROCHAINEMENT at the top, then la très illustre Compagnie du CHAT NOIR, avec ses pièces d'ombres célèbres, ses poètes, ses compositeurs, and on the red block the name Rodolphe Salis. A printer's line runs up the right edge.

Steinlen made the colour lithograph in 1896. It announces a coming appearance of the Chat Noir company, the Montmartre cabaret founded by Salis in 1881.""",
[sp(0.3,0.4,0.2,"A black cat with a halo","The cat's body is a flat black silhouette, with a few thin lines for fur. The red ring behind its head is patterned like a window."),
 sp(0.77,0.4,0.15,"Lettering for Chat Noir","The words Chat and Noir are drawn in tall, narrow capitals that fill the right side. Red script lines list the company's attractions."),
 sp(0.5,0.86,0.14,"The name of the founder","The name Rodolphe Salis is lettered across the red block under the cat. The cat's tail curls through the letters.")],
src=S('NGA166147'))
add('NGA93911', """At the right a distinguished grey-haired man in a dark coat stands in profile with his hand on a ledge, facing a packed, noisy crowd whose faces and upraised arms are drawn in heavy black crayon. The title L'Ennemi du peuple is lettered across the top. A panel at the lower right reads donné par l'Œuvre, le 18 février 1899, followed by a list of the roles and the actors.

The lithograph is a programme design for Ibsen's play An Enemy of the People, staged in Paris in 1899. The crowd meeting scene of the play is the picture's subject.""",
[sp(0.77,0.22,0.12,"A speaker facing the crowd","The man stands calm and upright while the crowd around him shouts. His profile is the most clearly drawn part of the picture."),
 sp(0.3,0.5,0.2,"A shouting crowd","Heads, hats and raised arms are heaped together in the dark. A few faces, with open mouths, can be made out."),
 sp(0.82,0.75,0.15,"A cast list","The printed panel lists the characters on the left and the actors on the right. The first name is Dr Thomas Stockmann.")],
src=S('NGA93911'))
add('NGA66755', """A brown tabby cat sprawls on its side across a rose-red cushion, its head turned to the viewer with narrow yellow eyes and a pink nose, and its front paw dangling over the edge. The fur is built up in layers of brown, tan and black, with thick stripes down the body, and the background above the cushion is a plain grey-brown. A small monogram sits at the upper right.

The colour lithograph is titled Winter: Cat on a Cushion (L'hiver: chat sur un coussin). Cats were a favourite subject of Steinlen, who drew them throughout his career.""",
[sp(0.55,0.15,0.14,"A tabby face with yellow eyes","The cat's eyes are narrow slits of yellow. Its ears have tufts of lighter fur."),
 sp(0.85,0.42,0.1,"A paw over the edge","The front paw hangs over the cushion, with its pads showing. It makes the cat look relaxed and heavy."),
 sp(0.7,0.75,0.17,"A rose-red cushion","The cushion is a flat field of pink and red, scratched with pale marks. It sets off the cat's dark fur.")],
src=S('NGA66755'))
add('NGA143703', """Two men in profile lean their heads together. The one in front has a cloth bound around his head, his eyes closed and his mouth slightly open, while a companion in a soldier's cap looks past him with a stern face and supports him. Their faces are modelled in white and black chalk on a blue-grey paper, and loose curving lines run around them as a background.

Steinlen made the drawing in 1916, during the First World War. It is titled A Wounded Soldier and His Comrade.""",
[sp(0.19,0.38,0.15,"A bandaged head","The wounded man's head is wrapped in white cloth. His closed eyes and open mouth make him look exhausted."),
 sp(0.7,0.3,0.15,"A comrade in a cap","The second soldier's face is shown in sharp profile, with a high cheekbone and a long nose. He looks ahead rather than at his friend."),
 sp(0.5,0.8,0.18,"Loose chalk lines","The bodies and the background are sketched with swirling lines. They leave the lower part of the picture unfinished.")],
src=S('NGA143703'))
add('NGA56800', """A stout policeman in a dark double-breasted uniform, a kepi and a belt with a holster stands with one hand on his hip and the other loosely closed at his side. He has a heavy moustache and a stern expression. Behind him a crowd of lightly sketched people in hats stands in a wide square before large buildings, drawn in thin, faint lines so that the policeman looks like the only solid figure.

The lithograph is titled Peace in the Streets. A small monogram appears in the lower left.""",
[sp(0.4,0.15,0.1,"A face with a moustache","The policeman's face is broad and unsmiling, under a small round cap with a badge. The moustache curls out at both sides."),
 sp(0.46,0.42,0.15,"A uniform with brass buttons","Two rows of buttons run down the dark coat. The belt and the holster at his hip are drawn in bold black."),
 sp(0.85,0.25,0.12,"A sketched crowd","The people behind him are drawn in a few light strokes. They seem to be waiting on the far side of the square.")],
src=S('NGA56800'))
add('CMA170046', """A dense group of severed heads, shown from different angles and with different expressions, fills a dark rectangle: a bald man with a grimace, women with long hair hanging loose, a child with open eyes, and others with their mouths open. Blood drips from their necks, and a hand holding a knife appears at the upper left. The signature is in the lower right.

Steinlen's lithograph of 1897 is titled Ten Assassinations for a Penny. It was printed in the anarchist journal La Feuille, where his drawings commented on the articles of the editor Zo d'Axa, and it mocks the press's appetite for crime stories.""",
[sp(0.42,0.2,0.15,"A bald head with a grimace","The head at the top has a bald crown and a frowning face. It hangs by its hair like those around it."),
 sp(0.4,0.48,0.12,"A head with wide eyes","In the centre, a dark-haired head looks out with its mouth open. The strong light and shade make it look like a mask."),
 sp(0.2,0.72,0.12,"A child's face","At the lower left, a smaller head has soft features and a startled stare. Its youth makes the scene more disturbing.")],
src=S('CMA170046'))
build('st4')

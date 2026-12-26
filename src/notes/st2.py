import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('NGA10522', """Three figures meet on a bare shore under a pale sky. Two men in worn coats and caps stand close together at the left, leaning on sticks, one with a raised hand as if in the middle of speaking. At the right a third man with long hair and a beard sits on the ground in a loose cloak and looks up at them. Behind them the flat grey sea reaches to a low horizon.

Steinlen made this etching with drypoint in 1912. It is titled Three Companions (Les trois compagnons), and the dense, scratched shading of the standing men contrasts with the open space around them.""",
[sp(0.38,0.5,0.17,"Two men with sticks","The standing men lean toward one another, one gesturing as he talks. Their coats are built from thick crosshatched lines."),
 sp(0.75,0.5,0.15,"A seated man with long hair","The third man sits with his legs drawn up, wrapped in a long cloak. His thin face is turned up toward the others."),
 sp(0.2,0.62,0.1,"A flat sea behind","The water behind them is only a band of fine horizontal lines. A few small boats are barely visible on it.")],
src=S('NGA10522'))
add('NGA10523', """Five French soldiers stand on a street at night in long greatcoats, steel helmets, packs and canvas bags, talking before they head off. One at the right leans on a stick and walks past, and a dim row of buildings with a few lamps fills the dark background. A column of small sketched heads runs down the left margin of the sheet, studies of faces in caps and helmets. The signature and date 1916 are in the lower right.

It is titled Soldiers on Leave, Night Scene (Permissionnaires, effet de nuit), an etching made during the First World War, when Steinlen drew soldiers and refugees from life.""",
[sp(0.45,0.55,0.2,"Soldiers in greatcoats","The men's coats hang in heavy folds, and their packs and bags swing against their hips. Each wears a steel helmet or cap."),
 sp(0.85,0.5,0.14,"A soldier with a stick","The man at the right leans on a walking stick as he passes. His coat is tied up and his head is turned away."),
 sp(0.08,0.35,0.09,"Sketched faces in the margin","The small heads along the left edge are quick studies of faces, with moustaches and caps. They show how Steinlen prepared the figures.")],
src=S('NGA10523'))
add('NGA10524', """A group of ragged men and women stands and kneels in a crowd at the foot of a stone parapet, their dark clothes and faces smudged by crayon. A man in a cap at the centre looks out toward the viewer, a woman kneels with her head down at the left, and more figures crowd in behind. Beyond them, in the light, stands a grand palace with many windows and a few small carriages in front of it.

The lithograph of 1908 is titled Misery and Splendor (Misère et splendeur). The contrast of rich buildings and the poor is the whole point of the picture.""",
[sp(0.33,0.27,0.2,"A grand palace in the light","The long façade with its pillars, windows and roofs is drawn in fine, pale lines. It is the only bright area in the picture."),
 sp(0.72,0.42,0.18,"A crowd of the poor","The men's dark bodies are almost merged into one mass. A few faces show out of the shadow."),
 sp(0.25,0.65,0.15,"A woman kneeling","She kneels with her head bent and her face hidden. Her pose shows more of her despair than the faces of the others.")],
src=S('NGA10524'))
add('NGA10526', """A bald man with a high forehead, a grey goatee and a white collar looks straight out of a dark, scribbled background. His shoulders are in shadow, and the soft crayon strokes make his face seem to rise out of the dark. The lower left corner has a signature in lettering reading Th-A. Steinlen, Paris, 1905, and a second signature appears in pencil under the print.

This lithograph is a self-portrait. In 1905 Steinlen was in his forties, a well-known illustrator and poster artist in Paris.""",
[sp(0.5,0.33,0.2,"A careful, direct look","The face is lit from the left, with deep shadow around the eyes. The expression is calm and rather severe."),
 sp(0.27,0.89,0.1,"A lettered signature","The artist signed in large letters and dated the print, in the lower left corner. It is part of the design."),
 sp(0.5,0.7,0.2,"A dark coat and collar","The coat is a mass of black crayon marks in which a white collar shows. It forms a base for the head above.")],
src=S('NGA10526'))
add('NGA10528', """A single walker with a pack on his back crosses a wide, flat plain toward a farmhouse and a few trees. A huge storm cloud fills the sky above, and thin rays of sunlight slant down through the gap beside it. The earth is covered with fine curved strokes, darker in the foreground and lighter toward the horizon.

Steinlen made this landscape etching with drypoint, and gave it the title Thunder Storm (Temps d'orage). It is quite different from his pictures of city streets, and shows the same attention to ordinary people in the countryside.""",
[sp(0.63,0.72,0.09,"A lone walker","The small figure with a pack walks along the track. He is much smaller than the sky above him."),
 sp(0.74,0.63,0.1,"A farmhouse and trees","A low house with a big roof and a clump of trees stand on the horizon. It is the destination of the walker."),
 sp(0.6,0.3,0.17,"A thunder cloud","The cloud is built from short curved strokes and has rays shining below it. It is the largest and darkest shape in the picture.")],
src=S('NGA10528'))
add('NGA10529', """On a high road above a wide, hazy plain, a woman in a headscarf with a baby on her arm raises her hand as she speaks to an old man leaning on a staff with a heavy bundle on his back. A small child holds her skirt and looks down at the ground. Fields with haystacks stretch behind them to a distant town on the horizon, and long shadows fall across the road.

The etching with drypoint, dated 1914, is titled The Distant City (La ville lointaine). The signature and date are in the lower right.""",
[sp(0.37,0.4,0.15,"A mother with a baby","The woman's hand is raised in a gesture, perhaps of pointing or asking. A baby rests against her shoulder."),
 sp(0.62,0.4,0.15,"An old traveller with a bundle","The old man's back is bent under a big sack. He leans on a long stick and wears a straw hat."),
 sp(0.22,0.72,0.1,"A small child","The little child clings to its mother's skirt. The child's hair and hands are drawn with a few quick lines.")],
src=S('NGA10529'))
build('st2')

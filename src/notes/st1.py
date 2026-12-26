import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('NGA10515', """A mother in a headscarf and long skirt walks along a wet, windswept road with her three children, carrying a baby and a heavy bundle. A boy with a sack on his back strides at the left, a small child holds his hand, and a girl at the right leans into the wind with her own bundle. The road shines with reflections, and a row of poplars bends in the gale at the upper right.

Théophile Alexandre Steinlen made this etching and aquatint in 1915, during the First World War, when he often drew refugees and poor families. The signature appears twice, once in the plate and once in pencil.""",
[sp(0.41,0.45,0.17,"A mother with a baby","The mother wraps her baby in her shawl and carries a bundle on her hip. Her head is bowed against the rain."),
 sp(0.17,0.55,0.13,"A boy with a sack","The boy at the left walks with a sack over his shoulder and his hands deep in his pockets. His long stride makes him seem the leader of the group."),
 sp(0.88,0.28,0.12,"Poplars in the wind","A line of tall trees bends to the right in the storm. Their leaning shapes show the wind without any other detail.")],
src=S('NGA10515'))
add('NGA10517', """Crowded shoulder to shoulder, a line of poor people hold out their bowls to a young woman ladling soup from a large pot. She wears a white blouse with a wide collar and a bonnet, and leans down with a gentle look. A small girl in profile holds her bowl up, an old man with a bent head waits behind her, and a boy stands with his back to the viewer. The words en attendant! are written in the upper left, and the signature is in the lower right.

The lithograph, from 1895, is titled Waiting (En attendant) and shows Steinlen's lifelong concern for the Parisian poor.""",
[sp(0.7,0.17,0.15,"The woman with the ladle","She serves the soup with a calm, kind expression. The bright white of her blouse stands out against the dark crowd."),
 sp(0.33,0.5,0.13,"A girl holding up her bowl","The child stretches her bowl up to the ladle. She is drawn in profile with a thin face and untidy hair."),
 sp(0.7,0.75,0.17,"The soup pot","The big iron pot steams in the middle of the lower half. The people crowd around it with their bowls.")],
src=S('NGA10517'))
add('NGA10518', """Three schoolgirls in long capes walk toward the viewer arm in arm, laughing and talking, their curly hair loose on their shoulders. The one nearest the viewer carries a book under her arm. Behind them, further groups of girls in dark coats follow along a wide pavement, and a row of railings or trees runs along the top of the sheet. Strong diagonal lines in the foreground suggest the girls' hurrying movement.

Steinlen made this etching in 1911. The title is Girls Coming from School, in French Gamines sortant de l'école, and the print is tinted with a warm plate tone.""",
[sp(0.41,0.45,0.17,"Three girls arm in arm","The three girls' heads are close together as they chatter. Their capes and long dresses nearly merge into one dark shape."),
 sp(0.85,0.23,0.17,"A crowd of schoolgirls","At the right, a procession of smaller figures in dark coats walks in a row. They are drawn with a few quick lines."),
 sp(0.12,0.13,0.12,"Girls in the distance","At the upper left, a few more girls cross the pavement. They give the scene depth and show a busy street.")],
src=S('NGA10518'))
add('NGA10519', """A bearded, almost bald man in a long robe stands with both arms flung wide and his face lifted, speaking to a crowd that gathers at the right. The listeners are packed closely together: men in caps and hats, and women with their heads turned up toward him. The speaker and the crowd are drawn in dark, dense hatching against a shadowed background, while the rest of the sheet is left empty and a faint sketch of another head hovers at the left.

The etching of 1902 is titled Prophet (Le prophète), and Steinlen's quick, nervous lines give the scene its feeling of passion.""",
[sp(0.52,0.3,0.15,"A prophet with raised arms","His arms are spread out and his head is thrown back as he speaks. The long robe falls in a few thin vertical lines."),
 sp(0.85,0.5,0.15,"A crowd of listeners","Men and women crowd into the lower right corner and look up at the speaker. Their faces are drawn with dark, close-set strokes."),
 sp(0.42,0.4,0.1,"A faint sketched figure","A lightly drawn head and shoulders at the left are only half finished. They show the outline Steinlen began before the plate was worked up.")],
src=S('NGA10519'))
add('NGA10520', """A family sits close together on a bench in a bare field. A gaunt, bespectacled man in a cap and worn coat holds a small child on his knee, an old woman in a headscarf sits at his side with her hands on her lap, and a girl at the right carries a baby. Another child kneels at the lower right, holding a few small flowers. A bundle lies behind them and a lone farmhouse is drawn on the horizon.

Steinlen etched Poor People (Les pauvres gens) in 1914, and signed and dated it in the plate. The faces are drawn with great sympathy and little sentiment.""",
[sp(0.42,0.2,0.12,"A father with a child on his knee","The man's tired face and round glasses are drawn in fine detail. His arms wrap around the child on his lap."),
 sp(0.7,0.3,0.12,"A girl with a baby","The older girl holds a baby on her hip and looks past the viewer. Her thin face is drawn with a few lines."),
 sp(0.77,0.7,0.12,"A child with flowers","The kneeling child holds a few small wildflowers. They are the only sign of cheer in the picture.")],
src=S('NGA10520'))
add('NGA10521', """Under a dark, streaked sky, a group of people huddles close together on the ground in hoods, caps and heavy clothes, bundled around a small child. A bearded man sits at the left, bent over the others, while lines of wind and rain slant across the hillside behind them. A long column of tiny figures climbs the ridge in the distance at the upper right.

The etching from 1916 is titled Exodus (L'exode). It belongs to Steinlen's wartime pictures of refugees, who left their homes with only what they could carry.""",
[sp(0.36,0.58,0.2,"A huddled family","The family sits close together, their coats and scarves forming one dark mass. A small face of a child appears between the adults."),
 sp(0.85,0.33,0.12,"A line of figures on the ridge","Tiny people walk along the top of the hill in a line. They show that many more are on the road."),
 sp(0.15,0.5,0.1,"A bearded man","The man's profile and beard appear at the left edge. He leans over to protect those beside him.")],
src=S('NGA10521'))
build('st1')

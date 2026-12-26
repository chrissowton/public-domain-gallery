import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('NGA10530', """A man bent almost double under a big sack trudges across a field of ploughed furrows that sweep diagonally across the sheet. He wears a cap and a loose jacket and leans into his stride. On the horizon a village with a church tower sits under a bare, pale sky. The curved lines of the ploughed land lead the eye from the lower left to the walker at the right.

The drypoint, dated 1914 in the plate, is titled Tramp with Bundle (Le chemineau à la besace). Steinlen often drew vagrants and travellers.""",
[sp(0.74,0.55,0.15,"A tramp with a sack","The walker's back is bent under the sack, and his stick is held low. He is the only figure in the whole landscape."),
 sp(0.37,0.5,0.1,"A village on the horizon","Roofs and a church spire show up in a thin line on the horizon. They are the distant goal of his walk."),
 sp(0.3,0.8,0.12,"Ploughed furrows","The strokes of the furrows curve across the foreground. They give the land a feeling of movement and weight.")],
src=S('NGA10530'))
add('NGA10531', """A dense crowd of poor men, women and children, in dark coats and hats, queues in the night at an open door. At the doorway at the upper right a woman in a pale dress and a flowered hat stands in the light and looks out at them. Several children are held by the hand in the lower right, and the crowd's faces are drawn with deep black shadows by the lithographic crayon. A caption is written in the bottom margin.

The lithograph of 1894 is titled To the True Poor: The Wicked Rich (Aux vrais pauvres: Les mauvais riches), a satire on those who give charity for show.""",
[sp(0.35,0.35,0.2,"A crowd of the poor","Men in hats and heavy coats pack the left half of the picture. Their faces are rough and weary."),
 sp(0.8,0.15,0.1,"A woman in the doorway","The elegantly dressed woman stands in a bright rectangle at the upper right. She is the only light figure among the dark ones."),
 sp(0.73,0.55,0.1,"Children in the queue","Small children stand with their parents, holding hands. Their small size shows how many families are waiting.")],
src=S('NGA10531'))
add('NGA10532', """Two women in the dark stand close together and talk. The one at the left stands in a high-collared striped blouse with her hand on her hip and a firm, direct look, while the other, at the right, turns in profile and is a black silhouette in a hat. A dense hatching of fine lines fills the background and gives the print a deep brown tone. The signature is lettered in large script at the foot of the sheet.

The etching of 1902 is titled The Encounter (Rencontre) and shows a chance meeting on a Paris street.""",
[sp(0.4,0.3,0.15,"A woman with her hand on her hip","She looks at the other woman with a steady gaze. Her blouse is drawn with long vertical strokes."),
 sp(0.68,0.32,0.15,"A silhouette in a hat","The second woman is almost completely dark. Only the outline of her hat and her profile show against the lighter wall."),
 sp(0.72,0.65,0.15,"A long dark dress","The woman's skirt falls in a single column of black. It makes a big shape against the cross-hatched ground.")],
src=S('NGA10532'))
add('NGA10534', """Three women in working dress lean forward as they carry big bundles of washing through a street of tall buildings. The one in the middle has bright red hair, a checked blouse and a black scarf, and glances back with a tired smile. The woman at the right, in a pale blouse, carries a huge sack on her back and holds a basket at her side. Small figures walk in the street beyond, under a warm yellow-brown sky.

The colour print, from 1912, is titled Return from the Wash House (Retour du lavoir). It was made by soft-ground etching and aquatint.""",
[sp(0.41,0.3,0.14,"A woman with red hair","Her loose red hair and checked bodice stand out against the dull street. She turns her head as she walks."),
 sp(0.67,0.5,0.17,"A woman carrying a sack","The woman at the right bends under the weight of her sack. Her arm reaches across to steady it."),
 sp(0.3,0.14,0.1,"A street of tall buildings","The street behind them is drawn in pale washes. Rows of windows run up the front of each tall building.")],
src=S('NGA10534'))
add('NGA10538', """In a dark room lit only by a small brazier, a tall, ghostly figure in a long blue robe with a white cross on its front and a white winged headdress bends over a huddled family. Rays of golden light shine behind its head. A mother with long hair reaches up toward it from the floor, holding her small children, while another thin figure lies stretched out in the shadows below.

The crayon drawing, dated 1894, is titled La mort des pauvres, after Baudelaire's poem about death as the one comfort of the poor.""",
[sp(0.25,0.25,0.2,"A luminous figure with a cross","The figure's long robe is drawn in blue crayon with a bright white cross. A golden glow shines behind its veiled head."),
 sp(0.6,0.62,0.15,"A mother and children","The mother stretches up her arm while the children cling to her. They are drawn in soft blues and pale skin tones."),
 sp(0.23,0.88,0.08,"A small fire in a pot","A little brazier glows at the lower left. It is the only warm light in the picture.")],
src=S('NGA10538'))
add('NGA10540', """A group of women and children in white caps and dark shawls stands on a stone quay above a rough sea. The woman in front wears an orange skirt and a bodice embroidered with flowers and holds a closed umbrella, with her eyes cast down and a worried look. Behind her, a young girl and other women look out to sea, and at the upper right some of them wave handkerchiefs. The water below swirls into foam.

The black and coloured crayon drawing, from 1896, is titled Sailors' Wives. It shows the women waiting at the shore.""",
[sp(0.6,0.35,0.15,"A woman with an umbrella","She stands at the front in an embroidered bodice, an orange skirt and a white cap. Her face is serious and her gaze is lowered."),
 sp(0.78,0.1,0.1,"Waving handkerchiefs","At the upper right, white cloths wave in raised hands. They show that someone is leaving by sea."),
 sp(0.2,0.5,0.12,"Foam on the sea","A whirl of white surf curls in the water at the left. The sea is drawn with quick blue and grey strokes.")],
src=S('NGA10540'))
build('st3')

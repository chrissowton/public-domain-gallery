import sys,json; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
def S(i,t=None):
    r=json.load(open('data/museum/'+i+'.json')); return [[r['museum']+": "+r['title'],r['url']]]
add('MIA54920', """A bare-shouldered woman sits on the edge of a bed with a white cover and bends so far forward that her back forms a long arc, holding a cloth to her feet on a wooden floor. Her hair is pinned up in a small bun, and her face is turned downward and half hidden. At the lower left, the rim of a round basin and a sponge are visible, and a ladder-backed chair stands behind the bed. The plate is lightly etched, with greenish ink on pale paper, and there is a handwritten dedication in the lower right.

The etching of 1902 is titled Woman Bathing Her Feet. Intimate scenes of this kind were a favourite subject of French printmakers at the time.""",
[sp(0.55,0.4,0.2,"A woman bending over","Her back makes one smooth curve from her neck to her hips. The thin outline is lightly shaded to show its roundness."),
 sp(0.15,0.86,0.1,"A basin and a sponge","The edge of a metal basin appears at the lower left with a dark sponge inside it. They show she is washing."),
 sp(0.66,0.77,0.1,"A cloth and her feet","She holds a white cloth between her hands and dries her foot. The cloth is the brightest part of the floor.")],
src=S('MIA54920'))
build('st8')

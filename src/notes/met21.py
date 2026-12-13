N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
def add(i,about,*spots):
    N['MET%d'%i]=dict(src=[["The Metropolitan Museum of Art: object %d"%i,"https://www.metmuseum.org/art/collection/search/%d"%i]],about=about,spots=list(spots))

add(64535,"This Indian painting of about 1800, in the manner of the Punjab Hill courts, shows a royal hunt as a day of pleasure. A red and white screen of tents encloses part of the ground, where a lord rides with companions, while hunters with bows pursue deer and a tiger outside.\nHunting was both sport and a display of courage and command for Indian rulers. The painter sets several moments side by side in a gentle green landscape, so that the eye travels from the camp to the chase among rounded hills and spreading trees.",
sp(.35,.25,.14,"The mounted party","A nobleman and companions ride together under a canopy near the top. Their calm pace contrasts with the action going on in the foreground below."),
sp(.15,.6,.13,"Rider drawing a bow","A horseman turns in the saddle to take aim. Shooting accurately from a moving horse was a much admired skill among Indian princes and their followers."),
sp(.92,.55,.09,"Tiger","A striped tiger appears at the edge of the picture. It is the most dangerous quarry, and killing one was regarded as a feat worthy of a ruler."),
sp(.6,.6,.13,"Hidden archer","A hunter crouches beside a tree and takes careful aim. Waiting in cover was as much a part of the hunt as riding down the game."))

add(37955,"This page from a Ramayana series of about 1780 shows Rama, Sita and Lakshmana at the hermitage of the sage Bharadvaja. In the epic the three are setting out on fourteen years of exile, and the holy man receives them and advises them where to live in the forest.\nThe painter of the Punjab Hills places the small group under great leafy trees, surrounded by soft rounded hills, with a river beyond. The quiet landscape makes the hermitage a place of rest at the start of a long ordeal.",
sp(.42,.75,.13,"Guests and sage","The travellers sit respectfully before the ascetic. Seeking the blessing and advice of holy people is a recurring moment in the epic."),
sp(.5,.68,.07,"Bharadvaja","The sage sits on a mat by his hut and speaks. He lives where the rivers meet, a place regarded as especially sacred in Hindu tradition."),
sp(.55,.42,.18,"Spreading trees","Dense foliage fills the middle of the page and shelters the company. Each kind of tree is given its own pattern of leaves."),
sp(.15,.17,.13,"The river","Grey water with a small boat crosses the upper corner. It recalls the crossing that carried the exiles away from their kingdom."))

N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
F=["Wikipedia: Lavinia Fontana","https://en.wikipedia.org/wiki/Lavinia_Fontana"]
def W(q,title,page): return [["Wikidata: "+q,"https://www.wikidata.org/wiki/"+q],F,["Wikipédia: "+title,"https://fr.wikipedia.org/wiki/"+page]]

N['Q19931300']=dict(src=W('Q19931300',"Autoportrait au virginal","Autoportrait_au_virginal"),about="""A young woman plays a keyboard instrument and looks out at the viewer while a servant brings a music book. A window and an easel can be made out in the room behind.
Lavinia Fontana painted this small self-portrait in 1577, the year she married Gian Paolo Zappi, and sent it to his family. It presents her as educated, musical and also an artist. The marriage contract was unusual, providing that she would go on painting, and she became the earner for the household, often called the first woman in western Europe with a professional career in art.""",spots=[
sp(.2,.08,.14,"Latin inscription","The lettering names her as the unmarried daughter of the painter Prospero Fontana and states that she took her likeness from a mirror, in 1577."),
sp(.8,.73,.13,"Keyboard","Playing music was an accomplishment expected of a well-bred woman. Showing it assured her future in-laws of her refinement as well as her talent. Such skills were valued in a prospective bride."),
sp(.22,.2,.12,"Servant with music","The attendant holds the score and marks the difference in rank. The same arrangement appears in self-portraits by the older painter Sofonisba Anguissola. The servant also gives depth to the small composition."),
sp(.73,.14,.1,"Easel by the window","The distant easel is a discreet reminder of her real profession, placed in the light while she poses as a lady at music. It quietly balances the display of music in front.")])

N['Q76844690']=dict(src=W('Q76844690',"La Visite de la reine de Saba à Salomon","La_Visite_de_la_reine_de_Saba_%C3%A0_Salomon"),about="""The Queen of Sheba kneels before the enthroned Solomon, followed by a long line of ladies, attendants, a page and a tall hound. The biblical meeting is staged as a ceremony at a sixteenth-century Italian court.
The story, from the first Book of Kings, tells of a queen who came to test the king's wisdom. The faces and costumes are so individual that the picture has been read as a disguised group portrait. At more than three metres wide it is Fontana's most ambitious surviving history painting. The National Gallery of Ireland bought it in 1872.""",spots=[
sp(.14,.25,.1,"Solomon enthroned","The crowned king leans from his raised seat to receive his guest. His wisdom made him a flattering model for any ruler who was painted in this role."),
sp(.33,.45,.11,"The queen","Her richly brocaded gown is painted with a portraitist's patience. Scholars have proposed that she and Solomon portray a ducal couple of the Gonzaga family of Mantua."),
sp(.75,.35,.17,"Row of ladies","The court women look like real sitters, each with her own ruff, jewels and features. Fontana was much sought after in Bologna for portraits of noblewomen."),
sp(.85,.8,.13,"Hound","The elegant dog stands at the queen's train. Dogs often appear in Fontana's portraits as marks of status and fidelity. A courtly page stands beside it among the gifts and attendants.")])

N['Q62109099']=dict(src=W('Q62109099',"Portrait d'une noble dame","Portrait_d%27une_noble_dame"),about="""A young noblewoman stands before a dark ground in a red gown covered with gold embroidery. One hand rests on a little dog that jumps up to her, the other holds a costly accessory made from a marten pelt.
The splendour suggests a marriage portrait, made to record a bride and the wealth of the families joined. The sitter has not been securely identified, though Livia de' Medici Bandini has been proposed. Such likenesses built Fontana's reputation in Bologna. It was given to the National Museum of Women in the Arts in Washington.""",spots=[
sp(.18,.82,.1,"Little dog","A dog in a marriage portrait was a sign of loyalty. Its lively leap breaks the formality of the pose and draws her hand downward."),
sp(.47,.45,.2,"Embroidered gown","Red was a favoured colour for Bolognese brides. Fontana renders every band of gold thread, since the dress itself proclaimed rank. The gold bands are painted thread by thread."),
sp(.62,.73,.11,"Marten pelt","Furs like this, sometimes fitted with jewelled heads, were given to brides and associated with fertility and safe childbirth. Its presence hints at hopes for children."),
sp(.5,.13,.12,"Jewelled hair","Pearls and gems are woven into the braids. Sumptuary laws tried to limit such display, which makes its recording in paint all the more telling. They add to the impression of a bride in all her finery.")])

N['Q62109170']=dict(src=W('Q62109170',"Portrait de Costanza Alidosi","Portrait_de_Costanza_Alidosi"),about="""Costanza Alidosi sits in a red armchair in dark, richly worked clothes, a small dog on her lap. A glass vase of flowers stands on the table beside her, and her gaze is level and reserved.
Fontana was the portraitist of choice for many ladies of Bologna around the 1590s, and she excelled at showing fabrics, jewels and pets that spoke for a sitter's standing. The painting belongs to the National Museum of Women in the Arts in Washington, a gift of Wallace and Wilhelmina Holladay, its founders.""",spots=[
sp(.4,.45,.12,"Lap dog","The tiny spaniel nestles in the sitter's skirts and is gently held. Pets of this kind were prized companions among noblewomen and symbols of faithfulness."),
sp(.1,.34,.1,"Vase of flowers","The clear glass with blooms is a small still life. Fresh flowers can suggest beauty and its passing, and they lighten the dark half of the canvas."),
sp(.68,.07,.1,"Lace ruff and jewels","The stiff ruff, pearls and jewelled headpiece were marks of wealth. Fontana's careful record of them was a large part of what patrons paid for."),
sp(.83,.5,.13,"Red chair","The velvet armchair with its fringe gives a warm accent and seats her with the dignity of a woman of rank. The portrait was plainly meant to impress those who saw it.")])

N['Q29997042']=dict(src=W('Q29997042',"Nouveau-né dans un berceau","Nouveau-n%C3%A9_dans_un_berceau"),about="""A baby lies swaddled in a magnificent cradle with twisted columns, a fringed canopy and inlaid panels, and turns its eyes towards the viewer. The furniture takes up nearly as much room as the child.
The long string of pearls on the coverlet suggests that the infant is a girl. The lavish bed announces the family's great wealth, and a child portrayed on its own in this way is rare. Fontana, who herself bore eleven children and saw many of them die young, painted it around 1583. It is in Bologna's Pinacoteca.""",spots=[
sp(.78,.35,.11,"Watchful face","The small head on its white pillow is painted with tenderness. The direct look makes the infant a sitter in her own right. Few portraits of the time give a baby such attention."),
sp(.62,.43,.12,"Pearls and linen","Embroidered coverlet and necklace show off costly materials. Such things might celebrate a birth and protect the child, in keeping with custom. They also echo the pale colour of the baby's face."),
sp(.5,.72,.2,"Inlaid cradle","The gilded and inlaid woodwork is shown squarely from the side, so that its craftsmanship can be admired like a piece of architecture. It probably records a real and costly piece of furniture."),
sp(.22,.28,.1,"Room behind","A small dim view opens beyond the cradle, where a figure can be made out, suggesting the household that watches over the newborn. It gives the shallow picture an unexpected depth.")])

N['Q18749041']=dict(src=W('Q18749041',"Portrait de Girolamo Mercuriale","Portrait_de_Girolamo_Mercuriale"),about="""A bearded man in a dark gown and white ruff sits by an armillary sphere and holds open a large book. The picture on the page is a human skeleton, to which his other hand points.
The sitter is the physician Girolamo Mercuriale, a renowned professor and author on medicine and exercise. The book is the great anatomy of Vesalius, the De humani corporis fabrica, which proclaims his learning. Fontana painted him around 1588, showing that her clients included scholars as well as noblewomen. Henry Walters bought the portrait in 1902.""",spots=[
sp(.17,.73,.13,"Anatomy book","Vesalius's work of 1543 transformed the study of the body through dissection and superb woodcuts. Holding it declares the doctor's up-to-date science. It also shows the painter's skill with textures such as paper."),
sp(.13,.4,.13,"Armillary sphere","The model of celestial circles stands for wide scholarship. Physicians of the time often studied the heavens as part of understanding health. It adds a sense of learning to the setting."),
sp(.66,.22,.12,"Direct gaze","The sitter looks up from his reading as if interrupted in a lecture, a lively touch in a formal composition. The dark background helps the face stand out clearly."),
sp(.5,.68,.1,"Pointing hand","The extended finger connects the man with the image of the skeleton and turns a likeness into a demonstration of knowledge. The gesture leads the eye down the page.")])

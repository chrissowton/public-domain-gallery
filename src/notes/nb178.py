# Batch 178: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC20545', 'Rocks at Port-Goulphar, Belle-Île', 'Dark rock stacks rise from a churning inlet on an island off the coast of Brittany. Monet builds the sea from short dashes of green, blue and white that never settle.\nThe high horizon leaves only a strip of sky, so that stone and water fill the view. He painted the spot repeatedly, watching the colour change with tide and weather.', [
    sp(0.397, 0.394, 0.13, 'The great stack', 'Violet, rust and green strokes model the rock, which looks solid yet shimmers like the water around it.'),
    sp(0.244, 0.763, 0.13, 'Broken light', 'Pale dashes run down the surface of the inlet, showing where the sky strikes the moving water.'),
], ['Art Institute of Chicago: Rocks at Port-Goulphar, Belle-Île', 'https://www.artic.edu/artworks/20545'])
A('AIC11', 'Self-Portrait', 'The painter turns from his work to look out, brush in one hand and palette held low. His face and collar stand out against a deep red ground.\nShirlaw trained in Munich, and the rich browns and confident handling show what he learned there. He presents himself as a serious working artist, not a man at leisure.', [
    sp(0.491, 0.292, 0.1, 'The direct gaze', 'Light falls on one side of the face, giving the steady look a searching, self-critical quality.'),
    sp(0.245, 0.814, 0.1, 'Brush and palette', 'The tools of the trade are thinly sketched in the shadow, with a few bright touches of colour.'),
], ['Art Institute of Chicago: Self-Portrait', 'https://www.artic.edu/artworks/11'])
A('AIC862', 'Portrait of an Artist', 'A man in a broad black hat twists round to meet the viewer, one hand set on his hip. The white collar catches the light above his dark clothes.\nThe lively pose and quick brushwork follow the manner of Frans Hals, whose sitters often seem caught in the middle of a movement. The painter of this version followed that example closely.', [
    sp(0.474, 0.323, 0.09, 'A sidelong look', 'The raised chin and narrowed eyes give the sitter an air of cheerful self-assurance.'),
    sp(0.408, 0.48, 0.08, 'The white collar', 'Broad, fluid strokes lay in the linen, the brightest passage in an otherwise sombre picture.'),
], ['Art Institute of Chicago: Portrait of an Artist', 'https://www.artic.edu/artworks/862'])
A('AIC898', 'Unfinished Study of Sheep', 'A small flock huddles together on brown ground, heads turned in different directions. Troyon leaves much of the surface in warm underpaint.\nStudies like this let a painter fix the weight and habits of animals before placing them in a larger landscape. The loose state shows how the figures were built up from dark to light.', [
    sp(0.304, 0.543, 0.1, 'Woolly backs', 'Thick pale paint describes the fleece where light strikes it, while the legs remain barely indicated.'),
    sp(0.254, 0.877, 0.12, 'Bare ground', 'Thin washes of ochre and brown are left visible, showing the first stage of the painting.'),
], ['Art Institute of Chicago: Unfinished Study of Sheep', 'https://www.artic.edu/artworks/898'])
A('AIC886', 'Three Little Girls', 'Three girls gather at the edge of a wood, one kneeling with a puppy in her lap while a larger dog looks up. Soft light picks out their faces and dresses.\nDiaz was a member of the Barbizon circle and often set small figures among trees. The broken, glowing paint blends the children with the forest around them.', [
    sp(0.310, 0.419, 0.09, 'The kneeling girl', 'Her white cap and apron form the brightest shape, leading the eye into the group.'),
    sp(0.655, 0.630, 0.09, 'The watchful dog', 'The spaniel stretches its head towards the puppy, linking the animals with the children.'),
], ['Art Institute of Chicago: Three Little Girls', 'https://www.artic.edu/artworks/886'])
A('AIC895', 'Man with Lance Riding through the Snow', 'A hooded rider with a long lance urges a dark horse across a snowfield under a heavy green-grey sky. The wind seems to drive against them both.\nSchreyer was admired for scenes of horses and horsemen from eastern Europe and North Africa. Here he reduces the setting to sweeping strokes so that the single traveller carries all the drama.', [
    sp(0.478, 0.336, 0.12, 'Rider and mount', 'Seen as a near silhouette, man and horse lean into the weather with shared effort.'),
    sp(0.285, 0.727, 0.14, 'Drifting snow', "Loose streaks of white and ochre suggest powder whipped up around the horse's hooves."),
], ['Art Institute of Chicago: Man with Lance Riding through the Snow', 'https://www.artic.edu/artworks/895'])
A('AIC883', 'Wounded Lioness', "A lioness crouches low on a bank and laps at the water, her body stretched along the ground. A streak of red on the grass hints at her injury.\nAndrieu was a pupil and assistant of Delacroix, and the subject and energetic brushwork closely follow his master's studies of big cats. The stormy distance adds to the sense of danger.", [
    sp(0.793, 0.699, 0.1, 'Drinking', 'The tongue reaches the surface and throws up small splashes, painted with quick white touches.'),
    sp(0.569, 0.835, 0.1, 'A trace of blood', 'A thin red mark on the grass is the only sign of the wound named in the title.'),
], ['Art Institute of Chicago: Wounded Lioness', 'https://www.artic.edu/artworks/883'])
A('AIC884', 'Tiger Resting', 'A tiger lies at full length on a rocky slope, forepaws crossed and head turned towards the viewer. Its striped coat glows against the grey distance.\nAndrieu worked closely with Delacroix, whose fascination with wild animals shaped a generation of painters. The relaxed pose is belied by the alert face.', [
    sp(0.700, 0.294, 0.11, 'The face', 'Wide eyes and pale whiskers are drawn with care, fixing the viewer with a watchful stare.'),
    sp(0.248, 0.895, 0.1, 'The tail', 'A dark curling tail closes the long line of the body at the lower left.'),
], ['Art Institute of Chicago: Tiger Resting', 'https://www.artic.edu/artworks/884'])
A('AIC885', 'A Mounted Officer', 'A French officer sits motionless on a chestnut horse in a wet, flat field, with soldiers waiting behind him. A pale sky presses down on the scene.\nDetaille served in the Franco-Prussian War and became a leading painter of army life. He records uniform, harness and weather with exact attention, avoiding any show of heroics.', [
    sp(0.511, 0.282, 0.08, 'The officer', 'His red cap and blue jacket make the only strong colour against the dull winter day.'),
    sp(0.399, 0.877, 0.12, 'Reflections', "The horse's legs are mirrored in the wet ground, a detail that conveys the cold and damp."),
], ['Art Institute of Chicago: A Mounted Officer', 'https://www.artic.edu/artworks/885'])
A('AIC893', 'Landscape', 'A tall clump of trees rises beside a still pool under a yellow evening sky. The foreground sinks into deep shadow.\nRousseau, a central figure of the Barbizon painters, worked from close study of French woods and marshes. The contrast between the glowing sky and the dark masses of foliage gives an ordinary place a brooding mood.', [
    sp(0.559, 0.357, 0.11, 'The tallest tree', 'Its crown stands alone against the brightest part of the sky, commanding the whole composition.'),
    sp(0.447, 0.894, 0.1, 'The pool', 'Still water catches a little of the light and doubles the shapes on the bank.'),
], ['Art Institute of Chicago: Landscape', 'https://www.artic.edu/artworks/893'])
A('AIC27138', 'A Friendly Warning', 'Four men sit and stand around a stove in a bare, whitewashed room while a dog dozes on the floor. One leans forward with a raised hand, apparently offering advice.\nHicks sets out the scene like a moment from a story, with pose and glance carrying its meaning. The stove, boards and peeling walls are described with great precision.', [
    sp(0.61, 0.456, 0.09, 'The adviser', 'The man in the tall hat leans in and gestures, making his point to the lounging youth.'),
    sp(0.376, 0.886, 0.08, 'The sleeping dog', 'Curled beside the warmth, the dog takes no notice of the serious talk above it.'),
], ['Art Institute of Chicago: A Friendly Warning', 'https://www.artic.edu/artworks/27138'])
A('AIC897', 'Pasture in Normandy', 'Cattle and sheep graze on open land beneath a row of tall, oddly clipped trees and a broad cloudy sky. A small figure keeps watch among the flock.\nTroyon turned from pure landscape to animal painting after seeing Dutch pictures. He gives the cows a calm, solid presence while letting the weather move freely overhead.', [
    sp(0.671, 0.801, 0.09, 'Resting cow', 'The white and brown animal lying in front anchors the composition with its quiet bulk.'),
    sp(0.397, 0.408, 0.12, 'Lopped trees', 'Their trunks have been trimmed for wood, leaving tufted crowns that stand like a fence.'),
], ['Art Institute of Chicago: Pasture in Normandy', 'https://www.artic.edu/artworks/897'])
A('AIC16622', 'Madame Léon Clapisson', 'A young woman in a deep blue velvet dress sits against a background of soft, shifting colour, holding a feather fan in gloved hands.\nRenoir painted the portrait twice, after the first version did not satisfy the family. Here the face is finished smoothly, in contrast to the free strokes that surround it.', [
    sp(0.497, 0.261, 0.07, 'The face', 'Smooth, clear modelling sets the features apart from the livelier paint of the setting.'),
    sp(0.235, 0.877, 0.09, 'Gloves and fan', 'Yellow gloves and white feathers add bright notes against the dark velvet of the skirt.'),
], ['Art Institute of Chicago: Madame Léon Clapisson', 'https://www.artic.edu/artworks/16622'])
A('AIC96559', 'A Turn in the Road', 'A pale road curves past houses and tall trees towards a distant carriage, under a sky of quick blue and white strokes.\nSisley painted the villages west of Paris with a light, even touch. The winding path draws the eye inward, while the breezy handling of clouds and leaves catches the feeling of a changeable day.', [
    sp(0.559, 0.753, 0.08, 'The carriage', 'A few dark strokes are enough to show a vehicle travelling away from us.'),
    sp(0.814, 0.281, 0.13, 'The tall tree', 'Its dabbed foliage balances the houses opposite and frames the turning road.'),
], ['Art Institute of Chicago: A Turn in the Road', 'https://www.artic.edu/artworks/96559'])
A('AIC890', 'On the Road', 'A horse cart climbs a sandy track past a great spreading oak, with heavy clouds rolling across the sky. Sunlight strikes the path ahead of the travellers.\nDupré belonged to the Barbizon group and favoured strong contrasts of weather and light. The thickly worked paint gives earth, bark and cloud a rugged texture.', [
    sp(0.549, 0.662, 0.1, 'The cart', 'Travellers and horses are caught in a patch of light below the shelter of the branches.'),
    sp(0.631, 0.364, 0.14, 'The great oak', 'Its dense crown dominates the right side and dwarfs the people passing beneath.'),
], ['Art Institute of Chicago: On the Road', 'https://www.artic.edu/artworks/890'])
A('AIC16629', 'Fruits of the Midi', 'Pomegranates, lemons, peppers and aubergines spill from a blue and white dish across a white cloth.\nRenoir made the picture after travels in the south, and the warm colours recall its light. Each fruit is modelled with rounded strokes, while blue shadows in the cloth make the reds and yellows seem even stronger.', [
    sp(0.153, 0.686, 0.09, 'The aubergine', 'Its glossy purple skin gives a deep, cool accent among the oranges and reds.'),
    sp(0.895, 0.58, 0.09, 'Pomegranate', 'A single fruit sits apart at the right, its crown pointing upward against the background.'),
], ['Art Institute of Chicago: Fruits of the Midi', 'https://www.artic.edu/artworks/16629'])
A('AIC109938', 'Valley of Aosta: Snowstorm, Avalanche, and Thunderstorm', 'Snow, cloud and rock whirl together as an avalanche and a storm break over an Alpine valley. Small figures and animals cower at the lower right.\nTurner had travelled through the region and turned memory into a vision of overwhelming natural power. Solid forms dissolve into sweeping veils of paint.', [
    sp(0.671, 0.873, 0.09, 'Huddled travellers', 'Tiny people give the scale of the catastrophe and our own point of entry into it.'),
    sp(0.468, 0.355, 0.15, 'The vortex', 'Curving strokes of white and grey spin around the centre, merging mountain with weather.'),
], ['Art Institute of Chicago: Valley of Aosta: Snowstorm, Avalanche, and Thunderstorm', 'https://www.artic.edu/artworks/109938'])
A('AIC891', 'The Cottage by the Roadside, Stormy Sky', 'A thatched cottage and a broad oak stand by a darkening road as clouds mass overhead. One small figure hurries along.\nDupré painted the French countryside with a feeling for coming weather. The last light on the horizon and on the wet ground heightens the gloom that is closing in over the house.', [
    sp(0.224, 0.7, 0.09, 'The cottage', 'Its low roof sits snugly beneath the trees, promising shelter from the approaching storm.'),
    sp(0.671, 0.555, 0.15, 'The oak', 'A thick, dark crown spreads against the clouds and holds the composition steady.'),
], ['Art Institute of Chicago: The Cottage by the Roadside, Stormy Sky', 'https://www.artic.edu/artworks/891'])
A('AIC873', 'Tobias and the Angel', 'Two figures and a spotted dog pause among dunes covered in scrub and yellow flowers. The angel, in white, walks beside young Tobias on his journey.\nCazin moves the biblical story to the sandy coast of northern France. Without wings or halo, the heavenly guide seems an ordinary companion, and the quiet landscape carries the sense of wonder.', [
    sp(0.702, 0.709, 0.07, 'The angel', 'A long pale robe is the only clue that this companion is more than a traveller.'),
    sp(0.883, 0.817, 0.07, 'The dog', 'The faithful animal of the story trots beside them through the flowering scrub.'),
], ['Art Institute of Chicago: Tobias and the Angel', 'https://www.artic.edu/artworks/873'])
A('AIC64715', 'After a Summer Shower', 'A rainbow arcs over a wet green meadow dotted with slender trees, as dark cloud gives way to light. Farm buildings sit low on the horizon.\nInness sought the mood of a place more than its details. Soft edges and close tones convey the damp, fresh air that follows rain.', [
    sp(0.732, 0.188, 0.1, 'The rainbow', 'A faint band of colour descends across the clearing sky towards the distant roofs.'),
    sp(0.539, 0.375, 0.1, 'The crooked tree', 'Its thin, pale leaves stand out sharply beside the fuller crowns to the left.'),
], ['Art Institute of Chicago: After a Summer Shower', 'https://www.artic.edu/artworks/64715'])
A('AIC129849', 'Houses at Murnau', 'Yellow houses, a church tower and a sunlit field tumble together in blocks of bright, unmixed colour. The Bavarian hills behind turn blue and black.\nKandinsky was working in the small town of Murnau as he moved steadily away from description. Objects can still be recognised, but colour now sets the rhythm of the picture.', [
    sp(0.183, 0.554, 0.09, 'Yellow houses', "Simple gabled shapes with dark windows lean along the slope like children's blocks."),
    sp(0.631, 0.765, 0.15, 'The dotted field', 'A mass of yellow and orange dabs sweeps across the foreground with no attempt at detail.'),
], ['Art Institute of Chicago: Houses at Murnau', 'https://www.artic.edu/artworks/129849'])
A('AIC111736', 'Circassian Cavalry Awaiting their Commanding Officer at the Door of a Byzantine Monument', 'Horsemen wait with their mounts before a towering stone facade with arches, domed turrets and mosaics, while pigeons peck at the pavement.\nPasini travelled widely in the eastern Mediterranean and became known for carefully observed architecture. The great wall fills nearly the whole canvas and makes the soldiers below seem very small.', [
    sp(0.628, 0.157, 0.08, 'Painted saints', "A golden mosaic panel glows high on the wall, a relic of the building's Byzantine past."),
    sp(0.838, 0.845, 0.11, 'Waiting riders', 'Troopers and horses cluster by the doorway, passing the time until their commander appears.'),
], ['Art Institute of Chicago: Circassian Cavalry Awaiting their Commanding Officer at the Door of a Byzantine Monument', 'https://www.artic.edu/artworks/111736'])
A('AIC84076', 'Café Singer', 'A singer raises a black-gloved hand and opens her mouth wide, lit from below as on a small stage.\nDegas was drawn to the café concerts of Paris and their performers. The daring close view, the bold gesture and the soft, dry paint put the audience almost within touching distance of the song.', [
    sp(0.416, 0.094, 0.08, 'The black glove', 'The raised arm cuts sharply across the pale background and sums up the whole performance.'),
    sp(0.657, 0.334, 0.08, 'Open mouth', 'Harsh footlights catch the chin and nose, showing the singer in mid note.'),
], ['Art Institute of Chicago: Café Singer', 'https://www.artic.edu/artworks/84076'])
A('AIC65847', 'A Family Meal', 'A mother cuts bread beside a bright window while two small children wait at the table. The rest of the humble room fades into shadow.\nPieters followed the Dutch painters of the Hague school in showing quiet domestic life. The daylight through the curtain ties the three figures together in a calm daily ritual.', [
    sp(0.6, 0.334, 0.08, 'The mother', 'Her white cap and bent head are outlined against the light as she prepares the food.'),
    sp(0.237, 0.209, 0.11, 'The window', 'Pale daylight filters through the lace, providing the only source of light in the room.'),
], ['Art Institute of Chicago: A Family Meal', 'https://www.artic.edu/artworks/65847'])
A('AIC59455', 'Meetinghouse Hill, Roxbury, Massachusetts', 'A white meetinghouse with a tall spire crowns a green hill, with houses scattered below and smooth fields between.\nPenniman, who also worked as a sign and ornamental painter, records his neighbourhood with crisp edges and tidy forms. The clear light and careful buildings make it a proud portrait of a young New England town.', [
    sp(0.61, 0.359, 0.07, 'The spire', 'The slender steeple rises above the town and draws the eye to the top of the hill.'),
    sp(0.142, 0.705, 0.11, 'Near houses', "Sharp walls and roofs in the foreground are drawn as precisely as an architect's model."),
], ['Art Institute of Chicago: Meetinghouse Hill, Roxbury, Massachusetts', 'https://www.artic.edu/artworks/59455'])
A('AIC6002', 'The Print Collector', "A man in a long coat and tall hat stands with hands in pockets, studying prints hung and stacked around a dealer's shop.\nDaumier, a great maker of lithographs himself, painted collectors with understanding. Strong light and shadow and a few firm outlines convey the silent absorption of someone lost in looking.", [
    sp(0.487, 0.23, 0.07, 'Absorbed face', 'The tilted head and shaded eyes show complete attention to the sheets on the wall.'),
    sp(0.195, 0.803, 0.1, 'Portfolios', 'Stacks of folders and loose sheets promise many more treasures still to be leafed through.'),
], ['Art Institute of Chicago: The Print Collector', 'https://www.artic.edu/artworks/6002'])
A('AIC19333', 'Kitchen Still Life', 'A woven basket of chestnuts, two small cheeses on paper, mushrooms, black grapes and a pewter dish of almonds lie on a plain wooden table.\nThe objects are spaced clearly against a dark wall and lit from one side. Their simple arrangement invites close attention to the different textures of shell, straw, skin and crust.', [
    sp(0.447, 0.457, 0.11, 'The basket', 'Each plaited strip of straw is followed carefully around the heap of glossy brown chestnuts.'),
    sp(0.183, 0.802, 0.09, 'Mushrooms', 'Turned on their sides, the pale caps and gills stand out brightly from the table.'),
], ['Art Institute of Chicago: Kitchen Still Life', 'https://www.artic.edu/artworks/19333'])
A('AIC28146', 'Alpine Scene', 'Tall, straight firs crowd a steep gully, their trunks catching the light, with a distant valley glimpsed beyond.\nDoré is best known as an illustrator, but he also painted large mountain views drawn from his travels. The tiny figures among the roots make the forest feel vast and a little enchanted.', [
    sp(0.469, 0.689, 0.07, 'Small wanderers', 'A spot of red marks figures almost lost among the trunks and rocks.'),
    sp(0.611, 0.446, 0.09, 'The opening', 'Blue distance appears between the trees, offering escape from the dark enclosure of the wood.'),
], ['Art Institute of Chicago: Alpine Scene', 'https://www.artic.edu/artworks/28146'])
A('AIC87000', 'Haymaking at Éragny', 'Women rake hay in an orchard meadow while young trees spread their light foliage against a pale sky.\nPissarro painted the fields around his home at Éragny for many years. Around this time he still used the small, separate touches of the Neo-Impressionists, which make the whole surface sparkle evenly.', [
    sp(0.773, 0.786, 0.08, 'The raker', 'A woman in blue bends to her rake, the clearest of the figures at work.'),
    sp(0.183, 0.228, 0.1, 'Young tree', 'Its thin trunk and feathery crown frame the field and lead the eye upward.'),
], ['Art Institute of Chicago: Haymaking at Éragny', 'https://www.artic.edu/artworks/87000'])
A('AIC878', 'Wounded Eurydice', 'A young woman sits at the edge of a wood and bends to examine her foot. In the myth, a snake bite on the ankle sends Eurydice to the underworld.\nCorot treats the tragedy with great restraint. No serpent is shown, and only the lowered head and silvery light suggest that something irreversible has happened.', [
    sp(0.399, 0.271, 0.07, 'Lowered gaze', 'Her calm, downward look turns a moment of pain into one of quiet thought.'),
    sp(0.709, 0.647, 0.07, 'The bitten foot', 'Both the pose and her hands direct attention to the fatal injury.'),
], ['Art Institute of Chicago: Wounded Eurydice', 'https://www.artic.edu/artworks/878'])
A('AIC111623', 'A Clump of Trees', 'A group of tall trees stands dark against a golden sky, with cattle and a herder half hidden on the path below.\nTroyon learned from the Barbizon painters and from earlier Dutch landscape. The warm evening glow and thickly brushed foliage turn a simple country lane into something solemn and still.', [
    sp(0.465, 0.313, 0.13, 'Rounded crowns', 'Their rounded crowns make one great dark shape that fills the middle of the picture.'),
    sp(0.803, 0.647, 0.07, 'Cattle on the path', 'Small animals and a herder in the shade give scale to the trunks above.'),
], ['Art Institute of Chicago: A Clump of Trees', 'https://www.artic.edu/artworks/111623'])
A('AIC81509', 'Arleux-Palluel, The Bridge of Trysts', 'Birches and willows frame a clearing where women pause and a man carries a bundle. Silvery greens and greys veil everything.\nIn his late years Corot painted such scenes with feathery brushwork that softens every edge. The title points to a meeting place in the marshy country of northern France.', [
    sp(0.498, 0.758, 0.08, 'The women', 'Touches of red and white pick out the small figures against the muted meadow.'),
    sp(0.142, 0.342, 0.12, 'Birches', 'Thin pale trunks and scattered leaves form a delicate screen on the left side.'),
], ['Art Institute of Chicago: Arleux-Palluel, The Bridge of Trysts', 'https://www.artic.edu/artworks/81509'])
A('AIC866', 'Helena Tromper Du Bois', 'A woman in black satin stands against a brown background, hands folded at her waist. A wide lace collar and cuffs light up the sombre dress.\nThe composed pose and fine handling of the hands are typical of the portraits Van Dyck made in Antwerp and the Netherlands. The sitter seems both formal and approachable.', [
    sp(0.485, 0.417, 0.09, 'Lace collar', 'The intricate edging is suggested with deft strokes that sparkle against the black satin.'),
    sp(0.345, 0.751, 0.09, 'Folded hands', 'Long, pale fingers rest lightly together between the two broad ruffled cuffs.'),
], ['Art Institute of Chicago: Helena Tromper Du Bois', 'https://www.artic.edu/artworks/866'])
A('AIC81561', 'Street in Moret', 'A wide, sunlit street runs past a house with a blue slate roof towards an old gateway, with small figures strolling about.\nSisley spent his last years in and around Moret, near the meeting of two rivers. He painted the town in clear, high colour under a sky that is as busy as the street.', [
    sp(0.61, 0.471, 0.09, 'The blue roof', 'The tall house on the corner is the solid centre around which the street turns.'),
    sp(0.244, 0.599, 0.07, 'Old gateway', 'A pointed tower at the far end marks the entrance to the medieval town.'),
], ['Art Institute of Chicago: Street in Moret', 'https://www.artic.edu/artworks/81561'])
A('AIC27027', 'The Rock of Hautepierre', 'A great limestone cliff rises above farm buildings, with a lake and blue hills beyond.\nCourbet painted the country of his native Franche-Comté again and again. Here he builds the rock with broad, firm strokes that give it weight and texture, while the red roofs below suggest how small human life is beside it.', [
    sp(0.386, 0.33, 0.13, 'The cliff face', 'Pale ledges and green shelves are laid on thickly, as if the stone were being constructed.'),
    sp(0.529, 0.786, 0.08, 'Farmhouses', 'Warm roofs nestle at the foot of the precipice and provide a measure of its height.'),
], ['Art Institute of Chicago: The Rock of Hautepierre', 'https://www.artic.edu/artworks/27027'])
A('AIC16439', 'Morning', 'Mist softens a harbour at daybreak as fishermen tend a fire, cast lines and gather on the rocks. A tall ship waits offshore.\nVernet often painted the times of day as a set, giving each its own light and activity. Cool greens and greys and a hidden sun convey the hush of early morning.', [
    sp(0.142, 0.737, 0.08, 'The fire', 'A small blaze warms the men on the shore and contrasts with the cool mist.'),
    sp(0.671, 0.522, 0.09, 'Tall ship', 'Its masts appear faintly through the haze, hinting at voyages beyond the quiet inlet.'),
], ['Art Institute of Chicago: Morning', 'https://www.artic.edu/artworks/16439'])
A('AIC111648', 'Peasants Bringing Home a Calf Born in the Fields', 'Two men carry a newborn calf home on a litter of straw while its mother follows closely, licking it, and a woman walks alongside.\nMillet gives this farm task the gravity of a procession. Critics mocked the solemn manner when the picture was shown, but he held that everyday labour deserved such dignity.', [
    sp(0.631, 0.574, 0.07, 'The calf', 'Bedded in straw, the newborn lifts its head towards the watching cow.'),
    sp(0.298, 0.643, 0.09, 'The bearers', 'Their matched, careful steps show how heavy and precious the load is.'),
], ['Art Institute of Chicago: Peasants Bringing Home a Calf Born in the Fields', 'https://www.artic.edu/artworks/111648'])
A('AIC44017', 'Landscape at Chailly', 'Grey boulders and scrubby growth lead back to a dense wood under a bright blue sky with drifting clouds.\nBazille painted this at Chailly, beside the forest of Fontainebleau, where he worked with Monet. The clear sunlight and fresh colour show the young painter moving towards what would become Impressionism.', [
    sp(0.753, 0.857, 0.1, 'Boulders', 'The pale rocks in the foreground are painted solidly, with sharp light and shade.'),
    sp(0.61, 0.189, 0.14, 'Summer sky', 'Small white clouds scatter across an intense blue that sets off the dark trees.'),
], ['Art Institute of Chicago: Landscape at Chailly', 'https://www.artic.edu/artworks/44017'])
A('AIC39554', 'An Alpine Scene', 'Snow-streaked peaks loom over wooden chalets and a stone trough in an autumn valley.\nCourbet painted this in exile in Switzerland, where he spent the last years of his life. Thick strokes, some laid on with a knife, give the mountains a crushing presence above the small dwellings. The scene is silent and empty of people.', [
    sp(0.447, 0.271, 0.14, 'The peaks', 'Jagged white and black paint conveys the cold mass of rock and snow.'),
    sp(0.183, 0.899, 0.08, 'The water trough', 'A simple spout and basin in the foreground hint at daily life in the valley.'),
], ['Art Institute of Chicago: An Alpine Scene', 'https://www.artic.edu/artworks/39554'])
A('AIC110982', 'Still Life with Flowers', 'Poppies, daisies and sprigs of leaves burst from an earthenware vase while butterflies hover around them. The background is an indefinite, warm haze.\nAfter many years of working mainly in black, Redon turned to radiant colour. Flowers and insects float as much in the imagination as on any table. Each colour seems to glow on its own.', [
    sp(0.853, 0.741, 0.09, 'Blue butterfly', 'One vivid insect drifts free of the bouquet, adding a touch of fantasy.'),
    sp(0.472, 0.616, 0.09, 'Red poppy', 'A broad scarlet bloom with a dark heart is the focus of the arrangement.'),
], ['Art Institute of Chicago: Still Life with Flowers', 'https://www.artic.edu/artworks/110982'])
A('AIC73054', 'The Loire', 'A lone figure stands on the bank of a broad river, near a moored boat, with bare branches on one side and a mass of trees on the other.\nSisley was especially sensitive to water and season. Short strokes of pale green, violet and grey catch a cool day when winter is not quite over.', [
    sp(0.203, 0.779, 0.07, 'The walker', 'A single upright figure gives the wide, quiet view a human focus.'),
    sp(0.519, 0.784, 0.09, 'Moored boat', 'The long low hull lies along the shore and echoes the line of the bank.'),
], ['Art Institute of Chicago: The Loire', 'https://www.artic.edu/artworks/73054'])
A('AIC160229', 'Pergola with Oranges', 'A sunlit walk runs between whitewashed pillars and low stone walls, shaded by orange trees. A figure stands near the far doorway.\nFearnley, a Norwegian, travelled to southern Italy, where he made fresh studies from nature. Sharp shadows and clear blue sky capture the heat of a Mediterranean garden. Ripe fruit hangs among the dark leaves.', [
    sp(0.203, 0.722, 0.08, 'Potted plant', 'A flowering shrub in terracotta sits on the wall, a bright detail in the foreground.'),
    sp(0.559, 0.671, 0.06, 'Distant figure', 'A small person near the gate shows how deep the long walk runs.'),
], ['Art Institute of Chicago: Pergola with Oranges', 'https://www.artic.edu/artworks/160229'])
A('AIC3546', 'The Valley of Les Puits-Noir', "A shaded stream winds over rocks between steep wooded banks, with a scrap of turquoise sky above.\nThe ravine of the Black Well, near Courbet's home town, was one of his favourite motifs. Deep greens and blacks, relieved by pale stone, create a cool and secluded place that seems untouched.", [
    sp(0.671, 0.808, 0.1, 'Rocks', 'Tumbled boulders are modelled with heavy paint and catch what little light reaches them.'),
    sp(0.335, 0.095, 0.09, 'Patch of sky', 'The bright opening between the trees makes the gorge below feel even deeper.'),
], ['Art Institute of Chicago: The Valley of Les Puits-Noir', 'https://www.artic.edu/artworks/3546'])
A('AIC8475', 'James William Wallack', 'A man with dark curly hair and side whiskers turns his head sharply to one side, his high white collar bright against a black coat.\nWallack was a well-known actor who worked on both sides of the Atlantic. Leslie, a friend of many theatre people, gives him an alert, expressive face.', [
    sp(0.489, 0.340, 0.09, 'Turned head', 'The sideways glance suggests a performer conscious of presenting a striking profile.'),
    sp(0.554, 0.159, 0.09, 'Curls', 'A mass of dark ringlets frames the forehead in the fashionable manner of the day.'),
], ['Art Institute of Chicago: James William Wallack', 'https://www.artic.edu/artworks/8475'])
A('AIC64489', 'Young Woman in Black', 'A slender woman in a long black dress and hat stands full length, emerging from a nearly black background.\nHenri admired Manet, Velázquez and Whistler, and their influence shows in the restricted palette. Face, blouse and hand are the few pale accents, so the whole figure depends on silhouette and poise.', [
    sp(0.528, 0.146, 0.07, 'Pale face', 'Framed by the hat, the face meets the viewer with a cool, direct look.'),
    sp(0.592, 0.449, 0.05, 'The hand', 'A single light hand against the skirt gives the dark column of the figure movement.'),
], ['Art Institute of Chicago: Young Woman in Black', 'https://www.artic.edu/artworks/64489'])
A('AIC2169', 'John Thomlinson and His Family', 'A prosperous family gathers round a tea table in a panelled room with a patterned carpet, a fireplace and a globe.\nDevis specialised in small group portraits known as conversation pieces. Each sitter is posed neatly and at a distance, and the furnishings are recorded with as much care as the faces.', [
    sp(0.366, 0.483, 0.08, 'Tea table', 'The shared cups place the family in a polite, sociable ritual of the time.'),
    sp(0.954, 0.534, 0.07, 'The globe', 'It hints at learning and at interests that stretched far beyond this drawing room.'),
], ['Art Institute of Chicago: John Thomlinson and His Family', 'https://www.artic.edu/artworks/2169'])
A('AIC882', 'Study of Pigs', 'One pig roots in the straw while another lies stretched asleep in front, in a dim brown sty.\nDecamps enjoyed humble subjects and rich, textured paint. Light falls across the bristly hides, turning farmyard animals into a study of warm colour and shadow. The setting is reduced to shadow and straw, so nothing distracts from the animals.', [
    sp(0.189, 0.691, 0.1, 'Rooting pig', 'The lowered head and arched back are caught with a few confident strokes.'),
    sp(0.529, 0.838, 0.1, 'Sleeper', 'Pale bristles glow softly as the second animal dozes at full length.'),
], ['Art Institute of Chicago: Study of Pigs', 'https://www.artic.edu/artworks/882'])
A('AIC153797', 'Still Life: Wood Tankard and Metal Pitcher', 'A carved wooden tankard and a small pewter jug stand on a pale cloth, with a striped fence or curtain behind.\nGauguin painted this while still working in finance and learning from Pissarro. The small, woven strokes are Impressionist, but the strong shapes and unusual viewpoint already show an independent eye.', [
    sp(0.437, 0.574, 0.11, 'Wooden tankard', 'The heavy vessel with its carved handle is a Norwegian type, weighty and warm in colour.'),
    sp(0.757, 0.697, 0.08, 'Pewter jug', 'Its cool grey metal and slim form contrast with the broad brown tankard.'),
], ['Art Institute of Chicago: Still Life: Wood Tankard and Metal Pitcher', 'https://www.artic.edu/artworks/153797'])
A('AIC64029', 'Bouquet of Flowers in an Earthenware Vase', 'Tulips, irises, roses and many smaller blooms crowd a rounded brown vase against a black background.\nSuch bouquets combine flowers that open at different seasons, assembled from separate studies. Fallen petals on the table remind the viewer that even this abundance will not last. Each flower is shown clearly, with very little overlap to hide it.', [
    sp(0.43, 0.365, 0.12, 'Tulips', 'Highly prized at the time, they flare in red, yellow and pink near the top.'),
    sp(0.276, 0.918, 0.08, 'Fallen blooms', 'Loose flowers and petals lie beside the vase, a gentle hint of decay.'),
], ['Art Institute of Chicago: Bouquet of Flowers in an Earthenware Vase', 'https://www.artic.edu/artworks/64029'])
A('AIC94127', 'Crossing the Ford', 'Riders and cattle wade a shallow river beneath tall trees, with hills fading into a warm evening sky.\nThis is an early work by Inness, made when he followed the composed landscapes of older masters and of the Hudson River painters. Careful drawing and golden light differ greatly from his soft later manner.', [
    sp(0.376, 0.852, 0.07, 'The rider', 'A figure on horseback leads the animals across the shallows in the lower centre.'),
    sp(0.569, 0.275, 0.14, 'Great tree', 'The lofty crown rises against the sky and balances the bank opposite.'),
], ['Art Institute of Chicago: Crossing the Ford', 'https://www.artic.edu/artworks/94127'])
A('AIC20556', 'Young Girl with Hat', 'A girl in a pale pink dress and a white frilled hat sits sideways on a chair, lost in thought.\nMorisot often painted young models in her last years, using long, flowing strokes. The green background sets off the soft whites and pinks, and the lowered eyes give the portrait a wistful air.', [
    sp(0.502, 0.209, 0.1, 'The hat', 'Ruffles and a flower are swept in with quick, light touches of white paint.'),
    sp(0.515, 0.417, 0.07, 'Thoughtful face', 'Downcast eyes and closed lips suggest a mind somewhere far from the sitting.'),
], ['Art Institute of Chicago: Young Girl with Hat', 'https://www.artic.edu/artworks/20556'])
A('AIC39542', 'Cattle at Rest on a Hillside in the Alps', 'Three cattle lie on a grassy slope while pink clouds part to reveal a snowy peak.\nBonheur was famous across Europe and America for her closely observed animals. Late in life she lets the misty colour of the mountain play against the solid, shaggy bodies in the foreground. The animals seem wholly at ease.', [
    sp(0.356, 0.604, 0.1, 'Dark bull', 'The massive animal is modelled with care, from its mottled hide to its curved horns.'),
    sp(0.769, 0.325, 0.08, 'Snowy summit', 'The peak emerges from rosy cloud and gives a sense of great altitude.'),
], ['Art Institute of Chicago: Cattle at Rest on a Hillside in the Alps', 'https://www.artic.edu/artworks/39542'])
A('AIC66144', 'Rocks at the Lighthouse, Biarritz', 'Holiday visitors stroll and paddle along a bright shore below yellow cliffs.\nSorolla painted beaches in full sunlight, working quickly out of doors. Broad strokes of turquoise, ochre and white record the glare and movement of a summer day on the French coast. Small figures in pale summer clothes are scattered among the rocks, busy and carefree.', [
    sp(0.285, 0.549, 0.08, 'Waders', 'A small group in white and red stands at the edge of the foam.'),
    sp(0.447, 0.206, 0.14, 'Sunlit cliffs', 'Warm layers of rock close the bay and catch the full force of the light.'),
], ['Art Institute of Chicago: Rocks at the Lighthouse, Biarritz', 'https://www.artic.edu/artworks/66144'])
A('AIC53058', 'Forêt de Compiègne', 'Pale tree trunks rise from a forest floor dappled with light, painted in loose, rapid strokes of green and blue.\nMorisot leaves parts of the canvas thinly covered, so the picture keeps the freshness of a sketch. Without figures or horizon, it surrounds the viewer with flickering leaves and air.', [
    sp(0.549, 0.343, 0.09, 'Pale trunk', 'A broad beech stem, brushed in silvery tones, stands as the main upright.'),
    sp(0.407, 0.808, 0.12, 'Forest floor', 'Long criss-crossing strokes suggest grass and shifting patches of sunlight.'),
], ['Art Institute of Chicago: Forêt de Compiègne', 'https://www.artic.edu/artworks/53058'])
A('AIC16343', 'Fishing Boats in a Calm', 'Fishing boats lie on glassy water beside a wooden pier while men wade ashore under piled grey clouds.\nVan de Cappelle, a wealthy dyer who painted alongside his business, excelled at still waters. The sky takes up most of the panel and is mirrored below in soft, silvery reflections. Nothing disturbs the hush.', [
    sp(0.529, 0.894, 0.07, 'Wading men', 'Two figures splash through the shallows, the only quick movement in the quiet scene.'),
    sp(0.834, 0.626, 0.08, 'Tall sail', 'The brown sail hangs slack, showing that there is scarcely a breath of wind.'),
], ['Art Institute of Chicago: Fishing Boats in a Calm', 'https://www.artic.edu/artworks/16343'])
A('AIC72190', 'An Old Man in a Fur Cap', 'An elderly bearded man rests his clasped hands on a book, holding spectacles, while his eyes look past them in thought.\nVan der Pluym was related to Rembrandt and probably studied with him. The warm browns, deep shadow and attention to age and contemplation follow that example closely. Books and a globe suggest a scholar.', [
    sp(0.495, 0.355, 0.09, 'Lined face', 'Light picks out the brow, nose and white beard beneath the soft fur cap.'),
    sp(0.743, 0.772, 0.09, 'Hands and spectacles', 'The knotted fingers hold the glasses above the closed book, as if reading has paused.'),
], ['Art Institute of Chicago: An Old Man in a Fur Cap', 'https://www.artic.edu/artworks/72190'])
A('AIC4776', 'The Keeper of the Flock', 'A shepherdess stands knitting or praying among her sheep, outlined against a hazy sun low in the sky.\nMillet lived in Barbizon beside the fields he painted. Placing the lone figure against the light turns an ordinary evening watch into an image of patience and devotion. The wide, flat land makes her seem taller.', [
    sp(0.478, 0.349, 0.07, 'The shepherdess', 'Her head and bowed shoulders are rimmed by the brilliant sky behind.'),
    sp(0.294, 0.643, 0.1, 'The flock', 'Sheep graze in the shadow, their backs catching small edges of light.'),
], ['Art Institute of Chicago: The Keeper of the Flock', 'https://www.artic.edu/artworks/4776'])
A('AIC27962', 'James Vibert, Sculptor', 'A man with a long red beard faces the viewer squarely against a plain pale background.\nHodler painted his friend Vibert, a Swiss sculptor, with strict symmetry and firm outlines. The flat ground and frontal pose give the sitter the presence of a carved monument. Nothing distracts from the face.', [
    sp(0.5, 0.397, 0.07, 'Steady eyes', 'The clear blue gaze meets ours exactly from the centre of the composition.'),
    sp(0.5, 0.626, 0.1, 'The red beard', 'A great fan of copper strands spreads over the white shirt front.'),
], ['Art Institute of Chicago: James Vibert, Sculptor', 'https://www.artic.edu/artworks/27962'])
A('AIC93342', 'Rêverie (Portrait of Gabrielle Borreau)', 'A young woman leans her head on her hand, her long dark hair falling over a white dress with black trimming.\nCourbet painted her against a glowing evening sky and water. The relaxed pose and distant look make this less a formal likeness than a study of a mood. The sunset adds warmth and melancholy.', [
    sp(0.519, 0.337, 0.09, 'Pensive face', "Heavy-lidded eyes look aside, suggesting thoughts far from the painter's studio."),
    sp(0.397, 0.319, 0.09, 'Supporting hand', 'The bent wrist and fingers buried in her hair express languid daydreaming.'),
], ['Art Institute of Chicago: Rêverie (Portrait of Gabrielle Borreau)', 'https://www.artic.edu/artworks/93342'])
A('AIC81516', 'In the Auvergne', 'A young woman spins thread on the crest of a rough hill while goats and sheep graze around her, under a blue sky with small clouds.\nMillet visited the Auvergne in central France and was struck by its open uplands. Seen from below, the herder stands tall and self-reliant. The wind seems to blow across the slope.', [
    sp(0.214, 0.27, 0.07, 'The spinner', 'Distaff in hand, she works at her thread while keeping an eye on the animals.'),
    sp(0.559, 0.184, 0.1, 'Clump of trees', 'A dense round group crowns the hill and balances the figure on the left.'),
], ['Art Institute of Chicago: In the Auvergne', 'https://www.artic.edu/artworks/81516'])
A('AIC879', 'Landscape (The Lock)', 'A wooden lock gate crosses dark water beneath arching trees, with a figure in red beside it.\nConstable grew up among mills and locks on the River Stour, and they remained central to his art. The thick, broken paint and flecks of white are close to the manner of his vigorous sketches.', [
    sp(0.742, 0.643, 0.07, 'Figure at the gate', 'A small touch of red draws the eye to the person working the lock.'),
    sp(0.224, 0.289, 0.1, 'Leaning trunk', 'The pale tree bends across the gloom and frames the water below.'),
], ['Art Institute of Chicago: Landscape (The Lock)', 'https://www.artic.edu/artworks/879'])
A('AIC94240', 'Flowers: Poppies and Daisies', 'Two red poppies and a few daisies stand in a dark jug against an almost black background.\nThis early flower piece by Redon is simple and direct, quite unlike the hazy bouquets of his later years. The blooms glow like small lamps out of the surrounding darkness. The small scale feels intimate and quiet.', [
    sp(0.447, 0.43, 0.08, 'Red poppy', 'Thin, crumpled petals are painted in pure scarlet around a dark centre.'),
    sp(0.214, 0.269, 0.07, 'Daisies', 'Small white flowers with yellow eyes offer a crisp contrast on the left.'),
], ['Art Institute of Chicago: Flowers: Poppies and Daisies', 'https://www.artic.edu/artworks/94240'])
A('AIC16558', 'A Lamplight Study: Herr Joachim', 'A violinist bends over his instrument, bow drawn and fingers on the strings, lit warmly in a dark room.\nThe sitter is Joseph Joachim, one of the most celebrated players of the century. Watts catches the inward concentration of performance, using lamplight and deep shadow to isolate face and hands.', [
    sp(0.397, 0.25, 0.08, 'Concentration', 'Eyes turned down and aside show a musician listening intently to his own playing.'),
    sp(0.795, 0.355, 0.07, 'Left hand', 'The raised fingers over the strings are brightly lit and full of tension.'),
], ['Art Institute of Chicago: A Lamplight Study: Herr Joachim', 'https://www.artic.edu/artworks/16558'])
A('AIC25806', 'View of Genoa', 'The pale buildings of Genoa spread towards a blue sea, seen over gardens and dark trees.\nCorot painted this on his second trip to Italy, working out of doors. He simplifies the city into clear blocks of light and shade, which keeps the wide view calm and legible. The sea closes the distance.', [
    sp(0.447, 0.467, 0.12, 'The city', 'Towers, domes and rooftops are set down as small, luminous shapes.'),
    sp(0.112, 0.482, 0.08, 'Red palazzo', 'A large warm-toned building anchors the left side above the greenery.'),
], ['Art Institute of Chicago: View of Genoa', 'https://www.artic.edu/artworks/25806'])
A('AIC16636', 'Hesitation (Madame Monteaux?)', 'A woman in a rich blue dress stands by a door, studying something small in her hand, while a card lies on the floor.\nStevens made his name painting fashionable women in elegant Paris rooms. The hints of a message and a choice invite the viewer to complete the story.', [
    sp(0.531, 0.25, 0.08, 'Bent head', 'Her downcast face suggests she is weighing what to do next.'),
    sp(0.252, 0.793, 0.06, 'Card on the floor', 'The small white slip is a clue to whatever has caused her pause.'),
], ['Art Institute of Chicago: Hesitation (Madame Monteaux?)', 'https://www.artic.edu/artworks/16636'])
A('AIC180709', 'The Lovers', 'A young couple sit close on a bank in the countryside, she toying with a flower while he leans in to speak.\nFrith was a popular Victorian painter of stories from modern and literary life. Crisp detail in the dresses, hat and foliage supports a moment of shy courtship. The hillside frames the pair.', [
    sp(0.419, 0.313, 0.07, 'Lowered eyes', 'Shaded by her hat, she concentrates on the flower to avoid meeting his look.'),
    sp(0.622, 0.397, 0.07, 'Leaning suitor', 'His bent head and earnest posture show that something important is being said.'),
], ['Art Institute of Chicago: The Lovers', 'https://www.artic.edu/artworks/180709'])

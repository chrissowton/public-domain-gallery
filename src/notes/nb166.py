# Batch 166: paintings from the Art Institute of Chicago.
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src):
    N[i] = dict(about=about, spots=spots, src=[src])

A('AIC59971', 'Saints John the Baptist and Catherine of Alexandria', 'Two saints stand beneath pointed gold arches: a gaunt prophet in animal skins and a crowned woman in a patterned blue gown.\nThe panel comes from the workshop of Paolo Veneziano, the leading Venetian painter of the fourteenth century. It once flanked a larger central image, probably a Virgin and Child, with a matching pair of saints on the other side.', [
    sp(0.291, 0.584, 0.07, 'Unfurled scroll', 'John the Baptist holds a long curling scroll that announces the coming of Christ.'),
    sp(0.849, 0.361, 0.06, 'Catherine’s wheel', 'The spiked wheel recalls the instrument meant for her martyrdom, which broke at her touch.'),
    sp(0.496, 0.111, 0.07, 'Carved rosette', 'An ornate gilded frame with arches and medallions imitates the architecture of Venetian altarpieces.'),
], ['Art Institute of Chicago: Saints John the Baptist and Catherine of Alexandria', 'https://www.artic.edu/artworks/59971'])
A('AIC183006', 'Mourning Virgin', 'Head bowed and fingers laced, the Virgin grieves under a deep green hood against a pale cloudy sky.\nThe panel is a fragment cut from a larger painting of Christ carrying the cross by Jean Hey, a Netherlandish painter working in France. Scientific imaging has linked it to a companion fragment showing Saint John the Evangelist.', [
    sp(0.579, 0.398, 0.09, 'Lowered eyes', 'Heavy lids and a downturned mouth show sorrow held quietly rather than cried aloud.'),
    sp(0.522, 0.719, 0.09, 'Clasped hands', 'Tightly interlaced fingers press together below the chin in prayer and distress.'),
    sp(0.315, 0.235, 0.08, 'Dark hood', 'The broad green mantle frames the white wimple and sets the face apart.'),
], ['Art Institute of Chicago: Mourning Virgin', 'https://www.artic.edu/artworks/183006'])
A('AIC25749', 'Saint John the Evangelist', 'A young man with long auburn hair lifts his eyes and crosses his hands over his red robe.\nThe fragment once belonged to the same scene of Christ carrying the cross as a panel of the mourning Virgin. Jean Hey painted it with a smooth, exact finish, and the wooden beam still slants across the sky behind him.', [
    sp(0.654, 0.261, 0.07, 'Upward gaze', 'His glistening eyes turn toward the figure of Christ that was once beside him.'),
    sp(0.508, 0.71, 0.1, 'Crossed hands', 'Both hands rest on his chest in a gesture of pity and devotion.'),
    sp(0.785, 0.157, 0.09, 'The cross beam', 'A plank of the cross cuts diagonally across the corner of the landscape.'),
], ['Art Institute of Chicago: Saint John the Evangelist', 'https://www.artic.edu/artworks/25749'])
A('AIC89626', 'Toning the Bell', 'In a dim foundry, a violinist sounds a note while a craftsman taps a newly cast bell and listens.\nWalter Shirlaw, born in Scotland and raised in America, painted this as a student in Munich. The dark tones and sturdy country figures show the lessons of German realism, and it became his best known work.', [
    sp(0.379, 0.397, 0.06, 'The violinist', 'His bow gives the pitch against which the metal of the bell is judged.'),
    sp(0.491, 0.751, 0.1, 'New bell', 'The great bronze bell lies tilted on timbers, waiting to be tuned.'),
    sp(0.833, 0.793, 0.07, 'Watching child', 'A small girl in a white cap stands close to see what happens.'),
], ['Art Institute of Chicago: Toning the Bell', 'https://www.artic.edu/artworks/89626'])
A('AIC219254', 'Inside the Colosseum', 'Shafts of sunlight fall between broken arches where plants sprout from the ancient masonry, and tiny figures gather below.\nFranz Ludwig Catel painted the Roman amphitheatre around 1823, soon after restoration work began. The architect Giuseppe Valadier is shown presenting plans to a cardinal, recording a moment of official care for the ruin.', [
    sp(0.553, 0.885, 0.07, 'The presentation', 'A group in dark coats meets on the path as plans are offered for inspection.'),
    sp(0.251, 0.283, 0.1, 'Overgrown arches', 'Ivy and shrubs crowd the crumbling vaults that centuries of neglect had left open.'),
    sp(0.741, 0.143, 0.09, 'Evening sky', 'A wedge of soft blue and rose light opens between the towering walls.'),
], ['Art Institute of Chicago: Inside the Colosseum', 'https://www.artic.edu/artworks/219254'])
A('AIC12888', 'Portrait of the Artist’s Sister', "A young woman in a dark blue dress sits upright on a chair, hands folded, before a speckled wall.\nGeorges Lemmen took up the method of painting in small dots after seeing Georges Seurat's great park scene in Brussels. Few artists used the technique for portraits, but here it yields a tense, inward likeness.", [
    sp(0.505, 0.24, 0.09, 'Steady gaze', 'Her level eyes and closed mouth give the portrait its guarded, serious mood.'),
    sp(0.614, 0.897, 0.07, 'Folded hands', 'The clasped hands rest in her lap, as still as the rest of her.'),
    sp(0.895, 0.417, 0.1, 'Dotted background', 'Countless touches of orange, blue and yellow shimmer together behind her dark shape.'),
], ['Art Institute of Chicago: Portrait of the Artist’s Sister', 'https://www.artic.edu/artworks/12888'])
A('AIC81551', 'The Place du Havre, Paris', 'Carriages, omnibuses and crowds swirl across a broad square under tall pale apartment blocks.\nCamille Pissarro looked down on the scene from an upper window in 1893. Having tried painting in tiny dots, he returned to loose brushwork and took up the modern city, a subject most of his fellow Impressionists had left behind.', [
    sp(0.519, 0.848, 0.09, 'Carriages', 'Dark cabs and horses knot together in the busy lower part of the square.'),
    sp(0.386, 0.723, 0.07, 'Street lamps', 'Slender red-brown posts stand upright among the moving traffic and passers-by.'),
    sp(0.651, 0.324, 0.1, 'Building fronts', 'Rows of windows and shopfronts are laid in with flickering strokes of violet and cream.'),
], ['Art Institute of Chicago: The Place du Havre, Paris', 'https://www.artic.edu/artworks/81551'])
A('AIC71573', 'A Holiday', 'Children in white frocks and bright hats wade, stoop and chatter in the shallows of a windy beach.\nEdward Henry Potthast became best known for seaside scenes like this one. Broken brushwork and clear colour catch the glare on wet sand and the carefree mood of a day by the ocean.', [
    sp(0.339, 0.733, 0.09, 'Crouching girl', 'A girl with a yellow bow squats at the edge, intent on something in the water.'),
    sp(0.793, 0.381, 0.08, 'Yellow sun hat', 'A child in a straw hat steps gingerly through the glittering shallows.'),
    sp(0.712, 0.163, 0.09, 'Rolling surf', 'Lines of white foam break across the blue-green sea behind the players.'),
], ['Art Institute of Chicago: A Holiday', 'https://www.artic.edu/artworks/71573'])
A('AIC25787', 'The Virgin and Saint John the Evangelist', 'Two mourners press close against a golden ground, one wiping away tears and the other shading his eyes.\nMade in the workshop of the Amsterdam painter Jacob Cornelisz. van Oostsanen, the panel once faced a scene of the Crucifixion. Their weighty, lifelike grief contrasts with the holy space of the gilded background.', [
    sp(0.155, 0.426, 0.08, 'Weeping Virgin', 'She raises a white cloth to her face beneath the folds of her veil.'),
    sp(0.614, 0.224, 0.08, 'John’s gesture', 'The apostle lifts a hand to his brow as he looks toward the suffering.'),
    sp(0.392, 0.061, 0.07, 'Gold ground', 'A tooled golden surface sets the pair outside ordinary time and place.'),
], ['Art Institute of Chicago: The Virgin and Saint John the Evangelist', 'https://www.artic.edu/artworks/25787'])
A('AIC16340', 'Mountain Road with Travelers', 'A winding road climbs past a great leaning tree while a valley and blue hills open into the distance.\nJoos de Momper the Younger specialised in sweeping panoramas that pit wild nature against far views. Travellers resting and pressing on along the way would have suggested to viewers the journey of life.', [
    sp(0.671, 0.853, 0.08, 'Travellers', 'Small figures and a wagon pause on the roadside in patches of red and white.'),
    sp(0.488, 0.284, 0.13, 'Leaning tree', 'A twisting trunk and dense crown divide the dark foreground from the open valley.'),
    sp(0.203, 0.584, 0.1, 'River valley', 'Pale water snakes through fields toward a hazy blue horizon.'),
], ['Art Institute of Chicago: Mountain Road with Travelers', 'https://www.artic.edu/artworks/16340'])
A('AIC79586', 'Portrait of Mme Lisle and Mme Loubens', "Two women in dark dresses sit side by side, one turned with folded arms, the other facing forward with clasped hands.\nEdgar Degas seldom took commissions and usually painted people he knew. Left unfinished, this double portrait shows two friends of Édouard Manet's family, with broad unresolved passages around them.", [
    sp(0.208, 0.255, 0.07, 'Mme Lisle', 'She looks sideways from under a small hat decorated with flowers.'),
    sp(0.722, 0.604, 0.07, 'Clasped hands', 'Mme Loubens holds her hands together in her lap, patient and reserved.'),
    sp(0.285, 0.085, 0.08, 'Unfinished passages', 'Loose patches of paint and bare forms show where the work was left incomplete.'),
], ['Art Institute of Chicago: Portrait of Mme Lisle and Mme Loubens', 'https://www.artic.edu/artworks/79586'])
A('AIC53495', 'A Witches’ Sabbath', 'Out of the gloom a witch riding a goat charges in, broom raised, scattering a rabble of strange creatures.\nCornelis Saftleven painted such nightmares for a public that relished them. Wild invention is joined to close study of real animals, from insect wings on one howling demon to the splayed limbs of a frog.', [
    sp(0.122, 0.444, 0.08, 'The witch', 'Astride a pale goat, she drives forward and sends the devils fleeing.'),
    sp(0.783, 0.474, 0.08, 'Moth wings', 'A howling monster carries patterned wings copied faithfully from a living insect.'),
    sp(0.895, 0.563, 0.08, 'Horned figure', 'A half-human devil throws up an arm as it recoils from the attack.'),
], ['Art Institute of Chicago: A Witches’ Sabbath', 'https://www.artic.edu/artworks/53495'])
A('AIC14630', 'Palazzo Dario, Venice', 'An ornate palace front rises from a canal, its windows and round inlays dissolving into violet and green light.\nClaude Monet hesitated to paint Venice because so many pictures of it were already on sale. Once there in 1908, the colour and air won him over, and he gave a famous facade a hazy, personal look.', [
    sp(0.635, 0.314, 0.1, 'Marble roundels', 'Circular decorations and arched windows are suggested with soft dabs of colour.'),
    sp(0.498, 0.573, 0.08, 'Gondola', 'A dark slender boat glides across the foot of the building.'),
    sp(0.447, 0.865, 0.13, 'Canal reflections', 'Short horizontal strokes of blue, green and lilac make the water tremble.'),
], ['Art Institute of Chicago: Palazzo Dario, Venice', 'https://www.artic.edu/artworks/14630'])
A('AIC47159', 'Meekness', 'A serene young woman in rose and gold sits against a gilded wall and feeds a lamb from her hand.\nEustache Le Sueur painted the figure as one of eight Beatitudes, the blessed qualities named in the Sermon on the Mount, for a private chapel in Paris. The lamb stands for gentleness.', [
    sp(0.369, 0.543, 0.08, 'Trusting lamb', 'The lamb rears up against her knee to nuzzle her open palm.'),
    sp(0.469, 0.282, 0.07, 'Bowed head', 'Her lowered face and calm profile express mildness without any show.'),
    sp(0.235, 0.125, 0.08, 'Gilded wall', 'A patterned gold backdrop gives the figure the air of a sacred emblem.'),
], ['Art Institute of Chicago: Meekness', 'https://www.artic.edu/artworks/47159'])
A('AIC14647', 'Young Woman Sewing', 'A young woman bends over her needlework, with a great vase of flowers glowing behind her in a blue room.\nPierre-Auguste Renoir painted this quiet domestic moment in 1879, possibly using Aline Charigot, his future wife, as the model. Cobalt blue rules the picture, set off by touches of red and yellow.', [
    sp(0.391, 0.517, 0.08, 'Absorbed face', 'Lowered lids and parted fringe show her complete attention to the stitches.'),
    sp(0.458, 0.835, 0.08, 'Busy hands', 'Her fingers gather the cloth and thread, painted in quick feathery strokes.'),
    sp(0.725, 0.209, 0.11, 'Bouquet', 'Red, white and purple blooms burst from a dark blue vase.'),
], ['Art Institute of Chicago: Young Woman Sewing', 'https://www.artic.edu/artworks/14647'])
A('AIC59002', 'Souvenir of the Environs of Lake Nemi', 'Evening light lingers over a still lake fringed with dark trees, with a village on the far hill.\nCamille Corot had visited this Italian crater lake but painted the view from memory years after his return to Paris. The result is less a record than a dream of quiet, broken only by one bather.', [
    sp(0.763, 0.837, 0.06, 'Lone bather', 'A pale figure hauls herself from the water by an overhanging branch.'),
    sp(0.763, 0.307, 0.14, 'Great willow', 'Silvery feathered foliage leans out from the bank and darkens the water.'),
    sp(0.305, 0.572, 0.08, 'Hill village', 'Low buildings sit along the ridge, catching the last of the light.'),
], ['Art Institute of Chicago: Souvenir of the Environs of Lake Nemi', 'https://www.artic.edu/artworks/59002'])
A('AIC109487', 'Portrait of a Young Woman', "A woman in a white cap and dark bodice with russet sleeves gazes past the viewer, holding her gloves.\nJoachim Beuckelaer is better known for crowded market scenes, so this quiet portrait of 1562 is unusual. Antwerp's prosperous merchant families often ordered small likenesses like it to mark their standing.", [
    sp(0.850, 0.109, 0.08, 'Age inscription', 'Lettering beside her head gives the year and records that she was twenty-four.'),
    sp(0.501, 0.814, 0.08, 'Gloves in hand', 'Folded leather gloves were a mark of comfort and good social position.'),
    sp(0.599, 0.918, 0.07, 'Silver chain', 'The heavy links at her waist display wealth with careful restraint.'),
], ['Art Institute of Chicago: Portrait of a Young Woman', 'https://www.artic.edu/artworks/109487'])
A('AIC151108', 'The Mill Pond', 'A blazing orange tree stands over a green bank, and the pond beyond melts into autumn haze.\nGeorge Inness sought a spiritual mood in ordinary countryside. Late in life he let outlines soften and colours glow, so that the rower at middle distance almost disappears into the warmth of the season.', [
    sp(0.299, 0.23, 0.14, 'Flaming tree', 'Its red-orange crown is the brightest note and towers over the scene.'),
    sp(0.583, 0.625, 0.07, 'Distant rower', 'A small figure in a boat is half lost among the warm shadows.'),
    sp(0.630, 0.737, 0.08, 'Fallen branch', 'Pale dead wood lies on the grass and catches the light.'),
], ['Art Institute of Chicago: The Mill Pond', 'https://www.artic.edu/artworks/151108'])
A('AIC16257', 'Virgin and Child Crowned by Angels', 'Two angels lower a jewelled crown over Mary, who sits in a flowing red mantle as her child leafs through a book.\nColyn de Coter worked in Brussels around 1490. Lettering along the hem hails the Queen of Heaven, words from a hymn often sung in rich choral settings at the court.', [
    sp(0.506, 0.115, 0.08, 'Heavenly crown', 'Two angels hold the golden crown just above her bowed head.'),
    sp(0.398, 0.501, 0.07, 'Child with book', 'The infant turns the pages with a lively, curious hand.'),
    sp(0.325, 0.835, 0.1, 'Red mantle', 'Deep folds edged with gold lettering spill across the patterned tiled floor.'),
], ['Art Institute of Chicago: Virgin and Child Crowned by Angels', 'https://www.artic.edu/artworks/16257'])
A('AIC37741', 'Watering Place at Marly', 'White clouds drift over a bright village, a long pale road and the edge of a railed pool.\nAlfred Sisley moved to Marly-le-Roi in 1875 and lived beside this watering place. It was all that survived of the elaborate water gardens that Louis XIV had laid out in his park nearby.', [
    sp(0.163, 0.77, 0.09, 'The pool', 'Posts and a low rail edge the water, the last trace of royal gardens.'),
    sp(0.488, 0.755, 0.06, 'Strollers', 'Tiny figures in blue and white pause on the sunlit road.'),
    sp(0.366, 0.203, 0.14, 'Summer clouds', 'Puffy white shapes are brushed thickly across a fresh blue sky.'),
], ['Art Institute of Chicago: Watering Place at Marly', 'https://www.artic.edu/artworks/37741'])
A('AIC863', 'Pastoral Landscape with Ruins', 'Herders rest with cattle, sheep and a white horse beneath the broken arches of an old aqueduct.\nAdriaen van de Velde bathed this Italian countryside in warm evening sun. Dutch city dwellers could enjoy it as a vision of rural calm, built from careful studies of animals and earlier pastoral painters.', [
    sp(0.407, 0.636, 0.08, 'White horse', 'The pale horse stands out sharply against the shadowed bank.'),
    sp(0.224, 0.696, 0.07, 'Resting herder', 'A woman sits among the animals, unhurried in the fading warmth.'),
    sp(0.183, 0.24, 0.13, 'Ruined arches', 'Tall fragments of ancient stonework frame a view of soft blue sky.'),
], ['Art Institute of Chicago: Pastoral Landscape with Ruins', 'https://www.artic.edu/artworks/863'])
A('AIC146272', 'The Marsh', "Great oaks rise over a flat marsh where women wash linen and cattle wander under a clouded sky.\nConstant Troyon belonged to the Barbizon painters, who worked outdoors around the forest of Fontainebleau. He was drawn to everyday country tasks and to the weather's drama, long before turning mainly to animals.", [
    sp(0.437, 0.831, 0.07, 'Washerwomen', "Small figures kneel at the water's edge, cleaning and spreading out cloth."),
    sp(0.285, 0.369, 0.14, 'Massive oak', 'A broad crown of russet and green dominates the left of the view.'),
    sp(0.773, 0.277, 0.12, 'Billowing clouds', 'Heaped white clouds move across the blue and lend the calm scene energy.'),
], ['Art Institute of Chicago: The Marsh', 'https://www.artic.edu/artworks/146272'])
A('AIC45838', 'Snow at Louveciennes', 'Bare trees trace dark lines over a white garden, with walls and houses half hidden under heavy snow.\nCamille Pissarro painted this small panel near his home west of Paris. A narrow range of whites, browns and grey blues, applied briskly, gives it the freshness of something done out of doors in the cold.', [
    sp(0.844, 0.729, 0.06, 'Lone walker', 'A single dark figure trudges across the snow among the trunks.'),
    sp(0.529, 0.341, 0.14, 'Bare branches', 'Twisting limbs crisscross the pale sky in quick, wiry strokes.'),
    sp(0.183, 0.667, 0.08, 'Snowy roofs', 'Low buildings and a wall emerge softly from the winter whiteness.'),
], ['Art Institute of Chicago: Snow at Louveciennes', 'https://www.artic.edu/artworks/45838'])
A('AIC100342', 'Saint Francis', 'A bearded friar in a rough brown habit crosses his arms over a small crucifix and lowers his eyes.\nPeter Paul Rubens painted Francis of Assisi at a time when reformed orders were helping to revive Catholic life in the Southern Netherlands. The close, portrait-like view invites quiet meditation alongside him.', [
    sp(0.539, 0.407, 0.08, 'Crossed hands', 'The hands bear the wounds that echo those of the crucified Christ.'),
    sp(0.728, 0.282, 0.06, 'Small crucifix', 'He cradles the cross against his shoulder as the focus of prayer.'),
    sp(0.553, 0.689, 0.07, 'Rope belt', 'A knotted cord around the coarse habit speaks of chosen poverty.'),
], ['Art Institute of Chicago: Saint Francis', 'https://www.artic.edu/artworks/100342'])
A('AIC76212', 'Portrait of the Maistre Sisters', 'Two sisters lean together under dark foliage, one in white muslin and the other in black.\nAntoine-Jean Gros painted them in 1796, in the light gowns and delicate gold jewellery then in fashion. A breeze seems to stir their gauzy fabrics and chestnut curls, while their embrace suggests protective affection.', [
    sp(0.292, 0.553, 0.08, 'Embracing arm', 'Ninette, in black, wraps an arm securely around the waist of Suzette.'),
    sp(0.131, 0.313, 0.08, 'Sheer veil', 'Translucent white fabric floats from the curls and catches the light.'),
    sp(0.906, 0.353, 0.08, 'Mountain view', 'A distant green landscape opens beside the shadowy screen of leaves.'),
], ['Art Institute of Chicago: Portrait of the Maistre Sisters', 'https://www.artic.edu/artworks/76212'])
A('AIC39954', 'Seventeenth-Century Interior', 'A lute, a sword, sheet music and rich textiles crowd around a carved chair and a draped table.\nCharles Gifford Dyer, a Chicagoan trained in Paris and Munich, arranged objects a worldly collector might own. Its close attention to surfaces recalls Dutch still lifes, as does its hint that pleasures pass.', [
    sp(0.203, 0.793, 0.09, 'Lute', 'The rounded wooden back of the instrument gleams in the foreground.'),
    sp(0.77, 0.209, 0.07, 'Porcelain jar', 'Blue and white Chinese porcelain stands brightly against the dark wall.'),
    sp(0.811, 0.605, 0.09, 'Turkish carpet', 'A red patterned Oushak rug hangs heavily over the table.'),
], ['Art Institute of Chicago: Seventeenth-Century Interior', 'https://www.artic.edu/artworks/39954'])
A('AIC120296', 'Wind-Swept Sands', 'Pale dunes tufted with grass stretch below a low band of green shrubs and a wide grey sky.\nWilliam Merritt Chase painted the land around his summer art school at Shinnecock on Long Island. Quick strokes and thin washes catch an overcast day, the kind of direct observation he urged on his students.', [
    sp(0.508, 0.511, 0.1, 'Ridge of shrubs', 'A strip of dark green separates the open sand from the sky.'),
    sp(0.732, 0.867, 0.05, 'Beach grass', 'Isolated tufts are flicked in to break up the bare foreground.'),
    sp(0.508, 0.214, 0.16, 'Overcast sky', 'Thin streaks of white and grey fill more than half the canvas.'),
], ['Art Institute of Chicago: Wind-Swept Sands', 'https://www.artic.edu/artworks/120296'])
A('AIC84096', 'Dead Birds and Shot Bags', 'Lifeless game birds lie twisted on a ledge beside hunting gear and scattered shot, lit against a brown wall.\nThe picture is attributed to Pieter Boel, an Antwerp specialist in game still lifes. The curving poses show off each separate feather and the pattern of the plumage with patient accuracy.', [
    sp(0.193, 0.44, 0.09, 'Ruddy plumage', 'Soft reddish-brown feathers are picked out patiently, stroke by fine stroke.'),
    sp(0.447, 0.523, 0.08, 'Banded wing', 'Striped blue-grey feathers make a sharp pattern in the middle of the heap.'),
    sp(0.244, 0.894, 0.05, 'Loose shot', 'A few dark pellets on the ledge recall how the birds were taken.'),
], ['Art Institute of Chicago: Dead Birds and Shot Bags', 'https://www.artic.edu/artworks/84096'])
A('AIC2166', 'The Wedding at Cana', 'Guests in splendid colours crowd a long table beneath columns, while servants bustle and animals wait underfoot.\nGiuseppe Maria Crespi shows the feast where Jesus performed his first miracle. At one end he speaks with his mother, and at the other the astonished host and a servant sample water turned into wine.', [
    sp(0.109, 0.353, 0.07, 'Christ', 'In blue and red, Jesus turns quietly toward the woman beside him.'),
    sp(0.569, 0.735, 0.1, 'Kneeling servant', "A young man in red and white offers a glass at the table's edge."),
    sp(0.748, 0.136, 0.09, 'Sideboard', 'Gleaming plates and glassware rise in a tier behind the celebration.'),
], ['Art Institute of Chicago: The Wedding at Cana', 'https://www.artic.edu/artworks/2166'])
A('AIC25872', 'The White Bridge', 'A slender white footbridge glimmers through fresh green leaves above a shallow brook.\nJohn Henry Twachtman painted Horseneck Brook, which ran through his property in Connecticut. He returned to the little white bridge at least six times, varying its shape, and wove foliage and water together with soft feathery strokes.', [
    sp(0.271, 0.543, 0.1, 'White railing', 'The pale latticed span is half hidden by the young branches.'),
    sp(0.417, 0.334, 0.13, 'Young trees', 'Thin trunks and airy leaves spread a veil of bright green.'),
    sp(0.772, 0.877, 0.1, 'Shallow water', 'Touches of brown, violet and blue suggest the brook moving below.'),
], ['Art Institute of Chicago: The White Bridge', 'https://www.artic.edu/artworks/25872'])
A('AIC86998', 'Sandvika, Norway', 'A curved bridge, red walls and snow-laden roofs huddle beneath a blue mountain in a haze of falling white.\nClaude Monet travelled to Norway in 1895 and struggled at first with the deep snow. During two months he nevertheless painted 29 views, several of them showing this village near Oslo.', [
    sp(0.386, 0.857, 0.09, 'Arched bridge', 'The dark hump of the footbridge anchors the pale foreground.'),
    sp(0.549, 0.494, 0.09, 'Snowbound houses', 'Red and blue walls peep out under thick white roofs.'),
    sp(0.386, 0.221, 0.12, 'Blue mountain', 'A soft frosted peak fills the sky behind the village.'),
], ['Art Institute of Chicago: Sandvika, Norway', 'https://www.artic.edu/artworks/86998'])
A('AIC80539', 'Portrait of a Young Lady', 'A young woman with auburn hair gazes out, framed by a great lace collar and a dress striped in black and orange.\nPaulus Moreelse of Utrecht specialised in courtly portraits. Her pearls, gold and enormous jewelled brooch show wealth drawn from distant trade, and suggest a sitter of high rank.', [
    sp(0.491, 0.699, 0.09, 'Great brooch', 'A large cluster of goldwork hangs from a black ribbon rosette.'),
    sp(0.259, 0.522, 0.09, 'Lace collar', 'Intricate openwork stands stiffly around the neck, every thread described.'),
    sp(0.608, 0.146, 0.07, 'Feather ornament', 'A red plume and a sparkling jewel crown the piled hair.'),
], ['Art Institute of Chicago: Portrait of a Young Lady', 'https://www.artic.edu/artworks/80539'])
A('AIC16347', 'An Elegant Company', 'Fashionable men and women fill a tall room, drinking, talking and courting around a woman in shimmering silver.\nPieter Codde of Amsterdam was a master of these merry companies. He skilfully links eighteen guests and attendants through glances, gestures and poses, keeping the eye moving all across this privileged gathering.', [
    sp(0.559, 0.700, 0.07, 'Silver satin', 'The bright gown at the centre draws the eye among darker clothes.'),
    sp(0.132, 0.827, 0.07, 'Idle cello', 'A large stringed instrument rests by scattered papers, ready for music.'),
    sp(0.681, 0.482, 0.06, 'Commanding guest', 'A tall man in black with a broad white collar stands at the heart.'),
], ['Art Institute of Chicago: An Elegant Company', 'https://www.artic.edu/artworks/16347'])
A('AIC16370', 'Fishing Boats off an Estuary', 'Sailing boats and small craft float on calm water under an enormous bank of grey cloud.\nJan van Goyen painted this in 1633, using a low horizon and nearly a single range of colour. His swift handling let him supply waterscapes in many sizes to buyers rich and modest alike.', [
    sp(0.803, 0.669, 0.08, 'Tall sail', 'The brown sail of the nearest boat stands against the pale horizon.'),
    sp(0.081, 0.819, 0.07, 'Fishermen', 'Men work from a low boat beside stakes set in the shallows.'),
    sp(0.468, 0.201, 0.15, 'Heavy clouds', 'Broad soft masses of grey give the flat scene its movement.'),
], ['Art Institute of Chicago: Fishing Boats off an Estuary', 'https://www.artic.edu/artworks/16370'])
A('AIC154495', 'Civil War Regalia of Major Levi Gheen McCauley', 'Crossed swords, a cap, a canteen, sashes and medals seem to hang from a plain tan wall.\nGeorge Cope painted these keepsakes for his friend Major McCauley to honour service in the Civil War. Crisp detail and cast shadows fool the eye into taking the painted objects for real ones.', [
    sp(0.502, 0.188, 0.07, 'Officer’s cap', 'The dark kepi bears a cross badge and the number seven.'),
    sp(0.465, 0.726, 0.07, 'Canteen', 'A round cloth-covered flask marked with a seven hangs at the bottom.'),
    sp(0.789, 0.104, 0.05, 'Medal', 'A small ribboned decoration is pinned high, throwing its own slight shadow.'),
], ['Art Institute of Chicago: Civil War Regalia of Major Levi Gheen McCauley', 'https://www.artic.edu/artworks/154495'])
A('AIC495', 'Coast Scene', 'Fishing vessels rest on glassy water while clouds pile high above and figures go about their work ashore.\nAttributed to Reinier Nooms, the picture shows herring busses off a low coast. Fishing, shipbuilding and foreign trade were all sources of Dutch pride, which made calm sea views like this widely popular.', [
    sp(0.51, 0.647, 0.11, 'Brown sails', 'Raised sails tower over the hulls and are mirrored in the still water.'),
    sp(0.591, 0.897, 0.07, 'On the shore', 'Small figures carry and gather along the strip of dark sand.'),
    sp(0.602, 0.23, 0.14, 'Towering clouds', 'Cream and grey billows take up most of the panel.'),
], ['Art Institute of Chicago: Coast Scene', 'https://www.artic.edu/artworks/495'])
A('AIC86323', 'The Entombment', "Mourners lower the pale body of Christ into a stone tomb on a white cloth, under a darkening sky.\nGuercino's account books show that he charged by the figure. The client would pay for only one full length, one bust and three half lengths, and the painter turned that limit into a compact, tender composition.", [
    sp(0.710, 0.508, 0.09, 'Body of Christ', 'His head falls to one side as strong hands support him.'),
    sp(0.478, 0.481, 0.08, 'Grieving mother', 'Wrapped in blue, Mary covers her face as she weeps.'),
    sp(0.61, 0.14, 0.07, 'Distant crosses', 'Thin crosses on the hill recall what has just taken place.'),
], ['Art Institute of Chicago: The Entombment', 'https://www.artic.edu/artworks/86323'])
A('AIC117476', 'Merrymakers in an Inn', 'A couple dance on the bare boards of a lofty tavern while a fiddler plays and villagers drink and smoke.\nAdriaen van Ostade spent his long Haarlem career on peasant life. This late work of 1674 has the clear colour and fine finish that buyers of the time had come to prefer.', [
    sp(0.429, 0.689, 0.09, 'Dancing couple', 'A man kicks up his heels opposite a woman in a white cap.'),
    sp(0.651, 0.482, 0.06, 'Fiddler', 'Raised above the company, the musician keeps the dance going.'),
    sp(0.298, 0.866, 0.07, 'Littered floor', 'An upturned bench, a jug and scraps suggest a long, lively day.'),
], ['Art Institute of Chicago: Merrymakers in an Inn', 'https://www.artic.edu/artworks/117476'])
A('AIC87633', 'Jacob’s Farewell to Benjamin', "An old man in a fur cap stands in a shadowed doorway, looking down at a boy seen from behind.\nA follower of Rembrandt painted what is taken to be Jacob letting his youngest son Benjamin go to Egypt. Hiding the boy's face throws all the doubt and reluctance onto the father.", [
    sp(0.409, 0.345, 0.08, 'Downcast father', 'His lowered eyes betray his fear of losing another son.'),
    sp(0.182, 0.595, 0.08, 'Boy from behind', 'Fair-haired Benjamin waits with his back to us for permission to leave.'),
    sp(0.544, 0.845, 0.07, 'Resting hand', 'One lit hand hangs forward, hesitant, against the dark robe.'),
], ['Art Institute of Chicago: Jacob’s Farewell to Benjamin', 'https://www.artic.edu/artworks/87633'])
A('AIC13742', 'Herself', 'A rosy-cheeked woman in a headscarf, grey shawl and pink blouse sits looking straight out.\nRobert Henri painted Biddy Cummings during a summer in Ireland in 1913, as a companion to a portrait of her husband. The title borrows a local term of affection, and the thick paint matches her forthright presence.', [
    sp(0.427, 0.323, 0.08, 'Ruddy face', 'Bright dabs of red and pink give her weathered cheeks warmth.'),
    sp(0.634, 0.532, 0.09, 'Grey shawl', 'Broad loose strokes shape the heavy wrap around her shoulders.'),
    sp(0.453, 0.902, 0.09, 'Blue apron', 'A swath of blue cools the lower edge of the composition.'),
], ['Art Institute of Chicago: Herself', 'https://www.artic.edu/artworks/13742'])
A('AIC13745', 'Himself', "A white-haired man with a ruddy face and reddish beard sits holding a stick and meeting the viewer's eye.\nRobert Henri painted the fisherman Johnnie Cummings in Ireland in 1913, as a pair with a portrait of his wife. The informal pose and lush brushwork give him a brusque dignity.", [
    sp(0.556, 0.282, 0.08, 'Blue eyes', 'Pale sharp eyes shine out from the reddened, weathered skin.'),
    sp(0.582, 0.49, 0.07, 'Green neckcloth', 'A patch of green at the throat enlivens the browns and greys.'),
    sp(0.802, 0.824, 0.08, 'Folded hands', 'His large working hands close firmly around the upright stick.'),
], ['Art Institute of Chicago: Himself', 'https://www.artic.edu/artworks/13745'])
A('AIC93372', 'Study Head of a Bearded Man', 'A man with grizzled curls and a full beard lifts his eyes in profile, a fur slung over his bare shoulder.\nFrans Floris, who ran a busy workshop in Antwerp, painted such heads to try out characters and expressions for larger works. This one may have been meant for Hercules.', [
    sp(0.374, 0.23, 0.08, 'Raised eye', 'The upward glance and parted lips suggest a moment of strong feeling.'),
    sp(0.075, 0.073, 0.05, 'Hidden initials', 'Three faint letter Fs against the dark corner stand for Frans Floris.'),
    sp(0.224, 0.835, 0.1, 'Animal pelt', 'A spotted fur across the shoulder hints at a heroic role.'),
], ['Art Institute of Chicago: Study Head of a Bearded Man', 'https://www.artic.edu/artworks/93372'])
A('AIC111613', 'The Temptation of the Magdalene', 'Mary Magdalene dozes with her cheek on her hand while an old woman offers jewels and an angel leans close.\nJacob Jordaens stages a contest for her soul, with a demon clutching snakes in the shadows. Earthy faces and strong light and shade show the vigorous realism of this Antwerp painter.', [
    sp(0.491, 0.347, 0.07, 'Closed eyes', 'Head propped on her hand, she seems caught between two voices.'),
    sp(0.286, 0.73, 0.09, 'Tempting jewels', 'The old woman dangles chains above a gleaming metal basin.'),
    sp(0.721, 0.219, 0.07, 'Guardian angel', 'The winged youth bends near with calm and serious counsel.'),
], ['Art Institute of Chicago: The Temptation of the Magdalene', 'https://www.artic.edu/artworks/111613'])
A('AIC16398', 'The Music Lesson', 'A young woman in pale satin holds a violin and points to the music as a lute player looks up from the shadows.\nJacob Ochtervelt lights her brightly and leaves him partly dim. Her instrument was then mostly played by men, and her air of authority upends the usual lesson.', [
    sp(0.739, 0.584, 0.07, 'Violin', 'She holds the instrument upright, an unusual choice for a woman then.'),
    sp(0.181, 0.689, 0.08, 'Lute player', 'Seen in profile, the young man turns his face up toward her.'),
    sp(0.829, 0.793, 0.06, 'Sleeping dog', 'A small spaniel curls on the green cushion beside the table.'),
], ['Art Institute of Chicago: The Music Lesson', 'https://www.artic.edu/artworks/16398'])
A('AIC111622', 'The Crucifixion', 'Christ hangs gaunt on the cross over a stony hill, with Mary and John crying out at either side.\nCarlo Crivelli mixed grace with harshness, sharply drawing every wound, rock and bare twig. A lifting loincloth and a sail filled by the same wind quietly hint at victory over death.', [
    sp(0.477, 0.241, 0.07, 'Head of Christ', 'Sunken eyes and an open mouth make the suffering painfully direct.'),
    sp(0.496, 0.824, 0.05, 'Skull', 'A skull at the foot of the cross marks the place of death.'),
    sp(0.773, 0.49, 0.07, 'Anguished John', 'The young apostle lifts a tearful face and wrings his hands.'),
], ['Art Institute of Chicago: The Crucifixion', 'https://www.artic.edu/artworks/111622'])
A('AIC42949', 'Portrait of Jeanne Wenz', 'A young woman with cropped auburn hair sits in strict profile against a mottled blue-green wall.\nHenri de Toulouse-Lautrec was a 22-year-old student when he painted Jeanne Wenz, partner of a fellow pupil. The side view recalls Renaissance portraits, while restrained colour with flecks of pink and green feels modern.', [
    sp(0.593, 0.418, 0.08, 'Sharp profile', 'Her firm outline of nose and chin stands clear against the wall.'),
    sp(0.647, 0.606, 0.05, 'White collar', 'A small touch of white at the throat relieves the dark jacket.'),
    sp(0.209, 0.539, 0.05, 'Turned chair post', 'The carved wooden finial behind her echoes her upright, self-contained pose.'),
], ['Art Institute of Chicago: Portrait of Jeanne Wenz', 'https://www.artic.edu/artworks/42949'])
A('AIC16539', 'Girl Standing before a Mirror', 'A girl in amber and white satin turns from a gilt-framed mirror on a carpeted table and looks toward the viewer.\nCaspar Netscher, a pupil of Gerard ter Borch, was admired for painting gleaming fabric without visible strokes. The pearls, mirror and imported rug invite thoughts about beauty and vanity.', [
    sp(0.848, 0.417, 0.08, 'Gilded mirror', 'Her pointing finger directs attention to the glass on the table.'),
    sp(0.283, 0.897, 0.1, 'Shining satin', 'Smooth highlights make the pale skirt seem to rustle and gleam.'),
    sp(0.848, 0.772, 0.09, 'Persian carpet', 'A dense patterned rug drapes the table as a costly possession.'),
], ['Art Institute of Chicago: Girl Standing before a Mirror', 'https://www.artic.edu/artworks/16539'])
A('AIC40599', 'Portrait of a Seated Woman', "A woman in a white cap, black gown and red sleeves sits in a wooden chair and regards the viewer calmly.\nAntonis Mor, court painter to Philip II of Spain, used this seated format for sitters outside the nobility. She probably belonged to Antwerp's merchant elite, and her husband's portrait survives separately.", [
    sp(0.56, 0.23, 0.07, 'Level gaze', 'Her direct, composed look makes her seem near and approachable.'),
    sp(0.23, 0.678, 0.08, 'Gold chain', 'Heavy links run through her fingers, a quiet sign of prosperity.'),
    sp(0.301, 0.543, 0.08, 'Red sleeve', 'The vivid cloth blazes out from the deep black dress.'),
], ['Art Institute of Chicago: Portrait of a Seated Woman', 'https://www.artic.edu/artworks/40599'])
A('AIC512', 'The Music Lesson', 'A woman in a fur-trimmed red jacket plays a long-necked lute while a man in a black hat beats time.\nGerard ter Borch made many such scenes of elegant company. The man is presumably her teacher, yet their similar ages and the bed behind them leave the relationship tantalisingly unclear.', [
    sp(0.633, 0.511, 0.08, 'Double-headed lute', 'Her fingers work an instrument with a second pegbox for the bass strings.'),
    sp(0.382, 0.371, 0.06, 'Marking time', 'His raised hand keeps the beat above the open music book.'),
    sp(0.145, 0.689, 0.07, 'Dozing dog', 'A spaniel curls up on the chair, untroubled by the playing.'),
], ['Art Institute of Chicago: The Music Lesson', 'https://www.artic.edu/artworks/512'])
A('AIC94840', 'Young Woman at an Open Half-Door', "A young woman rests her hands on a half-door and glances aside with the faintest curl at her lips.\nMade in Rembrandt's workshop in 1645, it is a character study using a doorway as a frame. Its flatness argues against the master's own hand, though he may have approved it for sale.", [
    sp(0.487, 0.292, 0.08, 'Sidelong look', 'Lowered eyes and an uncertain half smile make her mood hard to read.'),
    sp(0.487, 0.459, 0.06, 'Red beads', 'A string of coral-red beads brightens the dark brown costume.'),
    sp(0.625, 0.877, 0.07, 'Hand on door', 'Her fingers spread over the ledge as though she has just arrived.'),
], ['Art Institute of Chicago: Young Woman at an Open Half-Door', 'https://www.artic.edu/artworks/94840'])
A('AIC561', 'The Family Concert', 'Men and women sing and play around a table as dogs, a cat and a small boy join the commotion.\nJan Steen knew that music-making was a way of courting. The child copying the grown-ups saws at a cello with a tobacco pipe and snaps a string, a sly warning about unruly passion.', [
    sp(0.619, 0.558, 0.08, 'Boy with a cello', 'He uses a long pipe as a bow and breaks a string.'),
    sp(0.292, 0.463, 0.07, 'Lute player', 'A smartly dressed man leans back by the window and strums.'),
    sp(0.316, 0.834, 0.07, 'Playful dog', 'A spaniel noses about the tiled floor near a resting cat.'),
], ['Art Institute of Chicago: The Family Concert', 'https://www.artic.edu/artworks/561'])
A('AIC149778', 'Allegory of Peace and War', 'An armoured warrior with drawn sword is checked by a pale young woman who holds out an olive branch.\nPompeo Batoni painted this on his own initiative in 1776. Mars stands for War and his gentle companion for Peace, joining soft Rococo sensuality to the cooler clarity of the new classical taste.', [
    sp(0.202, 0.626, 0.07, 'Stayed sword', 'Her hand settles on the hilt to restrain the weapon.'),
    sp(0.375, 0.428, 0.07, 'Olive branch', 'The slender sprig held between them is the ancient sign of peace.'),
    sp(0.346, 0.167, 0.08, 'Crested helmet', 'A golden creature crouches atop the gleaming helmet of the war god.'),
], ['Art Institute of Chicago: Allegory of Peace and War', 'https://www.artic.edu/artworks/149778'])
A('AIC16151', 'Portrait of a Gentleman', 'A stern man in a black hood and fur-lined robe turns from beside a window onto the countryside.\nRidolfo Ghirlandaio, son of the Florentine painter Domenico, shows him in the kind of dress worn by prosperous merchants. The solid, pyramid-like pose and searching light reveal his study of Leonardo and Raphael.', [
    sp(0.487, 0.25, 0.08, 'Searching look', 'Sharp eyes and a tight mouth give the unknown sitter a wary intelligence.'),
    sp(0.243, 0.793, 0.07, 'Gesturing hand', 'His hand emerges over the ledge, bringing him into our space.'),
    sp(0.129, 0.209, 0.08, 'Window view', 'A thatched building and green hills sit in a bright small landscape.'),
], ['Art Institute of Chicago: Portrait of a Gentleman', 'https://www.artic.edu/artworks/16151'])
A('AIC105462', 'The Little Pond, Appledore', 'Wildflowers and grasses frame a blue pool among pale rocks, with a strip of sea beyond.\nChilde Hassam first visited Appledore, off the New England coast, in 1890, where the poet Celia Thaxter drew artists and writers. He brought to it the bright palette and broken touch learned in Europe.', [
    sp(0.376, 0.837, 0.09, 'White blossoms', 'Heads of flowers are dabbed thickly along the near bank.'),
    sp(0.183, 0.596, 0.11, 'Sunlit rocks', 'Smooth pale ledges shine between the water and the sky.'),
    sp(0.447, 0.709, 0.09, 'Still pond', 'Short strokes of blue and lilac carry reflections across the surface.'),
], ['Art Institute of Chicago: The Little Pond, Appledore', 'https://www.artic.edu/artworks/105462'])

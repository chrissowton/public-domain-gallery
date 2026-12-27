# Met batch 226: paintings from the Metropolitan Museum of Art (two hotspots each; thin sourcing).
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, title, about, spots, src=None):
    n = int(i[3:])
    N[i] = dict(about=about, spots=spots, src=[src or ['Metropolitan Museum of Art: ' + title, 'https://www.metmuseum.org/art/collection/search/%d' % n]])

A('MET12108', 'Henry G. Marquand',
  'An elderly man with white hair and moustache sits sideways on a gilt chair, one hand raised to his temple and the other resting on his knee, a folio or sheaf of papers tucked under his arm. The dark suit nearly melts into the dark room, so the pale face, collar and hands stand out.\nJohn Singer Sargent painted the portrait in 1897. Marquand was a New York banker and collector who served as president of the Metropolitan Museum, and gave it many works of art.',
  [sp(0.24, 0.52, 0.09, 'Papers under his arm', 'The pale sheaf tucked under his elbow is painted with a few quick strokes, and it is the brightest shape next to the dark coat.'),
   sp(0.8, 0.07, 0.06, 'Sargent\'s signature', 'The painter signed and dated the picture across the upper right in a loose, running script, high in the dark corner.')])

A('MET11258', 'Christmas-Time, The Blodgett Family',
  'A father stands at the left of a dark, richly panelled parlour while his children gather around a small table covered in red cloth, where presents have been set out. A fire glows in the grate and a Christmas tree is just visible at the far right.\nEastman Johnson painted this family scene in 1864, during the Civil War. The warm reds and browns and the soft light from the window give the room an intimate, private feeling.',
  [sp(0.13, 0.75, 0.07, 'The fire', 'The glow of the coals in the low grate is the warmest light in the room, and it throws a faint reflection on the carpet.'),
   sp(0.92, 0.45, 0.06, 'The Christmas tree', 'At the far right edge a tree with small decorations is only partly in the frame, a clue to the season named in the title.')])

A('MET11263', 'The Hatch Family',
  'Three generations of one family are spread across a large Victorian drawing room hung with deep red curtains. Grandparents sit near the centre, a baby in a long white gown lies in a girl\'s lap, and children play on the patterned carpet in the foreground.\nEastman Johnson painted it in 1870 to 1871 as a group portrait for the family\'s New York home. The picture carries as much interest in the furnishings and the room as in the sitters.',
  [sp(0.1, 0.33, 0.08, 'Painting on the wall', 'A large gilt-framed picture hangs at the left, a reminder that the family\'s taste for art is part of the portrait.'),
   sp(0.6, 0.85, 0.06, 'Toy on the carpet', 'A toy lies on the floor at the centre foreground, and it shows that the children have been playing before they were gathered for the portrait.')])

A('MET11268', 'Feeding the Turkey',
  'A young woman in a grey striped skirt and a white blouse with a black bow holds a bowl high above her head to tempt a large dark turkey, which stretches its red neck toward it. Behind her is a whitewashed wall and a small fence at the edge of a grassy yard.\nEastman Johnson made this pastel in the early 1870s, working on paper and using the soft, chalky colour to describe the white wall and the shine of the bird\'s feathers.',
  [sp(0.55, 0.14, 0.07, 'The raised bowl', 'The bowl is held out of reach, which is the moment that gives the picture its small story and its upward movement.'),
   sp(0.69, 0.5, 0.08, 'Turkey\'s head', 'The bird\'s bare red head and neck are the one strong red in an otherwise grey and white picture.')])

A('MET12543', 'My Bunkie',
  'Three cavalry troopers gallop across dry, yellow ground in a cloud of dust, and the horseman in front has swept a fallen comrade up across his saddle. A third rider close behind holds a rifle ready as they flee.\nCharles Schreyvogel finished the picture in 1899. The title comes from soldiers\' slang for a bunkmate, and he worked from posed models in his studio to catch the horses\' legs in mid-air.',
  [sp(0.89, 0.25, 0.07, 'Covering rifle', 'The last rider carries his carbine at the ready, so the group is shown fleeing and protecting the rescue at once.'),
   sp(0.5, 0.78, 0.1, 'Trail of dust', 'A thick cloud of dust and the long dark shadows under the horses show how hard and fast the group is riding in the midday sun.')])

A('MET752047', 'A Reconnaissance',
  'In a cold blue-green night, a scout in a dark coat stands holding the reins of two horses in the snow, while two more men crouch near the top of the ridge. Dark pines run along the hill and a few stars show in the sky.\nFrederic Remington painted it in 1902, in the group of night scenes he made in his last years. He used moonlit blues and greens, which was a new direction after his well-known sunlit pictures of the West.',
  [sp(0.7, 0.2, 0.07, 'Men on the ridge', 'Two small figures near the dark pines are looking out over the slope, and they show what the reconnaissance in the title is for.'),
   sp(0.31, 0.78, 0.07, 'Lone sagebrush', 'A single dark sprig of brush breaks the empty snowfield, and its tiny shadow shows that the pale ground is lit by the moon.')])

A('MET13356', 'Tennessee',
  'A broad valley opens beneath a stormy sky, with a pale river bending toward blue hills and a tall pine standing on the rocks at the left. Rain falls over the far horizon while a break in the clouds lights the water.\nAlexander Wyant painted this in 1866. He was a follower of the Hudson River landscape painters, and it shows in the sweeping view and the careful rendering of rocks and rapids.',
  [sp(0.56, 0.83, 0.09, 'Rapids', 'White water spills over the rocks in the right foreground, and the light dabs of paint show how fast the stream is running.'),
   sp(0.06, 0.22, 0.07, 'Rain squall', 'A grey curtain of rain falls over the far left, which keeps the stormy mood going even where the foreground is bright.')])

A('MET12696', 'Mrs. John Biddle (Eliza Falconer Bradish)',
  'A young woman with dark curls looks off to the side, wearing a coral-red satin dress with a thick white fur wrap around her arms. A gold band marks the high waist, and the background is a soft, warm brown.\nThomas Sully painted the portrait in 1818. By then he was one of the most sought-after portraitists in Philadelphia, and his relaxed handling of satin and fur is typical of his work.',
  [sp(0.1, 0.68, 0.1, 'The fur wrap', 'The thick fur is painted in soft, feathery strokes of white and cream, which contrast with the smooth red satin.'),
   sp(0.58, 0.75, 0.07, 'Gold waist band', 'The gold ribbon pulled tight under the bodice follows the high waistline fashionable around 1818.')])

A('MET14419', 'Esther Boardman',
  'A woman in a green silk dress and a tall hat with white and black plumes sits outdoors on the grass holding an open book. A wooded hillside rises behind her, and farm buildings can be seen far away at the left.\nRalph Earl painted her in 1789, and he made the companion portrait of her husband. Earl was a Connecticut painter, who often placed his sitters in front of views of the land around their homes.',
  [sp(0.2, 0.76, 0.08, 'The open book', 'The pages are painted as loose, curling sheets in her hand, a sign that she has been reading and has paused.'),
   sp(0.08, 0.37, 0.07, 'Distant farm', 'At the far left a house and fields lie in the pale distance under a pink-tinted sky.')])

A('MET826444', 'A Street Scene in Seville',
  'Three children in bright, old-fashioned costumes stand in a sunlit street against a green stucco wall, one playing a small pipe while a girl in a white skirt trimmed with red adjusts her hair and a second child holds a hoop. A palm tree and an arcaded building show over the wall.\nThomas Eakins painted this in 1870 while he was studying and travelling in Europe. It is a small, early picture, with strong light and shadow and a looser touch than his later work.',
  [sp(0.88, 0.45, 0.09, 'Scrawls on the wall', 'Faint drawings and writing are scratched into the plaster behind the children, the sort of graffiti a real street wall collects.'),
   sp(0.86, 0.07, 0.07, 'Palm and arcade', 'The palm tree and yellow arches over the wall help place the scene in southern Spain.')])

A('MET13053', 'Portrait of the Artist',
  'A young man with tousled reddish-brown hair looks straight at the viewer, wearing a loose brown coat and a large white cravat knotted at the neck. A checked waistcoat shows under the coat, and the background is a smoky olive-grey.\nJohn Vanderlyn painted this self-portrait around 1800, shortly after he had studied in Paris. The plain background and loose, soft handling are typical of portraits from the years around 1800.',
  [sp(0.5, 0.53, 0.08, 'The white cravat', 'The cravat is painted with thin, cool white strokes and a bright highlight, and it makes a light frame around the face.'),
   sp(0.42, 0.62, 0.06, 'Checked waistcoat', 'A narrow band of green and yellow check peeks out between cravat and coat, the only patterned cloth in the picture.')])

A('MET13344', 'A Bit of War History: The Veteran',
  'A wounded soldier in a grey cape and worn trousers stands on crutches at the door of an army office, raising one hand in a salute. A rifle leans on the wall and bits of discarded kit lie on the floor beside him.\nThomas Waterman Wood painted three pictures under the title A Bit of War History, the Contraband, the Recruit and the Veteran, in 1865 and 1866. The set follows a Black soldier from enlistment to the end of his service.',
  [sp(0.9, 0.22, 0.07, 'Posted notices', 'Printed notices on the wall at the right announce a recruiting office, so the setting is the same kind of place where the soldier first enlisted.'),
   sp(0.88, 0.7, 0.07, 'Rifle and kit', 'The rifle and bundle propped at the right show the equipment he has set down at the end of his service.')])

A('MET435965', 'Bacchante in a Landscape',
  'A nude woman reclines on a leopard skin spread across the grass, one arm behind her head, with a dark, wooded landscape around her and a pale lake in the distance. At the upper right a few tiny figures stand among the trees.\nCamille Corot painted it around 1865 to 1870. A bacchante is a follower of Bacchus, the god of wine, and the spotted skin is one of the attributes of that group.',
  [sp(0.87, 0.82, 0.09, 'Spotted skin', 'A leopard or panther skin was a traditional mark of the followers of Bacchus, and here it has been laid down as a bed.'),
   sp(0.7, 0.2, 0.08, 'Tiny figures', 'Far off among the bushes a few small figures are painted in quick dabs, which gives a sense of scale to the wide landscape.')])

A('MET437183', 'Madame Bergeret de Frouville as Diana',
  'A young woman in white silk and a leopard-skin wrap sits in a landscape holding a golden bow, while a rose-coloured cloak spills over her lap and a quiver of arrows lies at her side. One hand points ahead as if toward the hunt.\nJean-Marc Nattier painted it in 1756. In the mid-1700s French society portraits often cast women as ancient goddesses, and Diana, the huntress, is one of the commonest roles.',
  [sp(0.64, 0.45, 0.08, 'Leopard fur', 'The spotted fur on her shoulder is a costume prop that signals the goddess of the hunt.'),
   sp(0.07, 0.73, 0.07, 'Quiver of arrows', 'The feathered arrows rest at her side, a second hunting attribute that makes the role clear without any caption.')])

A('MET925168', 'The Toilette',
  'In a pale, high-ceilinged room, a lady in a yellow gown sits at a dressing table while a man in a white costume and a small girl look on, and two women whisper at the left. A tall clock, a folding screen and a tilted mirror fill the walls, and a little white dog trots across the carpet.\nLuis Paret y Alcázar painted this small panel in 1772. He was a Spanish painter whose delicate, light-filled scenes were influenced by French Rococo taste.',
  [sp(0.42, 0.23, 0.07, 'Longcase clock', 'The tall gilded clock with its pale face stands in the centre of the room and shows the care taken with furnishings.'),
   sp(0.82, 0.22, 0.08, 'Tilting mirror', 'The mirror on the dressing table is tipped toward the viewer, and its surface catches a faint reflection of the room.')])

A('MET438726', 'The Servant Justified',
  'In a garden with a stone urn and a carved bust, a young woman has fallen on the grass while a man in a rust-red coat leans over her. Her yellow skirt spreads over the ground, and a woman at an upper window watches the scene.\nNicolas Lancret painted this around 1740, on a small sheet of copper. The title matches a verse tale by La Fontaine, and Lancret often drew on such stories for his light, theatrical garden scenes.',
  [sp(0.94, 0.12, 0.06, 'Watcher at the window', 'A woman looks out from a window in the building at the upper right, so the scene has an onlooker.'),
   sp(0.66, 0.14, 0.09, 'Stone urn', 'A large carved urn stands on a pedestal at the back of the garden, one of the architectural ornaments in the scene.')])

A('MET906167', 'Portrait of a Mughal Woman',
  'A woman in a sheer white veil and gold-edged shawl reclines on red cushions, her head covered and her legs crossed in green patterned trousers. She wears layers of gold necklaces, ear ornaments, a jewelled forehead pendant and bangles.\nFrancesco Renaldi, a British painter, worked in India in the late 1780s, and this portrait is dated 1787. The detailed jewellery and the fine cloth are painted with a lot of care.',
  [sp(0.5, 0.51, 0.1, 'Gold necklaces', 'Several strings of gold beads and pendants hang one over another, and each is painted with its own highlights.'),
   sp(0.16, 0.57, 0.06, 'Gold arm ornaments', 'The wide gold bands on her arm and wrist are rendered as solid metal against the pale sleeve.')])

A('MET441373', 'Girl in a Courtyard, Algiers',
  'A young woman in a sheer embroidered blouse and orange-red trousers stands against a column with her hands behind her head, in a courtyard with carved plaster walls and a small fountain. Pigeons peck at the floor in front of her, and a large brass dish stands against the wall at the left.\nPhilippe Pavy painted it in 1886 on a wooden panel. French painters in the later 1800s often travelled to Algeria and filled their pictures of courtyards with decorative detail.',
  [sp(0.37, 0.86, 0.09, 'Pigeons', 'A small flock of pigeons is shown in several poses, painted with very fine feather detail on the paving.'),
   sp(0.8, 0.2, 0.08, 'Tiled niche', 'The coloured tile panel and carved niche at the upper right show the style of the courtyard\'s decoration.')])

A('MET441353', 'Three Figures in an Interior',
  'A crowned man in a dark robe embroidered with gold lies back on a low couch, flanked by two women, one turned away in shadow and one hiding her face. A brass ewer stands on an inlaid table and hanging carpets glow red and dark blue in the gloom.\nBenjamin-Constant painted this in 1876. He was a French painter known for scenes set in an imagined Near East, and he used the pattern and shine of fabrics and metal to build the mood.',
  [sp(0.88, 0.54, 0.07, 'Brass ewer', 'The tall brass vessel on the inlaid table catches the only bright reflections in the right half of the picture.'),
   sp(0.1, 0.1, 0.1, 'Hanging carpets', 'The patterned textiles on the wall are painted in glowing reds and blues and set the colour scheme of the room.')])

A('MET678013', 'Tiger in Repose',
  'A tiger lies stretched out on rocky ground with its head resting on one paw, its stripes painted in rich orange-brown over a muted, earthy landscape. The rocks behind rise in dark, swirling masses.\nAntoine-Louis Barye was best known as a sculptor of animals. He studied the wild animals at the Paris zoo, and he painted this canvas in the 1850s or 1860s with a rough, free touch that is close to his sketches.',
  [sp(0.68, 0.62, 0.07, 'The tiger\'s gaze', 'The alert eyes and heavy brow are the most carefully finished part of the picture, and the rest is loosely brushed.'),
   sp(0.5, 0.2, 0.1, 'Swirling rock', 'The ground behind the tiger is brushed in thick, loose, dark strokes, so the setting is felt more than described.')])

A('MET436833', 'Red Sunset',
  'A huge, flat-bottomed dark cloud floats over a glowing orange sky as the red sun sinks toward a still river or plain. The flat land below is almost black, with a few small huts at the shoreline and a broken line of light reflected on the water.\nArkhyp Kuindzhi painted it in the early 1900s, near the end of his career. He built the picture from a few strong colour shapes and became famous for the almost theatrical glow of his sunsets.',
  [sp(0.49, 0.7, 0.08, 'Reflected light', 'The sun and its narrow streak on the water are the only bright points, and the paint is kept thin and glowing.'),
   sp(0.23, 0.79, 0.06, 'Huts on the horizon', 'Tiny dark shapes on the far shore are probably buildings or haystacks, and they give scale to the huge sky.')])

A('MET834308', 'Roman Charity',
  'An old, bearded prisoner kneels with his hands chained behind him while a young woman bares her breast to feed him, and her gaze turns away toward the dark doorway. A heavy red cloth wraps his hips.\nHendrick ter Brugghen painted it in 1622. The story comes from ancient Rome, in which a daughter secretly nurses her father after he has been condemned to starve in prison, and the strong light and dark are the Utrecht painters\' version of Caravaggio\'s style.',
  [sp(0.86, 0.74, 0.07, 'Chained wrists', 'The chain on the old man\'s wrists is an essential part of the story, because it shows he is a prisoner.'),
   sp(0.72, 0.88, 0.1, 'Red cloth', 'The deep red drapery is the boldest colour in the dark picture and draws the eye to the lower right.')])

A('MET459094', 'Valley with Fir (Shade on the Mountain)',
  'A tall fir with a red-violet trunk rises beside a hillside made of small, separate dabs of orange, yellow, blue and pink. A deep blue shadow spreads across the meadow, and a very small figure stands at the right.\nHenri-Edmond Cross painted this in 1909, in the Neo-Impressionist way, using tiny strokes of pure colour set side by side. He lived in the south of France, and the intense colour in the picture reflects its strong light.',
  [sp(0.28, 0.44, 0.08, 'Violet trunk', 'The trunk of the fir is built from red, violet and blue touches and is not painted brown, which shows how the artist treated colour freely.'),
   sp(0.8, 0.8, 0.05, 'Lone figure', 'A very small figure stands among the flowers at the right, which gives the hillside its scale.')])

A('MET459098', 'View of Saint-Valéry-sur-Somme',
  'A town of steep orange roofs, a pale church and a tall chimney sits on a hill above a garden that runs in terraces toward the front. The whole view is painted in a soft haze of pinks, greys and greens, with a pale sky above.\nEdgar Degas painted it in 1896 to 1898 from a point above the town on the Normandy coast. It is unusual among his works for being a pure landscape, and its rich colour is built up in thin layers.',
  [sp(0.56, 0.24, 0.07, 'The church', 'The steep-roofed church is the pale shape at the centre, standing out against the warm clutter of roofs around it.'),
   sp(0.08, 0.86, 0.08, 'Garden fence', 'A rough wooden fence in the lower left corner marks the near edge of the garden and is drawn with quick vertical lines.')])

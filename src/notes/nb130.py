# Batch 130: paintings from the Mauritshuis.
M = 'https://www.mauritshuis.nl/en/our-collection/artworks/'
def sp(x, y, r, t, d): return dict(x=x, y=y, r=r, t=t, d=d)
N = {}
def A(i, slug, title, about, spots):
    N[i] = dict(about=about, spots=spots, src=[['Mauritshuis: ' + title, M + slug]])

A('Q17189254', '860-brothel-scene', 'Brothel Scene', "A soldier in a breastplate holds out his glass while a young woman in a white kerchief refills it and draws him closer.\nFrans van Mieris the Elder painted this around 1658 to 1659. It is one of the highlights of his work, showing the minute technique of the Leiden fine painters in the woman's clothing and the man's armour.", [
    sp(0.24, 0.53, 0.09, 'Exchanged glances', 'Their looks and the neckline of her dress make it clear what kind of house this is.'),
    sp(0.8, 0.74, 0.08, 'The dogs', 'Mating dogs in the background leave no doubt about the meaning of the encounter in front.'),
])
A('Q17275794', '108-man-and-woman-with-two-dogs-known-as-teasing-the-pet', 'Teasing the Pet', 'A young woman in a fur-trimmed jacket sits with a small dog on her lap while a smiling man leans in to tug at its ear and she pushes him away.\nFrans van Mieris the Elder painted this in 1660. As one of the Leiden fine painters, he brushed so smoothly that single strokes can hardly be found.', [
    sp(0.55, 0.68, 0.09, 'The teased dog', 'The playful tussle over the pet is a flirtation as much as a game.'),
    sp(0.37, 0.34, 0.1, 'The painter and his wife', 'The grinning man is thought to be Van Mieris himself, and the woman his wife, Cunera van der Cock.'),
])
A('Q17276106', '835-figures-in-a-courtyard', 'Figures in a Courtyard', 'In a brick-paved yard two men sit at a small table, a woman stands drinking from a tall glass and a little girl approaches from the side, under a wide grey sky.\nPieter de Hooch painted this around 1658 to 1660. He was born in Rotterdam and is admired for calm courtyards and interiors in which brickwork, light and space are observed with great care.', [
    sp(0.46, 0.54, 0.09, 'A tall glass', 'The woman raises her glass while one companion smokes a long clay pipe. It is an ordinary, unhurried moment.'),
    sp(0.1, 0.48, 0.08, 'A tower beyond', 'The church tower above the fence places the private yard within a town.'),
])
A('Q28113680', '1213-vase-of-flowers-in-a-stone-niche', 'Vase of Flowers in a Stone Niche', 'A crowded bouquet of tulips, roses and irises stands in a glass within an arched stone niche, much of it sunk in shadow.\nRoelant Savery painted this in 1615. The niche seems to push forward, the glass teeters on its edge and the signature looks cut into the stone, so that the eye is nearly fooled.', [
    sp(0.63, 0.84, 0.08, 'Creeping things', 'A large beetle and other small creatures move about the ledge, a hint of danger lurking even among lovely flowers.'),
    sp(0.43, 0.54, 0.11, 'Thorns in the middle', 'Sharp thorns run up the centre of the bunch, adding to the uneasy, ominous mood of the picture.'),
])
A('Q17275997', '598-the-laughing-man', 'The Laughing Man', 'A man with curly hair and a moustache laughs heartily, showing crooked teeth, his eyebrows raised and a metal collar at his throat.\nRembrandt painted this tiny study around 1629 to 1630, while still living in Leiden. It is a tronie, a study of a face and character rather than a portrait of a named person.', [
    sp(0.57, 0.54, 0.1, 'A broad grin', 'The loose, lively brushwork catches a passing expression and looks ahead to the style for which Rembrandt later became famous.'),
    sp(0.42, 0.82, 0.1, 'Gold beneath', 'The support is a copper plate covered in gold leaf. Rembrandt scratched into the wet paint in places so that it shows through.'),
])
A('Q17275984', '565-tronie-of-an-old-man', 'Tronie of an Old Man', 'An elderly man in a black cap and a fur-lined coat looks out with a sharp, weary gaze against a warm brown ground.\nThis study of a face was made around 1630 to 1631 and is ascribed to Rembrandt, though the attribution is uncertain. Such tronies explored character and age rather than recording a particular sitter.', [
    sp(0.51, 0.33, 0.11, 'The face', 'Light picks out the furrowed skin and watchful eyes, which are the real subject of the study.'),
    sp(0.46, 0.68, 0.1, "Not the painter's father", "It was bought in the late nineteenth century as a likeness of Rembrandt's father, an identification that is now doubted."),
])
A('Q17276233', '1047-simeon-s-song-of-praise', "Simeon's Song of Praise", "An old man with a shawl over his head lifts his eyes as he cradles a sleeping baby, while the child's mother joins her hands beside them.\nArent de Gelder of Dordrecht painted this around 1700. He was Rembrandt's last pupil and kept to broad brushwork, dark tones and strong light long after smoother painting had come into fashion.", [
    sp(0.32, 0.34, 0.11, 'Recognition', 'Simeon has been waiting to see the Messiah. His upturned face shows the moment he knows that he holds him.'),
    sp(0.6, 0.71, 0.1, 'A shining child', 'The infant seems to be the source of the light that falls on those around him.'),
])
A('Q17275824', '145-simeon-s-song-of-praise', "Simeon's Song of Praise", 'In a vast, dim Gothic church a small group kneels in a pool of light, where an old man holds a baby and a tall figure raises a hand over them.\nRembrandt painted this in 1631, the year he left Leiden for Amsterdam. Mary and Joseph have brought their son to the Temple, and Simeon breaks into a song of praise.', [
    sp(0.57, 0.73, 0.09, 'A shaft of light', 'The brightness falls on Simeon and seems to come from the child himself.'),
    sp(0.56, 0.22, 0.12, 'Towering space', 'The soaring architecture makes the people look very small, and the contrast of light and dark heightens the drama.'),
])
A('Q17275785', '90-portrait-of-jacob-trip-c-1576-1661', 'Portrait of Jacob Trip', 'An old man with a white beard and black skullcap sits in a fur-trimmed robe before a red curtain, his hands resting on the chair and in his lap.\nNicolaes Maes, a former pupil of Rembrandt, painted this in 1665. Trip lived in Dordrecht and had made a fortune in the international arms trade, founding a great merchant family.', [
    sp(0.46, 0.25, 0.1, 'Age and authority', 'He is shown at eighty-four, yet still projects great power. Rembrandt also painted Trip and his wife.'),
    sp(0.5, 0.67, 0.1, 'Strong hands', 'The relaxed hands on a handsome chair suggest a patriarch entirely at ease with his position.'),
])
A('Q17275802', '117-portrait-of-steven-van-herwijck-c-1530-1565-67', 'Portrait of Steven van Herwijck', 'A bearded man in black with red sleeves looks out, one hand at his hip and the other open towards pieces of metalwork on the table.\nAnthonis Mor painted him in 1564. Van Herwijck was a medal maker and goldsmith from Utrecht who later worked in Antwerp, and Mor, who knew both cities, was famed for lifelike portraits.', [
    sp(0.91, 0.79, 0.07, 'His trade', 'He gestures to gold pieces on the table, showing the viewer what he does for a living.'),
    sp(0.4, 0.27, 0.1, 'Lifelike presence', "Mor often showed sitters turned at an angle and painted them so closely that they seem to meet the viewer's eye."),
])
A('Q17275790', '104-double-portrait-of-frederik-hendrik-1584-1647-and-amalia-of-solms-braunfels-1602-1675', 'Frederik Hendrik and Amalia of Solms-Braunfels', "The Dutch stadholder stands in gleaming armour beside his wife in a dark gown with lace and pearls, both life-size beneath heavy curtains.\nGerrit van Honthorst, their court painter, made this state portrait around 1637 to 1638 to mark the recapture of Breda. It is his copy of a lost original, painted for the stadholder's secretary, Constantijn Huygens.", [
    sp(0.29, 0.4, 0.11, 'The commander', 'Armour presents Frederik Hendrik as a victorious soldier at the height of his success.'),
    sp(0.85, 0.55, 0.08, 'Tents of a siege', 'Beyond the curtain a military camp can be made out, recalling the campaign that the portrait celebrates.'),
])
A('Q17275792', '107-portrait-of-florentius-schuyl-1619-1669', 'Portrait of Florentius Schuyl', 'A man in dark dress leans at ease on a stone ledge beside a potted plant, with an evening landscape behind him.\nFrans van Mieris the Elder painted this small portrait on copper in 1666. Schuyl, then forty-seven, had just become chancellor of Leiden University. The smooth metal suited the painter, whose work shows not a single loose brushstroke.', [
    sp(0.1, 0.59, 0.09, "A botanist's plant", "The terracotta pot holds a verbascum, or mullein, pointing to Schuyl's study of plants."),
    sp(0.48, 0.32, 0.11, 'Self-assured', 'Leaning back and looking straight out, he carries himself with the confidence of a man newly raised to high office.'),
])

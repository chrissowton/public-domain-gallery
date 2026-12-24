#!/usr/bin/env python3
"""Build app/sensitive.json: ids of works hidden when a visitor turns Safe search on.

Rule (reads only data already in app/library.json, so it is repeatable and reviewable):
  1. genre list `g` contains "nude" (Wikidata genre)                       -> hide
  2. depicts list `dp` has an explicit term (naked, nude, toplessness,
     "breast", genitals, erotic, odalisque ...)                            -> hide
  3. `dp` has plain "nudity" and the work is not a Madonna / Christ Child
     picture (an unclothed infant is not what people mean by nude art)      -> hide
Breastfeeding / breast milk alone never counts. KEEP lists correct known false
positives; ADD lists works the data misses. Edit them and re-run:
    python3 scripts/build_sensitive.py
"""
import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
lib = json.loads((root / "app/library.json").read_text())["paintings"]
STRONG = re.compile(r"naked|nude|topless|^breast$|genital|erotic|shunga|odalisque|male nudity|public nudity|female nudity", re.I)
FEED = re.compile(r"breast ?(milk|feed)", re.I)
CHILD = re.compile(r"Christ Child|Madonna|infant|Jesus|\bchild\b", re.I)
KEEP = set()   # ids to never hide (false positives); filled below by title match
ADD = {"Q28004357", "Q6782867", "Q19895125", "Q19960344", "Q1211651", "Q20178241", "Q19857397", "Q291189", "Q767421", "Q4656096", "Q18162195", "Q7199551", "Q7885787", "Q3335976", "Q19521336", "Q17319663", "Q3612410", "Q12878468", "Q21886069", "Q19915289", "Q3205326", "Q7733769", "Q88588043", "Q1131019", "Q4289290", "Q3731227", "Q3225258", "Q2811576", "Q4659044", "Q3227448", "Q3226403", "Q2533791", "Q29857714", "LCP15", "Q17494334", "Q22075589", "Q124645628", "Q17495555", "Q26831241", "Q1122537", "WCP02", "WCP09", "Q18761428", "Q3204226", "Q3473161", "Q21566410", "Q14914880", "Q50752920", "Q17174298", "Q19006513", "Q5811810", "Q55085146", "Q28092758", "Q16913570", "Q85860172", "Q85860175", "Q3203105", "Q9395635", "Q28004411", "Q114918960", "Q121462928", "Q116246036", "Q17315710", "Q27968048", "Q86674529", "Q19960417", "Q12163386"}   # Fuseli, Thor Battering the Midgard Serpent: frontal adult male nude, no depicts data; Q6782867 Gast, American Progress: bare-breasted adult figure, no depicts data; Q19895125 Cabanel, Phaedra: adult partly nude under a sheer sheet; Q19960344 Hayez, Meditation: adult with one breast bare; Q1211651 Rembrandt, Blinding of Samson: violence, a dagger driven into an eye; Q20178241 Goya, Bullfight: wounded horse; Q19857397 Veronese, Allegory of Wisdom and Strength: nude putto and bare breast; Q291189 Lippi, Adoration in the Forest: nearly naked Christ Child; Q767421 Martí Alsina, Great Day of Girona: dead and wounded; Q4656096 Holman Hunt, Converted British Family: partly clothed boys, persecution; Q18162195 Landseer, Titania and Bottom: nude fairies; Q7199551 Blake, Pity: nude newborn; Q7885787 Botticelli, Body of Holofernes: bloodied headless nude; Q3335976 Gros, Eylau: dead and wounded; Q19521336 Girodet, Deluge: nudity; Q17319663 de Baen, Corpses of the De Witt Brothers: mutilated naked bodies; Q3612410 Titian, Allegory of Marriage: dress open at the breast; Q12878468 Cormon, Cain: nudity and raw meat; Q21886069 Trumbull, Death of General Mercer: battle violence; Q19915289 Gisbert, Execution of Torrijos: execution; Q3205326 Dore, The Enigma: corpses on a battlefield; Q7733769 Turner, Fifth Plague of Egypt: dead man and horses; Q88588043 Delacroix, Execution of Doge Faliero: beheaded body; Q1131019 Botticelli, Nastagio degli Onesti: naked woman hunted by dogs; Q4289290 Cranach, Melancholia: naked infants and witches; Q3731227 Pollaiuolo, Hercules and Antaeus: male nudes; Q3225258 Mantegna, Parnassus: nude Venus; Q2811576 Eakins, Agnew Clinic: surgery on partly nude patient; Q4659044 Goya, Procession of Flagellants: bleeding backs; Q3227448 Manet, Le Suicide: shot man with blood; Q3226403 Guerin, Return of Marcus Sextus: dead woman with a bare breast; Q2533791 David, Lictors Bring to Brutus the Bodies of His Sons: dead bodies; Q29857714 Delacroix, Murder of the Bishop of Liege: murder scene; LCP15 O'Sullivan, A Harvest of Death: photograph of dead soldiers; Q22075589 Honthorst, Smiling Girl a Courtesan: sexual theme, obscene image; Q124645628 Cabanel, Thamar: partial nudity, aftermath of rape; Q17495555 Ribot, Saint Sebastian: wounded near-naked martyr; Q26831241 Titian, Salome: severed head on a dish; Q1122537 Caravaggio, Jupiter Neptune and Pluto: male nudes; Q18761428 Poussin Flora nudes; Q3204226 Poussin nude putti; Q3473161 David Sappho and Phaon nude Cupid; Q21566410 Guercino Samson and Delilah bare breasts; Q14914880 Poussin Parnassus nude nymph; Q50752920 Palma Vecchio Judith: severed head; Q17174298 Delaroche, Assassination of the Duke of Guise: bloodstained dead body; Q19006513 Vigée Le Brun, Peace Bringing Back Abundance: bare breast; Q5811810 Casas, Garrote vil: public execution; Q55085146 Melzi, Vertumnus and Pomona: bare breast; Q28092758 Trumbull, Capture of the Hessians at Trenton: dead and wounded on a battlefield; Q16913570 Rembrandt, Lucretia (1666): suicide, bloodstained shift; Q85860172 Tintoretto, Cain and Abel: murder, male nudes; Q85860175 Titian, Cain and Abel: murder, blood; Q3203105 Pietro da Cortona, Rape of the Sabines: abduction, bare breasts; Q9395635 Veronese, Cephalus and Procris: dying woman with a bare breast; Q28004411 Luini, Ham Mocking Noah: nearly naked drunk Noah; Q114918960 Vernet, Massacre of the Mamelukes: massacre; Q121462928 Vernet, Edith Recovering Harold's Body: half-naked bloodied corpses; Q116246036 Koninck, Feast of Bacchus: nearly naked reveller; Q17315710 Regnault, Origin of Sculpture: nude female statue; Q27968048 Guercino, Martyrdom of Saint Catherine: executioner about to behead a bound woman; Q86674529 Titian, Abraham and Isaac: knife raised over a child; Q19960417 Hayez, Destruction of the Temple of Jerusalem: massacre, dead and dying; Q12163386 Baudry, Charlotte Corday: stabbed body of Marat
KEEP_TITLES = {"The Death of Marat","La Grenouillère","Children's Games","A Sunday Afternoon on the Island of La Grande Jatte",
  "Bathers at Asnières","Girl Reading a Letter at an Open Window","Lady Writing a Letter with her Maid",
  "A Young Woman Standing at a Virginal","The Anatomy Lesson of Dr. Nicolaes Tulp","The Colossus","Bonaparte Visiting the Plague Victims at Jaffa"}
out = []
for r in lib:
    g, dp = r.get("g") or [], r.get("dp") or []
    hide = "nude" in g or "erotic art" in g or "shunga" in g
    if not hide: hide = any(STRONG.search(d) and not FEED.search(d) for d in dp)
    if not hide and "nudity" in dp: hide = not any(CHILD.search(d) for d in dp)
    if r["t"] in KEEP_TITLES and "nude" not in g: hide = False
    if hide: out.append(r["id"])
out = sorted(set(out) | ADD)
(root / "app/sensitive.json").write_text(json.dumps(out, separators=(",", ":")))
print(len(out), "of", len(lib), "works flagged")

# Room information boards: notes for review

The boards in `data/room_intros.json` are written only from the works in each room (their dates, media, collections, movements, subjects and the start of each work's note), never from the room name. The visible text contains no review flags. Anything that needs a decision is listed here instead.

## 1. Room names that do not fit what is in the room

These are the clearest cases; the board describes what is really hanging there.

| Room | What it actually holds |
|---|---|
| The Meridian Gallery, "Impressionist light" (0.5) | No Impressionists. History paintings of 1874 to 1888 from Brazil, Poland, Russia and the Philippines, plus a Leighton and a Rodin head |
| The Meridian Gallery, "Colour unleashed" (0.6) | National history paintings of 1891 to 1919 (Matejko, Krohg, Larsson, Roberts, Repin) and Sargent's Gassed |
| The Meridian Gallery, "Gold and devotion" (0.0) | Runs to about 1450 but includes a Song scroll of about 1085 and few gold-ground pictures |
| The Meridian Gallery, "Romantics and realists" (0.4) | Mostly large Napoleonic and history paintings |
| The Northgate Collection, "The Dutch and Spanish" (2.1) | Caravaggio, Rubens, El Greco, Hals, Rembrandt, Velázquez: only about half are Dutch or Spanish |
| The Dutch Golden Age Room, "Rooms and still life" (13.1) | Almost all Spanish and Italian (Velázquez, Zurbarán, Murillo, Gentileschi); one Dutch work |
| The Dutch Golden Age Room, "Dutch landscape" (13.2) | Two Dutch works (Potter, Cuyp); also Veronese, Reni, Claude, Rubens and Japanese screens |
| The Renaissance Hall, "Italy" (14.0) | Six of eleven are Netherlandish (Van Eyck, Van der Weyden, Van der Goes, Memling, Bosch) |
| The Romantic Age Gallery, "History and passion" (15.1) | Napoleonic, Neoclassical and Polish history paintings, not Romantic passion |
| The Botanical Cabinet, "Roses and lilies" (17.0) | One rose (Redouté), no lilies; tulips, sunflower, yucca, frangipani |
| The Harbour Gallery, "Harbours and ports" (19.1) | Two ports (Bellini's Alexandria, Gude); mostly Venetian altarpieces and Dutch militia portraits |
| The Winter Light Gallery, "Late autumn" (20.1) | Falling angels (Bruegel, Rubens), Ribera, Rousseau jungles; two real autumn scenes |
| The Winter Light Gallery, "Spring returns" (20.2) | Three spring subjects; also Repin's Barge Haulers and Nesterov's nuns |
| The Still Life Gallery, all three rooms (21.0 to 21.2) | No still lifes at all: picnics, interiors and portraits |
| The Paris Nights Gallery, both rooms (22.0, 22.1) | No cafés, streets or nights: Michelangelo, Bellini, Rembrandt, a Song scroll, Veronese, music scenes |
| The Country Life Gallery, "Villages and roads" (24.1) | Mostly Italian and Flemish altarpieces; one village scene (Fechin) |
| The Children's Gallery, "Children" (25.0) | The Christ Child in altarpieces and children in crowds; no pictures about childhood |
| The Children's Gallery, "Family and home" (25.1) | Royal families and institutional scenes, not home life |
| The Animal Gallery, "Dogs and cattle" (27.1) and "Birds and butterflies" (27.2) | Few dogs or cattle; no butterflies |
| The Eastern Horizons Gallery, "Orientalism and the East" (28.1) | Five Gérôme history paintings (Rome, Jerusalem, Paris) and only two Ottoman or Russian works on the East |
| The Landscape Gallery, "Mountains and skies" (29.0) and "Roads and villages" (29.2) | Mixed; only some are mountains or roads |
| East and West, "Japan: scrolls, screens and brush" (31.1) | Five of twelve are Chinese |
| East and West, "India: the Mughal and Deccan courts" (31.3) | Mostly Hindu devotional manuscript pages; one clear Mughal album leaf |
| East and West, "The West looks East" (31.7) | Delacroix, Monet, Manet, Whistler, Van Gogh: almost nothing about the East |
| The Human Comedy, "Love, family and home" (33.3), "Work, markets and streets" (33.4), "Animals, flowers and still life" (33.7) | Only one or two works match each title |

The Atlas Collection and Paint, Ink and Gold are named by period and by medium, and their rooms fit their names, apart from the two items under section 2.

## 2. Possible data errors

* Paint, Ink and Gold, "Watercolour, pastel and gouache" (32.4): Juan Gris's Bottle of Anís del Mono is recorded as oil paint and graphite, and Spartali Stillman's Love's Messenger as tempera and watercolour.
* Paint, Ink and Gold, "Ink and colour on silk" (32.6): most of the works are ink on paper (screens, handscrolls); only Castiglione's scroll is on silk.
* Paint, Ink and Gold, "Gum tempera, gold and colour on paper" (32.7): the five European works are gouache.
* East and West, "Persia and the Islamic world" (31.5): the board says "about 1300 to 1600" from the earlier appraisal; the first folio's date was not in the digest.

## 3. Things worth knowing

* Every room in the grand and themed galleries carries one or two sculptures (Gothic to Roman, mostly from the Cleveland Museum of Art) that were added by the room builder. The boards mention them in a closing clause where it reads naturally.
* The viewer shows the board as a text panel on the right-hand wall as you enter, at about 1.1 by 1.3 metres, and shrinks the type to fit. Boards of 80 to 100 words fit at a comfortable size.
* If `galleries.py` is rerun and a room's works change, `python3 scripts/room_intros.py check` reports that board as stale, and the room shows no panel until it is rewritten.

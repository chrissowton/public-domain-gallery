# Gallery Maker: project guide

Read this first, then HANDOFF.md for the detailed per-artist recipe. If the two disagree, this file (updated 2026-12-11) is the more recent.

## What this is
Gallery Maker is a 3D gallery builder for public-domain art. Users pick paintings from a library, arrange them in rooms, walk through in 3D and share a link.
- Repo: `chrissowton/public-domain-gallery` (needs push access). Clone to `/home/claude/public-domain-gallery`; the helper scripts hard-code that path.
- Live site: https://chrissowton.github.io/public-domain-gallery/, deployed from `app/` by the "Publish site to GitHub Pages" workflow on every push to `main` (takes about 2-8 minutes; the sandbox cannot open the site, so check `gh run list`).
- There is also a Claude artifact (slug 87fad4f3-db09-46c6-a279-0c66998482b4). It is a frozen old snapshot. Do NOT update it. Work only on GitHub.

## Standing rules from the owner
- Work only on GitHub. One short status line per batch via SendUserMessage. No explanatory notes in chat. Keep going until told to stop.
- Quality over speed; keep cost low. Look at the images first, write once.
- Never `git add` `__pycache__` or `_site/`. Add specific files only (`src/notes/<batch>.py`, `app/notes.json`, plus whatever the step changed, e.g. `app/library.json`, `app/tags.json`, `app/galleries.json`).
- Commit messages end with `Co-Authored-By: Claude <noreply@anthropic.com>`. Push with `git -c push.negotiate=true push -q origin HEAD:main`.
- Paraphrase sources; at most one quote per source and under 15 words.
- Only public-domain art. HANDOFF.md says artist died before 1956 (Brâncuși, d. 1957, was skipped on that basis). README.md still says 1926, which is outdated.
- Sensitive subjects (nudes, minors, violence): write about composition, colour, setting and provenance only. Skip self-harm details and speculation about sitters.
- Do not invent facts. Hedge anything unverified.

## Current state (verified 2026-12-11)
- Library: 1250 paintings in `app/library.json`; every one has an entry in `app/notes.json` (1250 entries).
- By period label: Impressionist era and after 693, Modern art to 1930 202, Renaissance 75, Baroque and Golden Age 75, Botanical prints 57, Medieval and early Renaissance 55, Romantic era 55, Rococo and Enlightenment 30, Sculpture 8.
- Artists added most recently, with notes: Renoir, Cézanne, Pissarro, Sisley, Degas, Manet, Gauguin, Morisot, Caillebotte, Van Gogh, Franz Marc, Max Beckmann, Frederic Leighton (batches b15a-b26c).
- The site has three tabs: Visit galleries (30 galleries from `app/galleries.json`), Browse paintings (filters by movement, artist, keyword; timeline), Design a gallery.
- Member link names (makeyourown.gallery/your-name): built, see docs/share-names-setup.md. Not yet started unless asked: "My galleries" list, more sculpture, Ko-fi link, library label fixes listed in HANDOFF.md.

## Notes: the data and the hard limits
Each painting has `about` (intro text) and `spots` (hotspots) in `app/notes.json`. Sources live in `src/notes/<batch>.py` (a dict `N`: painting id -> `dict(src=[[title,url]], about=..., spots=[sp(x,y,r,title,description), ...])`). `python3 src/tools/merge.py <batch> ...` validates and merges into `app/notes.json`.

`merge.py` flags (prints `flag <id> <words> <paragraphs> [spot word counts]`) anything outside:
- `about`: 85-128 words and exactly 2 paragraphs (separated by a newline).
- 4-12 spots per painting.
- each spot description 18-48 words; shorter is allowed where there is little to say.
A clean merge prints only the total (currently 1250). Fix every flag before committing.

House style (from HANDOFF.md; targets, not enforced by the script):
- `about`: about 90-120 words in 2 paragraphs. Paragraph 1 says what the painting is (subject, genre, symbolism). Paragraph 2 gives its history (commission, scandal, theft, influence, rediscovery). Avoid "X painted this in YEAR" openings and museum/size/medium boilerplate.
- Hotspots: 4-7 per painting, 30-45 words each, aiming 28-38 from the start.
Actual library today: 4 spots on 136 paintings, 5 on 458, 6 on 551, 7 on 102, 8 on 3; spot descriptions run 24-46 words (mean about 31).

## Hotspots: what they must say (this matters)
A hotspot is a circle on the image (x, y = fractions of width and height; r = fraction of the larger side) with a title and a description.
- The description must tell the viewer something they cannot see by looking: history, technique, materials, symbolism, the sitter or story, a change the artist made, provenance, critical reception.
- Never describe where the spot is ("in the upper left", "at the right edge") and never pad to reach a length (the minimum is 18 words, and shorter is allowed). Add a real fact instead. (In an earlier pass, batches b18b onward were padded with stock sentences such as "It sits in the upper left of the picture." The owner objected: location information is not interesting. All of it has been rewritten.)
- The title and the text must agree. If the text is about something other than the title (for example provenance), retitle it (`retitle.py`).
- Prefer a spot anchored on the thing it talks about. Some rewritten spots now carry provenance or date facts under titles like "Provenance" or "Restoration" while the circle still sits where the earlier, purely visual spot was. Their markers are therefore not meaningful positions. Moving those circles or merging them into one is an open improvement.
- Facts come from `data/wiki/<id>.txt` (Wikipedia text, first line = title), museum catalogues and what you can verify. The rewrite pass used the wiki text, the existing `about` and general knowledge and did not independently fact-check every sentence. A fact-check pass with `src/tools/g.py` (`g(id, *regex)`, run from `src/tools`) is still worthwhile.

## Tools (all in `src/tools/`, all use absolute paths under /home/claude/public-domain-gallery)
- `merge.py`: validate + merge batches (above).
- `note_hdr.py`: copy to /tmp; defines `add(id, about, spots, src)` and `build('b27a')`, which writes `src/notes/b27a.py`. Each spot is `(x, y, r, title, desc)`.
- `sheet.py`: `sheet(ids, out)` makes a contact sheet with a tenths grid; `sheet(ids, out, {id: spots})` draws numbered red circles for overlay checks.
- `art.py`, `g.py`, `ext.py`: read Wikipedia text and fact-check against it.
- `dump.py <batch> [wiki_chars] [id,id]`: prints about, spots and wiki text for review.
- `patch.py <batch> <patchfile>`: rewrite descriptions/titles or delete spots in an existing batch (see its docstring).
- `retitle.py <batch> <titlefile>`: change titles only.
- `titlecheck.py <batch> ...`: heuristic list of spots whose text may no longer match the title.

## Adding a new artist (summary; full recipe in HANDOFF.md under "Adding new paintings")
1. `data/more.request` = `names:<Artist>`; push. The "Build painting library" workflow writes `data/more_candidates.json` (overwritten every time).
2. Choose about 44 candidates (with a collection, not fragments, not already in `app/library.json`, artist died before 1956); write `data/more_selected.json` as `[{"id","image"}]`; push. The bot downloads `library/img` and `library/thumb`.
3. `data/wiki.request` = `{id: enwiki title}`; push; the bot writes `data/wiki/<id>.txt`. Ids with no wiki text need web search.
4. After each bot commit: `git stash -q; git pull -q --rebase; git stash pop -q`.
5. Per batch of about 11: view contact sheets, research, write the batch file with `note_hdr.py`.
6. `python3 scripts/add_more.py "<period label>" <ids of the batch>` BEFORE merging; then `python3 src/tools/merge.py <batch>` until clean.
7. View overlays, fix positions, then run `python3 scripts/tag.py` and `python3 scripts/galleries.py` (and `scripts/presets.py` if it still exists in the repo; the HANDOFF mentions it but it is not present in `scripts/` now).
8. `git add` the specific files, commit, push, check the Pages run.
Period labels: Medieval and early Renaissance, Renaissance, Baroque and Golden Age, Rococo and Enlightenment, Romantic era, Impressionist era and after, Modern art to 1930, Botanical prints, Sculpture.

## Known gaps and cautions
- HANDOFF.md's older sections ("Next jobs", "Remaining no-article ids", the 587-entry state line) are historical and no longer true; every painting now has notes.
- Batches b9a, b9b, b11n, b12g, b13b, b13c were checked for the stock filler and have none, but were not otherwise reviewed in the rewrite.
- After the rewrite no overlays were re-viewed; positions are unchanged from before.
- The title/text agreement was fixed with a heuristic plus manual retitling; a few mismatches may remain.

## Notes must not name their sources in the text (owner rule, 2026-12-11)
Never write "Wikipedia says ...", "The Uffizi notes ..." or similar in `about` or hotspot descriptions: state the fact directly. Sources belong in `src`. After merging a new batch, run `python3 src/tools/strip_sources.py` from the repo root: it removes any such attributions that slipped in and records which sources each note used (`sr` on spots, `ar` on the intro), which the page shows as "Notes 1, 2" beside each source.

## Claude must be invisible in user-facing text (owner rule, 2026-12-11)
Notes, intros, hotspots and any other text a visitor sees must never use the first person ("I", "my", "we" as author) or report on the research process ("I could not find...", "I was unable to confirm...", "not confirmed by my sources", "the sources I could open..."). Write in neutral third person and report only what is known. If a lookup failed, drop the sentence or state the uncertainty about the artwork itself ("The sitter is unidentified", "The date is uncertain"). Viewer-inclusive "us/we" about looking at the picture ("looks out at us") is fine. Check with `python3 src/tools/strip_sources.py --flag` (exit code 1 if anything is found) before every push; `fix_firstperson()` in the same file can drop most offending sentences automatically.

## Gallery styles and 3D rendering (2026-12-11)
The 3D walk-through lives in `app/index.html` (`STY`, `roomST`, `layoutRoom`, `engine()`). Nine building styles: ng (Classical / Victorian), louvre (Grand), frick (Heritage), modern (White cube), industrial, brutalist, contemporary, scandinavian, eclectic. Each style has `variants`, a list of per-room overrides (floor, wall, panelling, carpet, rug, frame) applied by room index, so rooms in one gallery differ. Variants must not change H, door, doorH or width. Textures are procedural canvases (with bump maps and clearcoat floors); `scripts/galleries.py` assigns styles to the 30 preset galleries.
Headless check: serve the repo with a local server, map the three.js r128 CDN URLs to `npm i three@0.128.0`, and drive Chrome with `puppeteer-core` (WebGL works with `--use-angle=swiftshader`).

## Visitors' own paintings

Visitors can add their own pictures (Browse, "Add my painting"). They are resized in the browser and kept only in that browser's IndexedDB: the site never uploads, publishes or commits them, so the public-domain-only rule for the library is unaffected. They carry a visible "Mine" badge, are excluded from shared gallery links (links cannot carry images) and travel only in the studio export file. Keep the on-screen rights note in the add form.

## Photographic textures (2026-12-11)
`app/textures/<Set>/` holds ambientCG CC0 sets (see CREDITS.txt). `PHOTO` in `index.html` maps style floor/wall kinds, carpets, benches and ceiling steel to sets; they load lazily per gallery and the procedural textures remain as the fallback if a file fails. Carpet012 was supplied but is not used.

## Models and environment maps (2026-12-11)
- `app/models/*.glb`: Poly Haven CC0 models converted from .blend with Blender (bpy): decimated above 16000 triangles, textures 512px JPEG. Loaded lazily by GLTFLoader (`swapModels`); the procedural bench, plants and lamps stay as fallback and are removed once the model loads. potted_plant_01 was left out (4 MB after conversion).
- `app/env/*.hdr`: reflection environment per style (`HDRS` map in index.html): entrance_hall for Classical, Grand, Heritage, Eclectic; art_studio for the rest. Falls back to the built-in room environment.
- Extra textures follow the same `PHOTO` table as above. Unused so far: Plaster004, Metal034, Metal048A, Carpet012.

## Painted walls and roped plinth (2026-12-11)
Classical, Grand, Heritage and Eclectic rooms use wall kind `paint` (`paintTex`, hex in the style/variant `paint` key): deep red, green, navy, ochre, plum, teal. Satin sheen, light brush variation, no wallpaper. `roped()` builds a plinth with an urn behind four brass rope stanchions (flag `rope:1`, rooms 9 m or deeper). Gilt frames were already moulded in code.

## Walk-through tools (2026-12-11)
In-gallery rearranging, rehanging and the new-tab button were removed; arranging stays in the editor. `Blueprint` (openBlueprint) opens a printable plan in a separate window. Music has an on/off button (bold while playing), a track menu and a volume slider; Language is an inline menu. `Labels` and `Notes` toggles hide wall labels and room boards (remembered in localStorage, `gm-labels` / `gm-notes`). Wall labels are 0.6 m wide with a brass edge. Room board click opens a card with facts and a list of the works.

## Walk-through round 3 (2026-12-13)
Hotspots, Look closer and double-click now walk to the painting and zoom in inside the gallery (`look()` in the engine); the tour glides for 2 s; height steps 0.1 m. Room-name and title signs pick a spot that never overlaps a painting (`placeSign`). Toggle buttons turn gold when on; the magnifier is on the picture card only and toggles. Favourite painting and gallery buttons (`gm-favs`, `gm-favgal`); the Visit page has a Favourites filter. The entrance shows only the title, a summary (`gal.about`, then `gal.blurb`, then generated) and Enter; the tools stay hidden until entering, which plays footsteps, a door squeak and the reveal in about 3 seconds.

Left panel order (2026-12-13): zoom and full screen, language, labels and notes, music and volume, details, favourite painting and gallery, room blueprint, leave gallery and next room. The compass is 108 px high to match the height control. Tour glides last 3 s. The door creak is a low, slow stick-slip sound with a 2-second fade into the gallery.

Walk-through round 5 (2026-12-13): the door sounds are gone (footsteps only). The picture card sits in a fixed top-right slot with an opaque background and scrolls if long. It has two button rows: Magnify and Next hotspot, then zoom out, zoom in, Reset and Full details. A hotspot's hover box is not shown while its card is open. Reset faces the picture square-on. The Notes toggle was removed; Details sits beside Labels.

Instant gallery (2026-12-13): the Visit page has a Surprise Me! button under the title and a "Create an instant gallery" section with Type, Movement, Artist, Collection, Keyword and Period lists (igBuild in index.html). Each list offers Surprise Me!, Any, then only values that still have works given the other choices, with counts. Lists left on Surprise Me! get a random value while at least 14 works remain. The result is up to 24 works in date order over 1 to 3 rooms, opened in the walk-through or the designer.

## Accounts (branch `accounts`, 2026-12-14, not deployed)
Optional Supabase accounts (Google and email magic link) that sync favourites, favourite galleries, the visitor's own galleries (3 on the free plan) and studio notes. Inert until `app/account-config.js` is filled in. Files: `app/account.js` (sign-in UI and sync), `app/account-sync.js` (merge rules), `supabase/schema.sql`, `app/privacy.html` (draft), `docs/accounts-setup.md` (steps for the owner). Galleries now carry a `gid` (`ensureGids()` in index.html). Pictures added with "Add my painting" are never synced.

## Floor plans (turns)
Most galleries are one straight line of rooms. `LAYOUTS` in `scripts/galleries.py` sets `turn: "L"|"R"` on a room so the next room opens off that side wall (L, U, C and stepped plans). Run `python3 scripts/galleries.py` to rebuild `app/galleries.json`. The blueprint window (Gallery blueprint) shows the whole plan first, then each room.

## Outdoor galleries (branch `outdoor-forest-glade`, 2026-12-23, prototype)
Three open-air styles (`glade`, `snowglade`, `rainglade` in `STY`, flag `outdoor`) built by `app/outdoor.js`: no walls or ceiling, pictures on easels and plank boards, a rail fence and timber gateways, an instanced forest and a Poly Haven sky (`app/sky/`, `app/env/`). The room plan, blueprint and wall editor are the indoor ones. `?preview-style=glade` shows any gallery in an outdoor style. Details, licences and what the four unused skies suit: docs/outdoor-galleries.md.

## Room information boards (preset galleries)
Each room of a preset (visit) gallery can carry a short information board (the room's `intro`), saying what the room is and why its works sit together. Two sources feed it when `python3 scripts/galleries.py` rebuilds `app/galleries.json`. First `scripts/room_intros.py` applies `data/room_intros.json`, but only where the room holds exactly the works the board was written for. Then `scripts/room_boards.py` fills the rooms still without a board from `data/room_boards.json` (key `Gallery title|Room name`, with the ids of the works it was written for), but only while 70% or more of the room's current works are among those ids. Rooms that neither source fits are listed as needing a new board and show none, so text never describes a room that has mostly changed. Rooms are picked by how well each work fits the room's keywords (title, notes, then tags) before fame and size (`pick()` in `scripts/galleries.py`).

Favourite folders (2026-12-26): My account > Favourite paintings has an Explorer-style folder list (All, Unsorted, own folders; drag a painting onto a folder or use Move to). Stored in `gm-favdirs` and synced as the `favdirs` kind. Free plan 3 folders (UI plus a trigger in `supabase/schema.sql`), supporters unlimited. Re-run `supabase/schema.sql` once to add the `favdirs` column; until then everything else still syncs.

Folder follow-up (2026-12-26): checkboxes on favourite paintings (Select all shown, Move to… for the selection; dragging a selected painting moves them all), and a 📁 Folder button on the picture card next to Favourite that files the painting into a folder (adds it to favourites too) or makes a new one. Shared code: `app/fav-folders.js` (`window.GMFolders`).

# Gallery Maker: handoff

> Newer summary: see PROJECT.md (2026-12-11). The sections "Next jobs" and "Remaining no-article ids" below are historical: all 1250 paintings now have notes.

Live site: https://chrissowton.github.io/public-domain-gallery/ (deployed from `app/` by GitHub Pages on push to main).
Artifact (slug 87fad4f3-db09-46c6-a279-0c66998482b4) mirrors `app/notes.json`.

## State
- Latest (Dec 2026): library 1250 paintings. Added Franz Marc (33), Max Beckmann (10), Frederic Leighton (34 candidates found, 33 new) with notes in src/notes/b25a-d and b26a-c. Brâncuși skipped (died 1957, not public domain). Tags/galleries regenerated.
- `app/notes.json`: 1250 entries, one for every painting in the library (this line previously said 587).
- Not to start unless asked: custom short links/domain, "My galleries" list, more sculpture, Ko-fi link, library label fixes (Colossus attributed to Goya; Bonaparte Before the Sphinx dated 1886; Murillo's Los Venerables c.1678; Van Dyck's St Antoine 1633).

## House style
- `about`: 90-120 words, 2 paragraphs. P1 = what the painting is (subject, genre, symbolism). P2 = history (commission, scandal, theft, influence, rediscovery). No "X painted this in YEAR" openings; no museum/size/medium boilerplate.
- 4-7 hotspots, each 18-45 words (never padded), going beyond what is visible, never trivial and never a description of where the spot is. (merge.py itself allows 4-12 spots of 18-48 words.)
- Paraphrase sources; at most one short quote (<15 words) per source.
- Sensitive subjects (nudes, minors): spots on composition, colour, setting, provenance, not bodies.
- Only public-domain art (artist died before 1956). Not Picasso etc.
- User priority: quality over speed, keep cost low. Look at the images first, write once.

## Repo layout
- `app/library.json` (dict: paintings/starters/packs), `app/notes.json`, `app/intros.json`
- `library/img/<id>.jpg`; `data/wiki/<id>.txt` (Wikipedia text, first line = title)
- `src/notes/<batch>.py` batch sources; `src/tools/`: `merge.py`, `g.py`, `grid.py`, `sheet.py`, `art.py`

## Batch file format (`src/notes/b8a.py`)
```python
N={}
def sp(x,y,r,t,d): return dict(x=x,y=y,r=r,t=t,d=d)
N['B131']=dict(src=[["Source title","https://..."]],about="""para1
para2""",spots=[sp(.5,.3,.1,"Title","30-45 word description"), ...])
```
x, y = fractions of the image, r = radius as a fraction of max(w,h). `src` is optional when the library entry has a Wikipedia title (`wk`); for no-article paintings always give museum/library/archive pages.

## Per-batch procedure (about 32 paintings)
1. `python3 src/tools/sheet.py` helper: `sys.path.insert(0,'src/tools'); from sheet import sheet; sheet(ids[j:j+4],'/tmp/q0.jpg')` makes a 2x2 contact sheet with a tenths grid (grid number / 10 = coordinate). View every sheet.
2. Research per work: Wikipedia via `art.py <ids>` where an article exists; otherwise WebSearch/WebFetch of museum and library catalogues (Met, Cleveland, MFA Boston, Rijksmuseum, RCT, Wikimedia Commons, BHL). Fetch pages singly (parallel WebFetch can fail).
3. Write `src/notes/b8a.py`... Hedge anything unverified; do not invent attributions.
4. `python3 src/tools/merge.py b8a b8b` merges into `app/notes.json` and prints `flag <id> words paras [spot words]` for entries outside 85-128 words, 2 paragraphs, 4-7 spots, spot 18-48 words. Fix flags, except a short spot where there is little to say.
5. Overlay check: `sheet(ids, out, spots={id: spots})` draws red circles. View all, move misplaced spots (patch by title with a regex), re-merge.
6. Fact-check with `src/tools/g.py` (`g(id, *regex)`, run from `src/tools`) where an article exists.
7. Publish: `git add -A app/notes.json src/notes && git commit` (end the message with `Co-Authored-By: Claude <noreply@anthropic.com>`), `git push -q origin HEAD:main`. Wait: `until gh run list --limit 1 | grep -q completed; do sleep 10; done` (timeout 400000; about 3 min). Then `get_artifact` for the base version and `publish_files` with `notes.json` from `app/`.
   (The sandbox cannot reach chrissowton.github.io; verify the deploy with `gh run list`.)

## Next jobs, in order
1. Batch 8 (about 32): Ehret B131 B132 B134 B136 B139 B145 B212 B219 B221 B231; Curtis B172 B176 B193 B196; Fitch B178 B237 B244; Müller B202 B205; Haeckel B260; Sowerby B282 B285 B297; Delany B171; then start the modern paintings.
2. Batch 9 and 10: modern paintings and sculptures S1-S8 (about 47 items, shorter notes, many have Wikipedia articles for the artist but not the work: use museum catalogues).
3. Part 1: rewrite the ~340 old-style formulaic notes in house style, keeping existing spot positions (find them by comparing `notes.json` entries not produced by a `src/notes/b*.py` file).
4. Only if asked: the "ideas for later" and the library label fixes.

## Remaining no-article ids (80)
- Georg Dionysius Ehret (10): B131 B132 B134 B136 B139 B145 B212 B219 B221 B231
- Curtis's Botanical Magazine (4): B172 B176 B193 B196
- Walter Hood Fitch (3): B178 B237 B244
- Walther Otto Müller (2): B202 B205
- Ernst Haeckel (1): B260
- James Sowerby (3): B282 B285 B297
- Mary Delany (1): B171
- Wassily Kandinsky (2): Q18705525 Q19609199
- Piet Mondrian (1): Q18710650
- Egon Schiele (3): Q19967004 Q28797696 Q19973869
- Ernst Ludwig Kirchner (1): Q2972870
- Kazimir Malevich (1): Q18279929
- Fernand Léger (1): Q60606533
- Juan Gris (2): Q3399451 Q16653443
- Odilon Redon (2): Q3211037 Q24022088
- Helene Schjerfbeck (2): Q11883548 Q20962127
- Alphonse Mucha (2): Q125352276 Q125351886
- Chaïm Soutine (2): Q21856351 Q21856387
- André Derain (2): Q20438050 Q28549286
- Marianne von Werefkin (2): Q24035276 Q65233616
- Boris Kustodiev (1): Q30889931
- Valentin Serov (1): Q4373329
- James Ensor (2): Q22247269 Q18346872
- Akseli Gallen-Kallela (2): Q11870764 Q20792319
- Maurice Utrillo (2): Q3791341 Q3796766
- Lyubov Popova (2): Q130544291 Q19882934
- Édouard Vuillard (2): Q3223549 Q63863091
- Kuzma Petrov-Vodkin (2): Q4247398 Q30067841
- Otto Mueller (1): Q15855872
- Arthur Dove (1): Q20190253
- Robert Henri (1): Q15705359
- El Lissitzky (1): Q24046495
- Nicholas Roerich (1): Q4185903
- Koloman Moser (1): Q28797987
- Victor Borisov-Musatov (1): Q4114182
- Henri-Edmond Cross (1): Q17490718
- Paul Sérusier (1): Q17493804
- Émile Bernard (1): Q99430285
- Henri Le Sidaner (1): Q72589374
- Auguste Rodin (2): S1 S8
- after Myron (1): S2
- Bertel Thorvaldsen (1): S3
- Alexandros of Antioch (1): S4
- Hiram Powers (1): S5
- Unknown Greek sculptor (1): S6
- Michelangelo (1): S7

## Adding new paintings (state as of 2026-12-10)

- Library: 755 paintings, all with full notes. Van Gogh (44, batches b13a-d) and Monet (44, batches b14a-d) added after the original 667. GitHub Pages is the only home now; the Claude artifact is a frozen snapshot of 711 and must NOT be updated.
- Standing user preferences: one short status line per batch via SendUserMessage; no explaining notes in chat; bigger batches (~11); run autonomously; never `git add` `__pycache__`; paraphrase sources (quotes under 15 words).
- Next artists planned: Renoir, Cezanne, Pissarro, Sisley, Degas, Manet, Gauguin, then others. Period label for these: "Impressionist era and after" (others: Medieval and early Renaissance, Renaissance, Baroque and Golden Age, Rococo and Enlightenment, Romantic era, Modern art to 1930).

### Recipe per artist
1. Write `data/more.request` = `names:<Artist>`; push. The "Build painting library" workflow writes `data/more_candidates.json` (overwrites it each time).
2. Pick ~44 by sitelinks that have a collection, are not fragments, and are not already in app/library.json. Write `data/more_selected.json` as [{"id","image"}]; push. The bot downloads `library/img` and `library/thumb` and commits.
3. Write `data/wiki.request` = {id: enwiki title}; push; the bot writes `data/wiki/<id>.txt`. Ids with no wiki text need WebSearch.
4. `git stash -q; git pull -q --rebase; git stash pop -q` after each bot commit.
5. Per batch of ~11: make contact sheets with `src/tools/sheet.py` (`sheet(ids,out)` gives a tenths grid; `sheet(ids,out,{id:spots})` gives numbered overlays). Write notes with `src/tools/note_hdr.py` (copy it to /tmp, it defines `add(id, about, spots, src)` and `build(name)`; the file for a batch is `add(...)` calls, then `build('b15a')`, which writes src/notes/b15a.py). Each spot is (x, y, r, title, desc) with x,y,r as fractions of the image.
6. `python3 scripts/add_more.py "<period label>" <ids of the batch>` BEFORE merging, then `python3 src/tools/merge.py <batch>`. Only the total count printed = clean. Rules: intro 85-128 words, exactly 2 paragraphs, 4-12 spots, each spot description 18-48 words, never padded.
7. View overlays, adjust positions, then `git add` the specific files (src/notes/<batch>.py, app/notes.json, app/library.json) and `git -c push.negotiate=true push -q origin HEAD:main`. CI "Publish site to GitHub Pages" takes ~2-7 min.

## Update: UI redesign (Dec 2026)
- After adding paintings, also run `python3 scripts/tag.py` (rebuilds `app/tags.json`: year, movements, keywords per painting; drives the movement/artist/keyword dropdowns and the timeline) and `python3 scripts/presets.py` (rebuilds `app/presets.json`, the extra ready-made galleries). Movement lists live in `scripts/tagdata.py`.
- Library: narrow search with suggestions, timeline, dropdown filters (movement, artist, keyword), 4-column grid with hover zoom.
- Look closer: spot labels sit in the margins with leader lines to the hotspots (mobile keeps the list).
- Planner: notebook look, numbered sections (ready-made galleries, rooms, building, hanging, music).
- Music: nine tracks, all synthesised in `index.html` (`musTick`); nothing needs a licence.
- Library is 1174 paintings (Van Gogh done; Toulouse-Lautrec candidates fetched, nothing selected). The Claude artifact is still a frozen snapshot: do not update it.

- Tabs: Visit galleries (30 imaginary galleries from `app/galleries.json`, built by `python3 scripts/galleries.py`; replaces presets), Browse paintings (5 columns, clear buttons on filters), Design a gallery. Run `scripts/galleries.py` after adding paintings.

## Update: hotspot rewrite (Dec 2026)
- Hotspots in b9a-b26c had been padded with stock position sentences ("It sits in the upper left...", "The marker here highlights...") and position-only text. These were rewritten so every spot says something beyond what is visible (history, technique, meaning, provenance), not where it is in the picture.
- When a rewritten spot's text no longer matches its title, retitle it (title and text must agree).
- Rule for new batches: never describe position or add filler to reach a length; add a real fact instead.

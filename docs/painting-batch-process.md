# Painting batch process

How a batch of new paintings (each with an "about" text and hotspots) is made. Follow it exactly; quality matters more than count. Work only on GitHub, push straight to `main`, one batch at a time per thread (rebase before every push, other threads add paintings too). Never touch the frozen Claude artifact. Never `git add` `__pycache__` or `_site/`.

## 1. Pick candidates (Wikidata via the GitHub bot)
The container cannot reach `query.wikidata.org`; a GitHub workflow does.
1. Write `data/more.request`: `names:<exact Wikidata English artist labels separated by ;>` (optional `classes:` line), blank line, a commit-style title line. Commit, `git pull --rebase`, push. The bot commits "Update painting library [skip ci]" with `data/more_candidates.json` (wait about a minute: `git fetch`, check `git log HEAD..origin/main`), then `git pull --rebase`.
2. List candidates not in `app/library.json` or `data/more_selected.json`, with an `enwiki` title, sorted by `sitelinks`. Choose ids by date and quality.
3. `python3 scripts/batch/sel.py <ids>` appends them to `data/more_selected.json`.
4. Write `data/wiki.request` as JSON `{id: enwiki title}` for ids that have no `data/wiki/<id>.txt` yet. Commit `data/more_selected.json` and `data/wiki.request`, pull, push. Two more bot commits follow (images in `library/img/<id>.jpg`, texts in `data/wiki/<id>.txt`). Wait for both, then `git pull --rebase`.
5. Drop thin sources: under about 2,400 characters of Wikipedia text rarely supports 85 words plus 4 spots without padding. Skip Wikidata-only items (no enwiki).

## 2. Add to the library
`python3 scripts/add_more.py "<period>" <ids>` (prints "added N total M"). Periods are fixed UI labels: Medieval and early Renaissance, Renaissance, Baroque and Golden Age, Rococo and Enlightenment, Romantic era, Impressionist era and after, Modern art to 1930, Botanical prints, Sculpture.
Every painting added must get notes before pushing. If you drop one, remove it from `app/library.json` (json load, delete, dump compact with `separators=(',',':')`, `ensure_ascii=False`). Grid thumbnails are no longer stored in the app data: the site build makes `img/th/<id>.webp` from `library/thumb/<id>.jpg`, which the image bot already commits, so a new painting needs nothing extra. `app/tp/` is gone from the deploy (leave `app/tp/more.json` as `{}`; never refill it). Notes count must equal library count at push time.

## 3. Look, then write
- Contact sheet, at most 4 ids per image: `sys.path.insert(0,'src/tools'); from sheet import *; sheet(ids,'/tmp/x.png')`, then view the PNG. The grid is in tenths; hotspot coordinates are fractions 0-1 of the image (x, y, radius).
- Read the source: `python3 scripts/batch/wk.py 6000 <ids>` (or `data/wiki/<id>.txt`).
- Write a note script in `/tmp/nb/<batch>.py` (the output `src/notes/<batch>.py` is committed):
```python
import sys; sys.path.insert(0,'scripts/batch')
from hdr import *
def sp(*a): return tuple(a)
add('Q123', """paragraph one

paragraph two""", [sp(x,y,r,"Title","description"), ...])
build('<batch>')
```
Run `python3 /tmp/nb/<batch>.py && python3 src/tools/merge.py <batch>`. A clean merge prints only the library note count. A line `flag Qxxx <about words> <paragraphs> [spot word counts]` means a limit was broken; fix the script text and rerun. For ids without a `wk` title, set `ALT.update({id:[[title,url]]})` before `add`.

## 4. Note rules
- Write each note while looking at the full-size image, not a thumbnail or the catalogue text alone. Check every visual claim (which hand, side, colour, count) against the picture, because museum descriptions are sometimes wrong.
- Before saving, draw every hotspot on the image, look at it, and move any circle that is not on the thing its text names.
- No padding: no "in the lower left", no tacked-on closing clause, no unrelated biography.
- A second pass, by someone other than the writer, checks each batch against images and records before it is pushed.
- `about`: 85-128 words, exactly 2 paragraphs. Provenance/history goes here.
- 2 or 3 hotspots only (Chris, 23 Dec 2026): add one only if it tells the viewer something they cannot see at a glance (history, names, technique, symbolism, provenance). Never a hotspot that just names an obvious object, a signature, the sky or the background; fewer is better than padding. `scripts/check_batch.py` fails on more than 3. Each description 18-48 words. Shorter than 18 is fine where there is little to say; `merge.py` only warns. Never add words to reach a length. A hotspot must tell something not visible (history, technique, symbolism, provenance). Never describe where it is. Title and text must agree. No padding.
- Third person only. Never first person or process language ("I", "could not confirm", "the source says"). Claude is invisible.
- Paraphrase sources; at most one quote per source, under 15 words. No source names in note text (museum names are fine as locations or owners).
- Do not invent facts. Audit every claim against the source text; if unsupported, drop it or use neutral wording.
- Public domain only: artist died before 1956, or before 1957 from 1 Jan 2027 (so Feininger, Nolde, Laurencin, Metzinger, Brangwyn and Konchalovsky qualify now, with works dated 1931 or earlier for the US rule; France and Russia have extra term rules, see reports/2027-artists-rights-and-counts.md; still skip e.g. Balla, Severini, Carra, Chagall, Serebriakova, Qi Baishi, Yokoyama Taikan).
- Sensitive subjects: Chris (2026-12-12) said nudes etc. are fine. Classic artistic nudes and dark or violent historical scenes are allowed; write them factually (composition, history, symbolism, provenance) without lurid detail. Still skip anything explicitly sexual involving minors, anything that is not a proper painting, and anything with a weak source. No murder or violence in artist biographies.
- Check hotspot placement: `python3 scripts/batch/ov.py /tmp/o.png <up to 4 ids>` and view the PNG; move any circle that is off its subject.

## 5. Push
`bash scripts/batch/push.sh <batch> "<commit message>" "<attribution lines>"` runs `scripts/tag.py` and `scripts/galleries.py`, runs `strip_sources.py --flag` (must print `0 texts with first-person/process wording`; never use `--write`), prints notes and library counts (must be equal), commits only the specific files (`src/notes/<batch>.py`, `app/notes.json`, `app/library.json`, `app/tags.json`, `app/galleries.json`), rebases, pushes, and prints local and remote hashes (must match; if the push is rejected, `git pull --rebase` and push again).
Then run:
- `python3 scripts/validate_library.py` (expect "0 problems"; it also catches duplicates and a missing `library/thumb/<id>.jpg`)
- Optional full check of the deployed format: `python3 scripts/build_pages.py && python3 scripts/check_site.py _site` (expect "0 problems": every painting has its `img/<id>.jpg` and `img/th/<id>.webp`; CI runs it on every deploy)
- `python3 scripts/check_collections.py --new`: if it lists a single-use raw collection name that is a person or former owner rather than a museum, add it to "skip" in `app/collections.json`; never guess.

Batches are 25-50 paintings in sub-batches of 5-8 notes. Report one short line per batch (count, skipped items).

## 6. Open-access museum source (non-Western works)
Wikipedia, Wikidata and Commons are not needed for this path, and the museum APIs and image servers are blocked from thread containers. What works: the bulk datasets (Cleveland Museum of Art, CC0: `https://media.githubusercontent.com/media/ClevelandMuseumArt/openaccess/master/data.json`; Art Institute of Chicago public-domain flag: `https://artic-api-data.s3.amazonaws.com/artic-api-data.tar.bz2`) and the GitHub workflow, which downloads the images. AIC image URLs answer 403 even from the workflow, so only Cleveland images are usable; do not work around the block.
1. `python3 scripts/museum/prepare.py <cma data.json> <artic .../json/artworks> data/museum_candidates.json` (already committed; rerun only to refresh). It keeps CC0/public-domain, image-bearing, non-Western Painting/Manuscript records with at least 300 characters of catalogue description. Ids are `CMA<id>`.
2. Choose ids: not already in `app/library.json` (check title and maker), maker died before 1956 or unknown, date to 1930, no very wide handscrolls (width over about 4 times the height make poor hotspots), no near-duplicate series pages. Then `python3 scripts/museum/sel.py <ids>`, commit `data/museum_selected.json` and `data/museum/`, pull and push. The library workflow runs `scripts/museum_images.py` (images in `library/img`, `library/thumb`). If the push run was skipped because another push came in between, start the workflow by hand (`gh api -X POST repos/<owner>/<repo>/actions/workflows/library.yml/dispatches -f ref=main`); it only downloads images that are missing.
3. `python3 scripts/museum/rec.py <ids>` prints the catalogue record the notes may use: description, curatorial note, inscriptions, provenance, exhibitions, credit line. Write notes only from that text (title, maker, date, medium, description, provenance and exhibition history); if it is too thin for 85 words and 4 spots without padding, skip the work. Same note rules, hotspot checks and limits as above. `src` is the museum page (`url` in the record), not Wikipedia; use the note helper `A(id, about, spots)` pattern from earlier `src/notes/b*` scripts (`src=[[museum + ': ' + title, url]]`).
4. `python3 scripts/museum/add.py <ids>` adds the library entries (collection `Cleveland Museum of Art`, period from the date, `pd` field = the museum's open-access basis, which `validate_library.py` accepts in place of an artist death year). Garbled catalogue fields can be fixed per id in `data/museum_overrides.json`. Run `python3 src/tools/merge.py <batch>`, then step 5 as usual (`tag.py`, `galleries.py`, validate, `check_collections.py --new`). Painting `f` (Commons file) is not set for these, so the UI shows no Commons link.
5. Because `app/library.json`, `notes.json` and `tags.json` are single-line JSON, a rebase against another thread's push conflicts. Resolve by taking upstream's three files, re-adding your library entries, rerunning `merge.py` for your batches and `tag.py`/`galleries.py`, then `git add` and continue.

## 7. Photographs (Cleveland Museum of Art open access)

Photographs come from the Cleveland open-access dataset (CC0), the only photograph source reachable from the container. Library of Congress, Wikimedia Commons, NYPL and Smithsonian were blocked; the Art Institute of Chicago serves metadata but its images return 403 to the workflow.

- Download `data.json` from `media.githubusercontent.com/media/ClevelandMuseumArt/openaccess/master/data.json` (346 MB, keep it outside the repo).
- `scripts/museum/prepare_photo.py` builds `data/photo_candidates.json` from it. It keeps CC0 records with an image whose medium reads as a photograph, whose maker died by 1955, and whose catalogue text is long enough. `PHOTO_Y0` and `PHOTO_Y1` set the date window (default 1895 to 1935; the first run used 1830 to 1935).
- `scripts/museum/sel_photo.py <ids>` writes `data/museum/<id>.json` and adds the id to `data/museum_selected.json`, which triggers `library.yml` to fetch the images. Then `scripts/museum/add.py <ids>` adds the library entries. For the Photography department it sets `md` to `Photograph: <process>` and `mv` to `Photography`. `scripts/tag.py` maps that to the Photography movement. Collection is the museum, and `pd` is `Cleveland Museum of Art open access`.
- Notes follow section 4. The `src` is the museum record. Many records carry generic or boilerplate text (about mammoth plates, Egyptomania, post-mortem portraits, or a different print on the same album page). If the text does not describe this picture, skip the photograph rather than invent facts.
- Skips: anything explicitly sexual involving minors, weak sources, unclear status, and records that need identification of people from the image alone. Nudes and dark or violent subjects are fine.
- Hotspots: tenth-grid contact sheets work well. Read y carefully, since the sheet origin is offset by the label row. For photographs on mounts, coordinates are fractions of the whole image, mount included, so a printed caption or seal can be a hotspot. Descriptions are normally 18 to 34 words; do not pad short ones.
- Push one batch of 10 to 12 per push with `scripts/batch/push.sh`, and rebase before pushing. `app/*.json` conflict on every rebase, so regenerate them (`add.py`, `merge.py`, `tag.py`, `galleries.py`) instead of merging by hand.
- The app lists no Photographs period or movement of its own, so photographs sit under the existing periods by date.

## Hotspot radius and independent review (23 Dec 2026)
- A hotspot `r` is a fraction of the image's SHORTER side (that is how the site measures the click area). The overlay sheet and `check_batch.py` now use the same rule; a circle running past an edge is a WARN.
- Every batch needs an independent second pass before it is merged: a fresh reviewer (not the writer) reads each note against the facts file, the library record and the overlay. The first such pass on batch 23 found wrong places, a wrong date, an invented residence, a printed margin, a watermark and several hotspots on plain background, so do not skip it.
- Add watermark and scan-of-a-mount checks by eye on the contact sheets (text like "(C) ArtsDot.com", cream margins with pencil writing, grey mount shadows).

## Frames, mounts and borders (23 Dec 2026)
- Crop every image to the picture itself. Gilt or wooden frames, card mounts, black screen backgrounds, cream page margins, museum labels, rulers and watermarks all go, unless they are part of the object (an altarpiece's own frame, an album page of miniatures, a scroll's brocade).
- Check by eye on a sheet that includes the grid overlay: look at all four edges at 100 percent for a thin dark or light line left after cropping.
- Trim with pixels measured from the image, then remap hotspot centres (new_x = (x*W - left) / new_width, same for y) and regenerate the 360 px thumbnail; keep every thumbnail at 360 px on the long side.
- check_batch now warns when the outer band steps sharply to the picture on all four sides. It is a warning only (paper mounts and printed margins also trigger it), so view each flagged image and decide.

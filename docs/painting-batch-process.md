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
- `about`: 85-128 words, exactly 2 paragraphs. Provenance/history goes here.
- 4 to 12 hotspots (5 is typical); each description 24-48 words (aim 28-38). A hotspot must tell something not visible (history, technique, symbolism, provenance). Never describe where it is. Title and text must agree. No padding.
- Third person only. Never first person or process language ("I", "could not confirm", "the source says"). Claude is invisible.
- Paraphrase sources; at most one quote per source, under 15 words. No source names in note text (museum names are fine as locations or owners).
- Do not invent facts. Audit every claim against the source text; if unsupported, drop it or use neutral wording.
- Public domain only: artist died before 1956 (skip e.g. Feininger, Nolde, Balla, Severini, Carra, Chagall, Serebriakova, Qi Baishi, Yokoyama Taikan).
- Sensitive subjects: Chris (2026-12-12) said nudes etc. are fine. Classic artistic nudes and dark or violent historical scenes are allowed; write them factually (composition, history, symbolism, provenance) without lurid detail. Still skip anything explicitly sexual involving minors, anything that is not a proper painting, and anything with a weak source. No murder or violence in artist biographies.
- Check hotspot placement: `python3 scripts/batch/ov.py /tmp/o.png <up to 4 ids>` and view the PNG; move any circle that is off its subject.

## 5. Push
`bash scripts/batch/push.sh <batch> "<commit message>" "<attribution lines>"` runs `scripts/tag.py` and `scripts/galleries.py`, runs `strip_sources.py --flag` (must print `0 texts with first-person/process wording`; never use `--write`), prints notes and library counts (must be equal), commits only the specific files (`src/notes/<batch>.py`, `app/notes.json`, `app/library.json`, `app/tags.json`, `app/galleries.json`), rebases, pushes, and prints local and remote hashes (must match; if the push is rejected, `git pull --rebase` and push again).
Then run:
- `python3 scripts/validate_library.py` (expect "0 problems"; it also catches duplicates and a missing `library/thumb/<id>.jpg`)
- Optional full check of the deployed format: `python3 scripts/build_pages.py && python3 scripts/check_site.py _site` (expect "0 problems": every painting has its `img/<id>.jpg` and `img/th/<id>.webp`; CI runs it on every deploy)
- `python3 scripts/check_collections.py --new`: if it lists a single-use raw collection name that is a person or former owner rather than a museum, add it to "skip" in `app/collections.json`; never guess.

Batches are 25-50 paintings in sub-batches of 5-8 notes. Report one short line per batch (count, skipped items).

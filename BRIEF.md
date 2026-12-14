# Gallery Maker: brief for a new chat

I'm building **Gallery Maker**, a 3D gallery builder for public-domain art. You pick paintings from a library, arrange them in rooms and on walls, walk through the result in 3D, and share a link.

- Live site: https://chrissowton.github.io/public-domain-gallery/ (GitHub repo `chrissowton/public-domain-gallery`, deployed by GitHub Pages from `app/`).
- Also published as a Claude artifact. Slug: `87fad4f3-db09-46c6-a279-0c66998482b4`. Call get_artifact for the current version before you publish.

## Setup
1. Attach the repo with add_repo (push access), then clone it to `/home/claude/public-domain-gallery`. The helper scripts expect that path.
2. Do your work in a copy of `src/`. Leave `app/` alone until publishing.

## Layout of the repo
- `app/` is the deployed site: `index.html`, `library.json`, `notes.json` (descriptions and hotspots), `intros.json`. Grid thumbnails are built from `library/thumb/` into `img/th/*.webp` by `scripts/build_pages.py`.
- `library/img/<id>.jpg` holds the full images. `library/thumb/` holds thumbnails.
- `src/` holds the build sources:
  - `site_index_backup.html` is the base page.
  - `engine3.js` is the 3D walk-through engine.
  - `layout.js` handles room layout. Defaults: room 9×6 m, building styles ng/louvre/frick/modern.
  - `arr.js` is the "Arrange the walls" editor.
  - `patch_*.py` are the build patches. They use `rep(a,b)`, which asserts the text occurs exactly once, and `cut()`.
- `src/tools/` holds the helper scripts:
  - `g.py` fact-checks: `g(id, regex…)` against the Wikipedia article.
  - `ext.py` prints an article extract.
  - `grid.py` draws a grid on an image for placing hotspots, and draws spot overlays.
  - `fbcommon.py` is the Playwright test helper.
- `data/wiki/<id>.txt` holds the Wikipedia articles. To fetch more, push `data/wiki.request` and the `library.yml` workflow fills them in.
- `.github/workflows/library.yml` handles library, image and wiki fetching. `pages.yml` deploys the site.

## Building and publishing
1. Build: `cd src && mkdir -p site && python3 patch_index.py` writes `site/index.html`. Copy `app/*.json` into `site/` as needed.
2. Publish to the site: copy `index.html` and/or `notes.json` to `app/`, commit, push, then `gh run watch` the pages.yml run.
3. Commit trailer: `Co-Authored-By: Claude <noreply@anthropic.com>`.
4. Publish to the artifact: publish_files with the slug and current base_version, files `index.html` and/or `notes.json`.

## Testing
- Serve the site folder locally (e.g. on port 8766) and test with Playwright and Chromium.
- three.js comes from a CDN that is blocked in the sandbox. `fbcommon.openwalk()` routes it to a local copy; get one with `npm pack three` into `/tmp/t3`.
- The engine is exposed as `window.__W3`.

## Notes format (`app/notes.json`)
```
{"<Wikidata id>": {"about": "para1\npara2",
  "spots": [{"x":0-1,"y":0-1,"r":radius as fraction of the longer side,"t":"title","d":"text"}],
  "src": [["Wikipedia: <title>", "<url>"]]}}
```

**House style for "about":**
- About 90–120 words in 2 paragraphs.
- Paragraph 1 (about 50–75 words) says what the painting is: its subject, genre and what it symbolises. The walk-through label pop-up uses it.
- Paragraph 2 gives its history: commission, scandal, theft, influence, rediscovery.
- No "X painted this in YEAR…" openings. No museum, size or medium boilerplate.

**Hotspots:**
- 4–7 per painting, each about 18–45 words. Never pad; see the note rules in `docs/painting-batch-process.md`.
- Go beyond what is visible: symbolism, technique, hidden details, history.
- Never write something trivial like "she holds a peach".

**Process for each batch:**
1. Read the articles.
2. Run `grid.py` on each image and view it to place spots.
3. Fact-check every claim with `g.py`; cut anything you can't confirm.
4. Draw an overlay sheet and look at it to confirm the positions.
5. Merge into notes.json and publish.

Paraphrase Wikipedia; don't quote it at length.

## Where things stand
- **Rewritten in the new style:** 32 paintings (the 19 Masterpieces and 13 Pre-Raphaelites; list in `tools/rewritten.json`).
- **New notes added:** 16 modern paintings, 1924–1930.
- **Next task, part 1 (old style):** about 340 noted paintings still have formulaic "about" texts and some trivial hotspots, especially the later batches. Rewrite them in the house style and keep the existing spot positions.
- **Next task, part 2 (no notes yet):** 279 paintings. `tools/new_wiki.json` lists the ones with Wikipedia articles, newest first. Continue from item 17 (Klimt, Schiele, Modigliani, Malevich's White on White, Nash, Nevinson). The 113 with no article need shorter notes based on knowledge of the artist and subject.
- **Small fix:** a couple of phrases in the 1924–30 batch sit close to Wikipedia wording ("dense emptiness" in Black Circle, "wobbling Christian soldier" in The Indian Church). Attribute them or reword them.

## Ideas for later (don't start unless I ask)
- Custom short links and domain (Hostinger).
- A "My galleries" list.
- More sculpture.
- A Ko-fi link.
- Library label fixes:
  - The Colossus should be attributed to Goya.
  - Bonaparte Before the Sphinx should be dated 1886.
  - Murillo's Los Venerables should be dated c.1678.
  - Van Dyck's St Antoine should be dated 1633.

Work in batches of about 32 paintings per message and publish after each one.

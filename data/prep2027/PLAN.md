# 2027 public-domain additions: plan for 1 January 2027

Prepared 12 Dec 2026 on branch `prep-2027-public-domain`. Not merged, not pushed to main. Do not merge before 1 Jan 2027.

## Rule
- Life+70 opens on 1 Jan 2027 for artists who died in 1956. `validate_library.py` and `library.yml` on this branch switch from "died before 1956" to "before 1957" by the clock (UTC date), so the branch cannot add 1956 deaths earlier even if merged by mistake.
- The pipeline's other cut-off is `MADE_BEFORE=1931` (US rule). From 2027 the branch uses 1932 (works published in 1931 enter the US public domain).
- **Pollock does not fit.** He died 11 Aug 1956, but almost all his known work is from 1943 on. In the US, works published 1931-1963 with notice run 95 years and some were reproduced in print in his lifetime; unpublished ones can run longer. The Pollock-Krasner Foundation (with ARS) actively licenses images. Under the repo's own works-before-1932 rule he has nothing eligible. Not recommended until at least 2039+; Commons and museums have no free images either.

## Artists (died 1956), with what exists
| Artist | d. | Wikidata | Free works with image today | Notes |
|---|---|---|---|---|
| Jean Metzinger | 3 Nov 1956 | Q313096 | 2 (Danseuse au café, L'Oiseau bleu; photos CC BY-SA/exhibition shots) | Best note sources. Drafts ready: Au Vélodrome, Tea Time. Man with a Pipe lost since 1998 (b/w only). Soldier at a Game of Chess has a long article (not drafted). |
| Marie Laurencin | 8 Jun 1956 | Q233088 | 1 (1948, post-cut-off) | Pre-1932: The Spanish Dancers (1920), Portrait of Mlle Chanel (1923, Orangerie). No free images found. |
| Lyonel Feininger | 13 Jan 1956 | Q158255 | 3 on Commons: Gelmeroda IV (1915), Red Tower II (1930), Cathedral in Halle (1931) | Commons files are CC BY-SA photos or uploader PD claims; check rights tag on the day. Source-country rules differ (US-born). |
| Emil Nolde | 13 Apr 1956 | Q152788 | 1 (Abschied, 1906, 234 px) | The Life of Christ (1911-12) and Blumengarten (Utenwarf, 1917) have articles. Nolde Foundation asserts rights on reproductions; expect friction. Repo process doc lists Nolde as "skip": update that line on the day. |
| Alexander Rodchenko | 3 Dec 1956 | Q312631 | 0 paintings | Mostly photography/design; posters and Constructivist works likely on Commons after 1 Jan. |
| Pyotr Konchalovsky | 2 Feb 1956 | Q2626131 | 5 on Commons (1910-1916), some PD-RusEmpire | Strongest image supply today, but Wikipedia coverage is thin. |
| Frank Brangwyn | 11 Jun 1956 | Q560115 | 6 (1919 war lithographs/Arabian Nights illustrations; Canadian PD tag) | Fine as prints; AIC and Cleveland each hold one open-access item. |
| Ivan Puni, Theodor Pallady, Filippo De Pisis, Nina Hamnett, Austin Osman Spare, Max Beerbohm, Josef Hoffmann, Helios Gomez | 1956 | see report | 0-1 | Low image supply. Hoffmann is mainly architecture/design. |
Others on the 1956 list: Pedro Subercaseaux (Q485158, Chile, 5 images), José Sabogal (Q2093376, Peru).

## Images
Museum open-access APIs (AIC, Cleveland) return no items for Nolde, Feininger, Laurencin, Rodchenko, Metzinger, Konchalovsky, Puni, Pallady, Spare, Beerbohm or Pollock today: they flag these as still in copyright. Expect Wikimedia Commons to restore or accept uploads on and after 1 Jan; museum flags usually lag by weeks. So no images are in the repo and none should be downloaded early.

## Day-one steps (1 Jan 2027 or after)
1. Rebase this branch on main. Confirm `python3 scripts/validate_library.py` prints 0 problems (the gate now reads 1957).
2. Write `data/more.request` with `names:Jean Metzinger;Marie Laurencin;Lyonel Feininger;Emil Nolde;Frank Brangwyn;Pyotr Konchalovsky` and push; the workflow now uses DEATH_MAX=1957 and MADE_BEFORE=1932 (check the "Public-domain cut-offs by date" step ran with the new values).
3. Select candidates that have a Commons image with a clear PD or CC0 tag and a museum collection; skip photographer-claimed licences for 2D works unless the museum itself states open access. Add `data/more_selected.json`, then `data/wiki.request`.
4. Fix `data/prep2027/notes_draft.py` spots: look at each image, place hotspots with `scripts/batch/ov.py`, copy into `/tmp/nb/b27a.py` for the normal batch run (`scripts/add_more.py "Modern art to 1930" ...`, `merge.py`, `push.sh`). Period label "Modern art to 1930" fits the pre-1932 works.
5. Update the wording in PROJECT.md, HANDOFF.md, README.md and docs/painting-batch-process.md (the "skip Feininger, Nolde" list) once the first batch lands.
6. Do not add works made after 1931 (US rule) and do not add Pollock.

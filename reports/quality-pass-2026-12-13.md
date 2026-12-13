# Quality pass, 13 December 2026 (not deployed)

**Sample (452 new works):** NGA 64, Yale 76, Met 60, Smithsonian 28, Japanese 48, Cleveland Asian 28, European 56, Harvard 32, Rijksmuseum 40, sculpture/photographs 20. 342 needed fixes.

**Sample fixes (989):** filler or "where it is" text 420, picture misdescribed 276, misplaced circles 166, factual 106, typos 21.

**Across the library**
- Removed two stock filler sentences from 580 Japanese hotspots.
- Re-checked 620 signature circles on unsampled new works: moved 204.
- Punctuation/fragment glitches: 49.
- From museum records (394): 141 Met sizes (frame, mount or box measured), 58 Yale works now "Attributed to/Studio of" etc., about 160 working or impossible years no longer shown as life dates, spellings and small items.

In all, 1,104 works changed.

**Systematic problems**
- Notes written from small previews: wrong hands, poses, counts, objects. One Met leaf described its other side.
- Circles often miss, especially on Japanese/Asian works and group scenes.
- NGA and Rijksmuseum hotspots are heavily padded.

**Not fixed**
- About 8,000 newer works were not read individually; expect similar error rates (most sampled works had at least one flaw, many only padding).
- NGA/Rijksmuseum location padding and short filler sentences elsewhere.
- About 130 Yale life dates differ slightly from Yale; some Yale values look wrong, so left.
- Text of "Attributed to" works may still state authorship firmly.
- About 65 signatures not visible in our images.
- Q130564700 image has an ArtsDot watermark; Q1000128 collection is out of date.
- NGA and Met web pages blocked checks; some label-only claims unverified.
- `src/notes` batches were not updated: re-running `merge.py` on an old batch would undo fixes.

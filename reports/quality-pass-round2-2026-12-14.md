# Quality pass, round 2, 14 December 2026 (not deployed)

Full check of each note against its image and the records held for it, and of each hotspot position.

## Works checked: 3,621

| Group | Checked | Needed fixes | Fixes |
|---|---|---|---|
| Japanese and Asian | 1,243 | 1,205 | 3,515 |
| Rijksmuseum | 682 | 660 | 2,281 |
| National Gallery of Art | 1,696 | 1,643 | 7,654 |
| **Total** | **3,621** | **3,508** | **13,450** |

## Fixes by category

| Category | Count |
|---|---|
| Filler or "where it is" text | 6,604 |
| Misplaced circles | 3,120 |
| Picture misdescribed | 2,836 |
| Factual | 530 |
| Typos and garbled sentences | 360 |

64 empty hotspots were removed.

## Across the library

- 82 Cleveland credits now carry the museum's qualifier ("Attributed to", "After", "Follower of" and so on). Life dates were removed where the work is not by the named artist.
- John Wollaston: active years no longer shown as life dates (4 works).
- Markup removed from one title (NGA131027).

## Systematic problems

- Many notes repeat the museum's own image description, including its errors (wrong hand or side, counts, objects).
- Notes are padded with "in the lower left" wording and tacked-on closing clauses. The worst were rewritten; milder cases remain. A blind search-and-replace is not safe, because some matches are legitimate.
- Circles often miss small subjects and figures in group scenes.

## Not verified, left as they were

- CMA124165 and CMA124167 show the same page. One could be removed.
- Sarah Wilhelmina Wenzler (1861-1872) and "O. G." (1819-1910): the dates look like active years or placeholders, but match the museum record.
- NGA177033 is dated "after 1889" although its provenance lists an 1873 sale.
- NGA46615: the intro mentions a dog that could not be found in the image.
- NGA1217 (hand resting on a lap), NGA52215 (child carried by another figure), NGA22 (attribution history).
- A few label-only and provenance claims in National Gallery intros.

## What remains

6,492 newer works have not been read individually in either round: 2,964 from Wikimedia and European collections, 1,582 Yale, 1,006 Met, 356 other Cleveland, 272 Harvard and 312 others. Expect similar error rates there.

`src/notes` batches were not updated: re-running `merge.py` on an old batch would undo fixes.

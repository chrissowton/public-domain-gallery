# Sample school gallery

A public showcase gallery for a made-up school, **Thistledown Lane Primary School**: four rooms, 48 pictures (Year 2 and Year 6), with information boards. Open it at `/#school`, or from the ready-made galleries on the Visit page (category "Schools").

Everything in it is fictional. The pupils, the school and the staff are invented, and the pictures were drawn by code for this sample.

## Kept apart from the library

The school is a closed set, not part of the painting library.

- Data lives in `app/school.json`; images in `app/school/img/` and `app/school/th/`.
- The viewer registers the pictures for display only. They are never added to the library list, so they do not appear in the grid, search, tags, artist browsing, instant galleries or `sitemap.xml`.
- `galleries.json` is untouched, so regenerating it cannot drop the school.
- `robots.txt` disallows `/school/`.
- `scripts/validate_school.py` (run in CI) fails if a school id reaches `library.json`, `tags.json`, `notes.json` or `galleries.json`, or if any image is missing.

## Regenerating

```
pip install pillow numpy
python3 scripts/school_art/build_school.py           # all 48 pictures + school.json
python3 scripts/school_art/build_school.py --json    # school.json only (text, boards, layout)
python3 scripts/school_art/build_school.py 5 17      # redraw only pictures 5 and 17
```

Titles, pupil first names, media, boards and room layout are in `build_school.py`.

## Licensing

No photographs, scans or third-party images are used as input. Every picture is drawn procedurally from code in `scripts/school_art/`, so there is no third-party copyright in the pictures. The viewer's textures, models and fonts are unchanged.

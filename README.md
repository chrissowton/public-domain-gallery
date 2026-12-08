# Public-domain gallery library

A library of public-domain paintings (artists who died before 1926), with high-resolution images from Wikimedia Commons and details from Wikidata, used by a walk-through gallery builder.

- `data/candidates.json`: candidate paintings with details (built by the workflow from Wikidata)
- `data/selected.json`: the paintings chosen for the library
- `library/img/`: images, long side up to 1800 px
- `library/thumb/`: small thumbnails

Change `data/candidates.request` to refresh candidates; change `data/selected.json` to download images.

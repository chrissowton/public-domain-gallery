# Outdoor galleries (prototype, 2026-12-23)

Three open-air building styles, chosen like any other style in the designer (Building):

| Style key | Name | Sky and light | Ground | Trees |
|---|---|---|---|---|
| `glade` | Forest glade | `misty_pines` | Ground068 | tall pines, ferns |
| `snowglade` | Snowy forest | `snowy_forest_path_01` | Snow006 | bare trees, snowy firs, drifting snow |
| `rainglade` | Rainforest trail | `rainforest_trail` | Ground078 | leafy trees, broad leaves, ferns |

To look at any gallery in one of them without changing it, add `?preview-style=glade` (or `snowglade`, `rainglade`) to the address, then open the gallery.

## How it works
- `app/outdoor.js` builds everything outdoor. `engine()` in `app/index.html` calls it only for styles with `outdoor` set in `STY`; the indoor styles take the same code path as before.
- An outdoor room keeps the indoor room's plan: the same picture positions, doorways, walking limits, blueprint and wall editor. Only what is built around the plan changes.
- No walls or ceiling. Single pictures up to 1.7 m wide stand on easels with their label on a stake. Larger pictures, and the salon, grid and cluster hangs, go on plank boards on posts. A room given its own wall colour gets boards painted in that colour.
- A rail fence marks the edge, with a timber gateway (carrying the room sign) where a doorway would be.
- The forest is instanced (one draw call per kind of thing): trunks, crowns, undergrowth, rocks. It is seeded, so a gallery looks the same on every visit. Phones get the 2k sky, a shorter view distance and fewer plants.
- The sky is the top half of the panorama on a dome that travels with the visitor; fog and a band of haze hide the join with the ground.
- If `outdoor.js` fails to load, an outdoor gallery falls back to a plain indoor room.

## Download size per style (first visit to that style only)
| | Desktop | Phone |
|---|---|---|
| Forest glade | about 1.8 MB | about 1.4 MB |
| Snowy forest | about 1.9 MB | about 1.1 MB |
| Rainforest trail | about 2.1 MB | about 1.6 MB |

`outdoor.js` itself is 28 KB (11 KB gzipped) and loads with the page.

## Licences
Every asset is CC0 1.0 Universal (public domain dedication; no attribution required). Checked 2026-12-23 against https://polyhaven.com/license ("Our assets are all licensed as CC0") and the ambientCG licence page (Creative Commons CC0 1.0).

| Asset | Source | Author | Licence | Used |
|---|---|---|---|---|
| misty_pines | https://polyhaven.com/a/misty_pines | Greg Zaal | CC0 | Forest glade |
| snowy_forest_path_01 | https://polyhaven.com/a/snowy_forest_path_01 | Oliksiy Yakovlyev | CC0 | Snowy forest |
| rainforest_trail | https://polyhaven.com/a/rainforest_trail | Dimitrios Savva, Jarod Guest | CC0 | Rainforest trail |
| rogland_moonlit_night | https://polyhaven.com/a/rogland_moonlit_night | Greg Zaal | CC0 | not yet |
| aarfontein_night | https://polyhaven.com/a/aarfontein_night | Greg Zaal | CC0 | not yet |
| small_cave | https://polyhaven.com/a/small_cave | Andreas Mischok | CC0 | not yet |
| ladybrand_heritage_house | https://polyhaven.com/a/ladybrand_heritage_house | Dario Barresi | CC0 | not yet |
| old_hall | https://polyhaven.com/a/old_hall | Sergej Majboroda | CC0 | Old hall (photo hall, trial) |
| bellapais_abbey_cloister | https://polyhaven.com/a/bellapais_abbey_cloister | Jarod Guest, Dimitrios Savva | CC0 | Abbey cloister (photo hall, trial) |
| peppermint_powerplant | https://polyhaven.com/a/peppermint_powerplant | Andreas Mischok | CC0 | Power plant (photo hall, trial) |
| metro_vijzelgracht | https://polyhaven.com/a/metro_vijzelgracht | Greg Zaal | CC0 | Metro station (photo hall, trial) |
| Ground068, Ground078, Snow006, Bark014, Planks012 | https://ambientcg.com | ambientCG | CC0 | ground, trunks, timber |

The supplied files were 1k `.exr`. The lighting files in `app/env/` are that 1k HDR reduced to 256x128. A 1k image is too soft to look at as a backdrop, so the visible sky in `app/sky/` comes from the same asset's tonemapped JPG on Poly Haven, cut to the part above the ground.

## The other four skies: what they suit
- **rogland_moonlit_night**: a rocky desert hillside under a bright moon and stars. Good for a "Desert night" or "Under the stars" style: sand and boulders, lanterns on the easels.
- **aarfontein_night**: a moonless hilltop under the Milky Way, very dark. Good for a "Stargazing" style, but the pictures would need their own lamps and the ground almost no detail.
- **small_cave**: inside a rock cave looking out at trees. Not a sky: it suits a "Cave" style with rock walls, which is closer to an indoor room with a new wall material than to the open-air code.
- **ladybrand_heritage_house**: a lit stone manor at night across a lawn, with hedges and path lamps. Good for a "Garden party at night" or "Sculpture garden" style: lawn, hedges as the boundary, lamp posts.

## Not done in this prototype
- No sound (birdsong, wind, snow underfoot).
- No preset gallery in Visit galleries uses an outdoor style yet.
- Trees and plants are drawn in code, not photographic models. They read well in mist and snow; the rainforest canopy is the weakest.
- Beach and underwater.

## Photo halls (trial, added 2026-12-23)

Four more Poly Haven panoramas were supplied that are interiors, not skies: a Victorian hall, an abbey cloister, an abandoned power plant and a metro platform. The forest code does not suit them, so they use a second, much simpler builder in the same file (`hall()` in `app/outdoor.js`, chosen when the kind in `KINDS` has `pano`).

- Each room is a plain box the size of the room in the plan, with doorways cut where the plan has them. A small shader paints the whole panorama onto the walls, floor and ceiling as it would be seen from the middle of that room at eye height. From the middle the photograph looks exactly right; as you walk towards a wall it stretches, like a painted backdrop, because the photograph has no real depth.
- Every room of a gallery shows the same photograph, turned half way round in alternate rooms so the view ahead changes.
- Pictures, frames, labels, plinths and signs are the ordinary ones, hung on the box. Signs get a plain dark backing so they read against a busy photograph. There are no spotlight pools and no forest.
- Lighting and reflections come from `app/env/<name>.hdr` as for the other styles.
- Cost: one draw call per room for the whole building, and one image: 0.8 to 1.2 MB on a computer (4096 px), 220 to 370 KB on a phone (2048 px). This is lighter than any indoor style.

Styles: `oldhall`, `cloister`, `powerplant`, `metro`, marked "trial" in the picker. Try any gallery with `?preview-style=oldhall` and so on.

Known limits: stretching away from the room centre (worst in long rooms and in the power plant, which has machinery close to the camera); things in the photograph such as the metro pillar or the fireplace sit "in" the wall and a picture can land on top of them; the room in the photograph is not the size of the room in the plan, so a 6 m room and a 12 m room show the same hall.

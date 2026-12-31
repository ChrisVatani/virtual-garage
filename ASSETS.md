# Virtual Garage: build and asset record

Open `virtual-garage.html` (double-click). It needs nothing else in this folder.

Build: `python3 build.py` (writes `virtual-garage.html` and `docs/`). Tests: `node --test tests/core.test.js`, `node tests/web.js` and `node tests/e2e.js [flow|records|backup|scale|look|colors|phone]`. Generator drafts are not in the repository.

| Asset | Source | Status |
|---|---|---|
| 01 BMW M3 E30, both views | Generated on Higgsfield from an original geometry guide (`art/models.py`) and the owner's reference image, then reduced to the pixel grid, shared palette and paint layer by `art/import_draft.py` | Approved by the owner, 28 Dec 2026 |
| 11 Porsche 911 GT3 RS, 22 Ducati Panigale V4 R | Generated on Higgsfield from original guides (`art/models.py`), then `art/import_draft.py`. The Panigale garage view keeps its front wheel from the guide | Approved by the owner, 28 Dec 2026 |
| 02 M3 E36, 03 M3 E46, 04 M3 E92 | Generated on Higgsfield from original guides (`m3coupe` in `art/models.py`, nominal length, height, width and wheelbase), then `art/import_draft.py`. No reference photos were used | Approved by the owner, 29 Dec 2026 |
| 05 M3 F80, 06 M3 G80, 07 M4 G82, 08 M4 F82, 09 911 GT3, 10 911 Turbo S | Generated on Higgsfield from original guides (`late` and `gt3rs(v)` in `art/models.py`; the BMWs stretch the E92 shell to nominal dimensions, the Porsches share the GT3 RS shell), then `art/import_draft.py`. No reference photos were used | Approved by the owner, 29 Dec 2026 |
| 12 to 20 (Civic Type R, G 63, Model 3, GR Yaris, GR Supra, Fortuner, Alphard, 812 Superfast, AMG GT R), 21 and 23 to 27 (CBR1000RR-R, Panigale V4 SP, Low Rider S, Road Glide, CBR600RR, CBR250RR) | Generated on Higgsfield from original guides (own profile per model in `art/models.py`, nominal dimensions), then `art/import_draft.py`, which also lines each draft up with its guide. No reference photos were used | Approved by the owner, 29 Dec 2026 |
| Rear views of all 27 models | Generated on Higgsfield from rear renders of the same guides plus each model's own approved garage view, then `art/import_draft.py ... rear`, which also matches the roof shade to the front view. No reference photos were used | Approved by the owner, 29 Dec 2026 |
| Six body-type placeholders, workshop props | Original render, `art/models.py`, `art/props.py` | Placeholder / final props |
| Mechanics (`assets/crew`, three characters, 30 poses each) and 27 more workshop pieces | Original render, `art/crew.py`, `art/props.py`. No generator was used | Final props |
| Problem signs, effects, floor paint | Drawn or synthesized by the app, `src/crew.js`, `src/garage.js`, `src/pages.js` | Final |
| Gift bow, luxury furniture | Original renders, `art/props.py` | Final |
| Theme furniture and dream palace pieces | Original renders, `art/themes.py`; rooms and skies are drawn by `src/looks.js` and `src/dream.js` | Final |
| Music and sound effects | Original, synthesized by the app, `src/sound.js`. No samples or recordings | Final |
| Barlow, Silkscreen fonts | SIL Open Font License, `assets/fonts` | Final |

Grid: isometric 192x144 at 4 cm per pixel, side 320x160 at 1.6 cm per pixel. Paint layer: 8 grey shades (value / 36).
Vehicle names and badges belong to their owners. Check trademark rules before any public or commercial release.

## Rim layer (29 Dec 2026)
Each of the 33 art sets has `iso_rim.png`, `side_rim.png` and `rear_rim.png`: gray shades of the rim metal only, made by `art/rims.py`. The app draws them over the base only when an owner picks a rim color, so "Original" is always the untouched approved art. Tires, brake discs, calipers, center caps and fork legs are not in this layer. No generator was used and no base or paint file changed.

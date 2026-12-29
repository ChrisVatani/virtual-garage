# Virtual Garage

A pixel-art garage for tracking drives, mileage, service, repairs and modifications.

- **Private by design:** records and uploads stay in your browser on your device. There is no server, account or tracking.
- **No sync:** each browser has its own garage. Move data with Settings > Save backup file / Restore from file. Backups contain your private details: never commit one here.
- `docs/` is the web version (GitHub Pages). `virtual-garage.html` is the same app as one offline file.

Build and asset notes: [ASSETS.md](ASSETS.md). Vehicle names and badges belong to their owners; this is an unofficial personal project.

Published vehicle figures are in `src/specs.js`, each with its source links. They were read from web search results on 29 December 2026, not from the pages themselves, so check them against your registration book. Missing figures are left blank, never estimated. The app itself looks nothing up.

Garages and parking: each vehicle belongs to a garage (`room` on its parking record). `plan()` in `src/garage.js` lays out the bays for the five parking formats (`STYLES`). The bay decides which way a vehicle faces, so a row always faces one way. Two pictures cover four directions: front, rear and their mirrored copies, so asymmetric details such as a bike's exhaust appear on the other side in a mirrored bay.

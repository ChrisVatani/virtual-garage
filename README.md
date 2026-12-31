# Virtual Garage

A pixel-art garage for tracking drives, mileage, service, repairs and modifications.

- **Private by design:** records and uploads stay in your browser on your device. There is no server, account or tracking.
- **No sync:** each browser has its own garage. Move data with Settings > Save backup file / Restore from file. Backups contain your private details: never commit one here.
- `docs/` is the web version (GitHub Pages). `virtual-garage.html` is the same app as one offline file.

Build and asset notes: [ASSETS.md](ASSETS.md). Vehicle names and badges belong to their owners; this is an unofficial personal project.

Published vehicle figures are in `src/specs.js`, each with its source links. They were read from web search results on 29 December 2026, not from the pages themselves, so check them against your registration book. Missing figures are left blank, never estimated. The app itself looks nothing up.

Garages and parking: each vehicle belongs to a garage (`room` on its parking record). `plan()` in `src/garage.js` lays out the bays for the five parking formats (`STYLES`). The bay decides which way a vehicle faces, so a row always faces one way. Two pictures cover four directions: front, rear and their mirrored copies, so asymmetric details such as a bike's exhaust appear on the other side in a mirrored bay.

The living garage (`src/crew.js`): mechanics find their way over the floor around the vehicles, one more for every size the room grows (12 at most). An open or in-progress repair puts the vehicle on the lift. `kindOf()` picks the sign and effect from the words in a repair or service. Settings > Garage scene has three levels, and the scene stays still when the device asks for less motion. It paces itself to about a tenth of the device's time. `src/pages.js` holds the Records pages, achievements, collection breakdown.

Sound (`src/sound.js`) is synthesized in the browser, with no audio files. It is off until the speaker button in the garage or Settings turns it on, and it stops while the app is in the background. `composeBar()` writes the music: the same bar number always gives the same notes.

## Garage themes

Workshop, Luxury, Off-road & Outdoors, Tech lab and Motorsport Pits (`src/looks.js`). Each garage keeps its own theme in the setting `looks`. A theme only changes the picture: bays, mechanics and records work the same. Furniture is rendered by `art/themes.py`. Team colors and markings in the pits are made up.

## My Dream Garage

Cars you want one day, in their own palace above the clouds (`src/dream.js`). Each has a price and a list of planned mods with prices, and the budget adds them up per currency. They are kept in a separate store (`dreams`), so they never touch the real garage's counts, records, spending, reminders or achievements. Backups include them. "Bought it" creates a fresh real car without the mods or prices and can be undone.

## Change from stock

There is no rating. A logged result is compared with the factory figures the owner entered or picked (`fromStock()` in `src/core.js`).

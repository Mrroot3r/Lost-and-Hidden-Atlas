# qc_rvnb: Quebec: thirteen more places across ten regions
state: Quebec
region: qc
date: 2026-12-03
places: 13
file: data_qc_rvnb.py

## What this batch is
Thirteen places in Quebec, which had 110 on the map and was the thinnest ground when this batch was claimed (`choose.py --thinnest`). They are spread over ten regions: Estrie (round barn, covered bridge), Charlevoix (the two mills of L'Isle-aux-Coudres), Bas-Saint-Laurent (Petit-Sault mill), Abitibi (Maison Dumulon), Montérégie (Odelltown church, Rouville-Campbell manor), Côte-Nord (Johan-Beetz house), Chaudière-Appalaches (Pilier-de-Pierre lighthouse, Courcelles rail bridge), Outaouais (Lac-aux-Allumettes trading post), Capitale-Nationale (Fort Jacques-Cartier) and Laurentides (Saint-Bernard chapel). Every entry's facts come from its Canadian Register of Historic Places statement, read with `tools/page.py` (Johan-Beetz and McVetty-McKerry from an archived copy of November 2024, because the live page reset the connection); coordinates come from the Wikipedia "List of historic places in <region>" pages, and the pin check was done on the aerial. Three pins were moved onto the building seen on the aerial (round barn, McVetty-McKerry bridge, and the parking point at Mont-Tremblant). Pictures: 12 of 13 have a Wikimedia Commons picture chosen by looking at the sheets; the Lac-aux-Allumettes post has none on Commons. Brick answers come from the Register text and from pictures opened (Rouville-Campbell is red brick in a Commons photograph; the Allumettes general store is brick on a stone base, colour not stated). Not checked: owners and opening times of every place (no operator's page was read, so every hours line is "not checked"), road access to the Côte-Nord and island places, and anything on the ground. No cornerstone or groundbreaking dates were given by the sources, so nothing was recorded with `built.py`. The Haskell Free Library at Stanstead was left out because the Vermont entry already covers that building. Two entries (Petit-Sault mill, Courcelles bridge) are marked ruins because Commons photographs show a fallen roof and a disused, overgrown bridge; the Register describes both as intact, so their present state needs a look.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Manoir de la Baronnie-de-Portneuf | Portneuf (46.6942, -71.878) | Register id 8601, Capitale-Nationale list | Statement not read; no source opened |
| Moulin Bernier, Courcelles | Courcelles (45.8720, -70.9846) | Register id 9549; a mill museum beside the Quebec Central bridge, Commons photos of its machinery | Statement not read; hours and operator |
| Domaine seigneurial de l'Île-aux-Grues | Île-aux-Grues (47.0770, -70.5198) | Register id 4244 | Statement not read; boat access |
| Maison Dumulon neighbour: Rapide-Danseur historic site | Rapide-Danseur (48.5521, -79.3166) | Register id 11151, Abitibi | Statement not read |
| Moulin Freligh | Frelighsburg (45.0552, -72.8397) | Register id 6610, Estrie/Montérégie border | Statement not read |

## Tips
- `choose.py --thinnest` gave Quebec at 110 places; the gaps count does not work for Canada, so the Wikipedia region lists (`wiki_raw.py "List of historic places in <region>"`, then the `{{HPC row` blocks) were the quickest way to find unlisted places with a Register number and a coordinate.
- Register pages at historicplaces.ca often reset the connection from the shell; page.py then reads the archived copy and says so. The cached page is easiest to read by stripping tags and starting at "Description of Historic Place".
- A Commons photograph can say more than the Register: two entries here changed from "standing" to "ruins" after the photo sheets. Look at the sheets before writing the standing/ruins field.
- `tools/app_smoke.js` expects the Android `www` build; `tools/smoke.js http://localhost:8766/web/ <id>` is the one that works on `dist/web`.

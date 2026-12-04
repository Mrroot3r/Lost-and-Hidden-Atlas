# sk_hmrz: Saskatchewan: court houses, railway stations and prairie churches
state: Saskatchewan
region: sk
date: 2026-12-04
places: 12
file: data_sk_hmrz.py

## What this batch is
The seventh Saskatchewan batch: twelve places picked from Wikipedia's list of historic places in Saskatchewan that were not yet on the map: court houses (Weyburn, Swift Current, Wynyard), railway stations (Melville, Broadview, Radville), churches (Lafleche, St. Walburg, Atwater, the Doukhobor Prayer Home at Blaine Lake), the 1888 CPR dam at Swift Current and the Jax Theatre at Bengough. Each was read in the Canadian Register of Historic Places with page.py; the St. Walburg museum's hours come from the Saskatchewan Museums Association page. Pins: street addresses were geocoded with the ArcGIS geocoder and every pin was moved onto a building seen on the Esri aerial. Not checked: interiors, owners, parking, service times, and whether the Jax Theatre has been redeveloped. Pins marking only an area or a likely building: Atwater church (village centre only; the Register point lies in a field), Lafleche, Broadview, Radville and the Swift Current dam (site, not confirmed by a picture). Pictures: Melville and Broadview found on Commons; the rest have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Biggar Railway Station (Grand Trunk Pacific) | Biggar, SK | National historic site, Register id 13347 | The Register page for federal ids came back empty; read it on Parks Canada's site |
| Scott Grain Elevator 22 | Scott, SK | Register id 9823 | Same empty page |
| Fort Qu'Appelle Hospital, Indian Services | Fort Qu'Appelle, SK | Register id 4695 | Same empty page |
| North Battleford CNR station | North Battleford, SK | Register id 4582: International-style station of 1956 | Not wanted (style rule), left out |

## Tips
- Wikipedia's list rows for Saskatchewan give some wrong points (Bengough is shown at 51.19, 200 km from the town; Atwater's is in a field): geocode the Register street address instead.
- historicplaces.ca pages for federal (idf) ids came back with only the site menu three times; ids from idp/idm read at once.
- `look.py` needs an output path as its first argument.

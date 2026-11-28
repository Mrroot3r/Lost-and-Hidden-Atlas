# ab_hgtv: Alberta from the Peace country to Medicine Hat: hotels, a log museum, elevators, a Mormon village and a Ukrainian church
state: Alberta
region: ab
date: 2026-11-28
places: 14
file: data_ab_hgtv.py

## What this batch is
Fourteen places in Alberta (70 before, 84 after; the thinnest region when the session began), spread from the Peace country (Ronning Homestead) through the parkland (Lacombe, Wetaskiwin, Castor, Heinsburg, Edmonton, Lamont County) and the Rockies (Banff) to the south (Gleichen, Medicine Hat, Stirling). Each was read from its statement on historicplaces.ca, one page at a time with pauses (no reset met); addresses were placed with `geo.py` and the pins looked at on the aerial (no LiDAR: open prairie and town). Pins moved onto the building: Banff Springs, Government House, Castor elevator. Not checked: hours of everything except the Banff Park Museum (taken from a web-search result quoting Parks Canada, whose two pages disagree on winter), ownership and interiors, whether the Gleichen, Ronning, Kysylew and Heinsburg pins are on the exact structure (Register points), parking beyond streets. Pictures: nine have a Commons photograph or a Wikipedia article's; Stirling, Langevin, Kysylew and Heinsburg have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Stirling: LDS church and school | Stirling, AB | The Register names a school and a Mormon church inside the village | which buildings, and a pin |
| Strathcona CPR Station, Strathcona Hotel, Old Strathcona Fire Hall | Edmonton, AB | Each has a Register page (ids 5061, 3194, 8225) | not read |
| Medicine Hat Clay Industries / Hycroft China | Medicine Hat, AB | Register ids 12133, 11505 | not read; Medalta is already on the map |
| Many Ukrainian churches of Lamont County | Lamont County, AB | Register ids 7918 to 7924 (Muskalik, Star, Spasa, etc.) | not read |
| Peace River: St. Augustine's Mission, Fort Fork | near Peace River, AB | ids 11611, 17661 | not read; may be sites with nothing standing |

## Tips
- Fort Assiniboine (Register id 17704) says "no known above ground remains": skipped.
- `resync.sh` again copied an older `data_b.py` into the workspace (N() then refused `arch=`): reset the clone to origin/main, run setup.sh, copy your own files back, then build.
- The Register list tables on Wikipedia give id, name and coordinates of every Alberta listing in one pass (split on `{{HPC row`, fields idp/idf/idm): a quick way to pick a batch.
- Parks Canada's Banff page has hours drawn by script; a web search quoting the page worked.

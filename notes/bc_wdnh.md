# bc_wdnh: British Columbia: a fourth scatter
state: British Columbia
region: bc
date: 2026-12-03
places: 10
file: data_bc_wdnh.py

## What this batch is
Ten places spread across British Columbia (112 on the map before, 122 after), claimed with `choose.py --thinnest`: Gitwangak Battle Hill, Kiix?in, the Powell River townsite, St. Ann's Academy in Victoria, the Hedley Mascot Mine, the Cranbrook History Centre, the Cape Mudge lighthouse, Ashcroft Manor, SGang Gwaay and the Phoenix ghost town. Read with `wiki_raw.py` and the Canadian Register of Historic Places (`page.py` opens historicplaces.ca pages for ids 7633, 16368, 10728, 9351; id 10522 reset the connection). Not checked: anything on the ground; hours for every place (operators' pages were not read, so all `hours='?'`); owners for Ashcroft Manor, Phoenix and Cape Mudge; whether Hedley Mascot Mine has reopened. Pins: five are OpenStreetMap points (Gitwangak, Kiix?in, Powell River's Dwight Hall, St. Ann's, Hedley); Cranbrook, Cape Mudge, Ashcroft, SGang Gwaay and Phoenix are Wikipedia coordinates. Kiix?in, SGang Gwaay and Phoenix show only forest on the aerial and are `prec='area'`. Ashcroft Manor is `conf='lead'`: Wikipedia was the only source and gives no building dates. Pictures: three from Commons (Gitwangak, Powell River's Rodmay Hotel, St. Ann's); Kiix?in and Hedley have none on Commons. The Othello Tunnels were already on the map, so were left out.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kitselas Canyon | Terrace area, BC (Register id 10522) | National historic site; Register page reset the connection | A readable source and the access rules |
| Glacier House ruins (Rogers Pass) | Glacier National Park, BC | Rogers Pass national historic site, Register id 12562, describes the corridor only | A source naming the hotel site and what is left |
| Yuquot / Whalers' Shrine | Nootka Island, BC (Register id 15442, 17981) | National historic sites | Sources and a way in |
| Granite Creek ghost town | Similkameen, BC (49.5, -120.683) | Placer gold town, gone by 1915 (Wikipedia) | Where anything is left and who owns the ground |
| Cape Beale light | Bamfield, BC (48.7864, -125.2155) | Station from 1874; present tower 1958 | Judged too modern to add; an older source for a building there |

## Tips
- historicplaces.ca pages open with `page.py --all -n 5000` and give the address, dates and what matters about a site in plain words; better than Wikipedia for national historic sites. `tools/gaps.py` does not cover Canada.
- Wikipedia's coordinate for a town (Kitwanga) can be the village and not the site; `nom.py` put the fort 3 km away.
- `photo_find.py new` took about two minutes the first time; run it in the background.

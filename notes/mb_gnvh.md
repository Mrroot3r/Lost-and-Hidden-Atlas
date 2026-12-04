# mb_gnvh: Manitoba: sixth scatter
state: Manitoba
region: mb
date: 2026-12-04
places: 10
file: data_mb_gnvh.py

## What this batch is
Ten standing places across Manitoba (115 before, 125 after), all taken from the Province's list of Provincial Heritage Sites that earlier batches had not used: the Dauphin station and town hall, the Manitou-moved La Riviere station, Crystal City's printshop, Selkirk's post office, Virden's municipal building and opera house, the Wawanesa Mutual head office, the St. Pierre-Jolys convent, the Brandon CPR station and Villa Louise. Each was read from its Province page (gov.mb.ca/chc/hrb/prov) and, where a Historical Society page was found (guessing its address), that page too. Pins: Society coordinates for Dauphin, Manitou, Selkirk, Virden, Crystal City and Brandon's Villa Louise; OpenStreetMap for the Brandon station, Wawanesa and St. Pierre-Jolys; the Dauphin and Selkirk points were moved to the nearest mapped building after the aerial showed them off it. The Crystal City pin is on the street in front of the shop (precision "area"): no building is mapped there and the aerial did not settle which one. Not checked: interiors, owners beyond the Province's 1980s-2010s records, parking, and hours except the Dauphin Rail Museum's (from Tourism Dauphin's listing, not the museum's own page). Brick colour is "?" except Dauphin (red, from photographs), Brandon (buff, from the Province's words) and the two non-brick buildings. Two intended places, Boissevain's St. Paul's United and Gardenton's St. Michael's, were already on the map under other names and were dropped; so was Churchill's St. Paul's.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Mary's la Prairie Anglican Church | 36 Second Street, Portage la Prairie | Province site 112: 1898, architect H. S. Griffith, Gothic Revival rough stone, stained glass and open trusses | A coordinate: the Society's address for the church was not found (its cemetery page is a different place) and OpenStreetMap had nothing |
| St. John the Baptist Ukrainian Catholic Church | NW 2-19-22W, Dolyny district (Province site 066) | Built 1904-1907 by Ivan and Petro Koltusky, domed cross-shaped plan with stencils and iconostas | A coordinate and the Society page |
| Elaschuk House | Keystone Pioneer Museum, near Roblin (Province site 032) | 1910 Bukovynian thatched farmhouse moved in 1987 | A coordinate and the museum's hours |
| Brandon Court House (1884) | 525 Victoria Avenue East, Brandon | Province site 015: Italianate, architect C. Osborn Wickenden, oldest remaining court house on the Prairies, now a care home | The Society's page for it was not found under the guessed addresses (`brandoncourthouse` is the 1910 building on Princess Avenue, a different place) |

## Tips
- The Province's index page lists every Provincial Heritage Site with its number; `page.py` reads `p<number>.html` for each. Before choosing from it, grep `tools/data_mb_*.py` for the number: names cut at an apostrophe in a list of existing names hid two duplicates (St. Paul's, Boissevain; St. Michael's, Gardenton) until `build_sites.py` refused them.
- Society page addresses that worked this time: `dauphinrailwaystation`, `dauphintownhall`, `virdenmunicipal`, `selkirkpostoffice`, `crystalcityprintingmuseum`, `manitourailwaystation`, `archibaldmuseum`, `villalouise`, `stpaulsunitedboissevain`, `colcleughhouse`, `bunnhouse`, `bernierhouse`. Not all of the Province's sites have a guessable slug.
- `osmnear.py <lat> <lon> 60 buildings` moved the Dauphin and Selkirk pins onto a building at once.
- `choose.py --thinnest` takes a whole province or state by its place count, so it gave Manitoba again (fifth time); more batches there will get harder to fill from the Province's list alone: Ukrainian church sites and Winnipeg Exchange District buildings are the larger remaining pools.

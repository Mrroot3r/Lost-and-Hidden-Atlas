# towns_qzrk: Pennsylvania town centres: Tamaqua, Hollidaysburg and Muncy
state: Pennsylvania
region: pac, pane
date: 2026-12-19
places: 3
file: data_towns_qzrk.py

## What this batch is
Three town centres from the National Register historic districts the Atlas lacked in Pennsylvania (12 districts were shown; 232 in the state are marked town centre). Tamaqua is written from the borough's own web pages, which reproduce the nomination's description (tamaquaborough.com, ids 6, 9, 12, 13), and Wikipedia's town article. Hollidaysburg is written from Wikipedia's summary of the nomination, its town article and the Park Service's page on the canal basin. Muncy is written from the Muncy Historical Society's walking tour and Wikipedia's summary of the nomination. The Park Service's record and the nomination forms answered HTTP 503 throughout, and PA has no state-copy road in form.py, so no nomination was read in full for Hollidaysburg and Muncy. Not checked on the ground: parking lots (mapped by OpenStreetMap, owners unknown), the Muncy historical society's hours, and whether each named building still looks as described. Pins were moved onto the Five Points junction (Tamaqua) and Main Street (Muncy) after looking at the aerial; Hollidaysburg's is on Allegheny Street between the courthouse and the post office, area precision. Hollidaysburg has no th= because the mapped lots are across the river in Gaysport. Brick is 'some' from the nominations' wording (frame and brick); no building was dated by its brick.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Blair County Courthouse | Hollidaysburg, PA | Separately listed inside the district (Wikipedia's district article) | A source read for its year and architect |
| Highland Hall | Hollidaysburg, PA | Separately listed inside the district | A source read |
| St. James Episcopal Church | Muncy, PA | Richard Upjohn, 1858, Gothic Revival, listed on its own; tour says the tower is 107 feet | Register record to add it as its own place |
| Tamaqua station, Anthracite Bank Building, Ormrod House | Tamaqua, PA | Each is separately listed (Wikipedia; the borough pages date the bank 1850) | Own sources |
| Burkhardt Moser log home | 307 East Broad St, Tamaqua, PA (OSM point 40.79772, -75.96554) | 1801 log house behind the street frontage, per the borough's pages | Whether it can be seen from the street |

## Tips
- WebSearch finds borough and historical-society pages that page.py reads when form.py and Wikipedia are thin; Wikipedia answered 429 once and worked after a 20 second pause.
- page.py without --all drops most of a Wikipedia article; use --all or -g with a pattern.
- nom.py finds nothing for street intersections; osmnear.py around a guessed point and a pincheck tile is quicker.

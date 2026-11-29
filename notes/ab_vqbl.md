# ab_vqbl: Alberta: Strathcona station and hotel, Calgary drill hall, theatre and college, Rockies lodges and Lamont County church
state: Alberta
region: ab
date: 2026-11-29
places: 8
file: data_ab_vqbl.py

## What this batch is
Eight places in Alberta (84 before, 92 after; the thinnest region when the session began): the Strathcona CPR station and Strathcona Hotel (Edmonton), the Mewata Drill Hall and Palace Theatre (Calgary), the Jasper Park Information Centre, Skoki Ski Lodge (Banff National Park), the Lac Ste. Anne pilgrimage grounds and the Star Edna Russo-Orthodox church (Lamont County). Each was read from its statement on historicplaces.ca, one page at a time with pauses (no reset met); the National Historic Sites list on Wikipedia was used to choose. Pins were looked at on the aerial (LiDAR where it exists: Edmonton, Lamont, Calgary core, Lac Ste. Anne). Moved: Mewata (onto the hall; the Register point is on the road), Skoki (onto the lodge clearing), Lac Ste. Anne (the Register and Wikipedia coordinate falls in the lake; used OpenStreetMap's pilgrimage grounds). Not on the building, only in the right area: the Strathcona station, the Jasper centre (middle of Athabasca Park) and the Palace Theatre (interpolated along Stephen Avenue). Not checked: hours of every place (acc open for the hotel and Jasper centre with hours "?"), owners, interiors, who may enter Skoki or Lac Ste. Anne outside their seasons, parking beyond streets. Brick: Mewata red brick from the Register; the Palace has "dark brick" there and the colour is left "?"; the Strathcona station is "brick and sandstone" (some). Pictures: five have a Wikipedia article's picture, the hotel and Lac Ste. Anne have a Commons photograph, the Star Edna church has none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Heritage Hall, SAIT | 1301 16 Avenue NW, Calgary, AB | Register id 12666: Collegiate Gothic, red brick with sandstone trim, 1921–22, architect R.P. Blakely, National Historic Site | the pin: the Register point (51.0619, -114.0914) falls on modern campus buildings and the geocoder's point is 500 m north; the hall was not found on the aerial |
| Rundle's Mission | Pigeon Lake, AB | Register id 13218: first Protestant mission on the prairies, 1847, nothing visible above ground | the Register point (53.025, -114.067) is in the lake; the true site on the north shore was not found |
| St. Nicholas Ukrainian Catholic Church of St. Michael | about 6 km SE of St. Michael, Lamont County, AB | Register id 7920: brick church of 1923 with three domes, builder K. Sheremata, icons by Peter Lipinski | no coordinates; not found on the aerial among the fields (not the St. Nicholas church by the Yellowhead Highway that OpenStreetMap lists) |
| Ukrainian Catholic Church of Spasa (Muskalik) | NE of Mundare, AB | Register id 7918: 1924 wood-frame church with a bell tower of 1938, painted interior | no coordinates |
| Medicine Hat Clay Industries (Hycroft, I-XL) | Medicine Hat, AB | Register id 12133; Medalta is already on the map | not read beyond the statement |
| Strathcona Fire Hall No. 1 | 10322 83 Avenue, Edmonton, AB | Register id 8225, in the leads of ab_hgtv | not read in full |

## Tips
- The Register's Wikipedia lists and the National Historic Sites list give ids, not coordinates, for most Alberta rows: use the Wikipedia article of the site or `geo.py`, and check the pin.
- `geo.py` for a street address in Jasper (810 Connaught Drive) and Edmonton (8101 103 Street, an avenue) returned the wrong place; a StreetAddress result is interpolated, a PointAddress one is not.
- `pincheck.py --lidar` on ten pins took about ten minutes; start it in the background.
- Rural Lamont County churches are small on the satellite picture: OpenStreetMap's "Holy Transfiguration Orthodox Church" point was at the road junction and the church and cemetery are 40 m east of it.
- `app_smoke.js` is for the Android app (needs a server on 8772 and the app's Start a field log button); the hosted site's test is `smoke.js` on `http://localhost:8766/web/`.

# ak_zhvm: Alaska: Fairbanks gold camps, Copper River and Kenai
state: Alaska
region: ak
date: 2026-12-01
places: 15
file: data_ak_zhvm.py

## What this batch is
Fifteen places from the National Register lists for Fairbanks North Star, Valdez-Cordova and Kenai Peninsula counties: Fairbanks houses and company buildings, the Fairbanks Exploration Company's camps and dredges, and a scatter in the Copper River country and on the Kenai Peninsula. Facts come from the Park Service's Register records and nomination forms (tools/form.py) and from Wikipedia articles; no managing body's own page was read, so no hours are given and every access note says what was not checked. Pins were looked at on the aerial: the Dredge No. 2 and Chatanika pins were moved onto what shows; Dredge No. 5 shows only a pond at the Register's point, and the Rainey-Skarland Cabin is hidden under trees, so both are area pins. Oddfellows Hall uses the street address from OpenStreetMap because the Register's own coordinate lies outside downtown. Not checked: owners now, whether any building opens to visitors, interiors, trails, parking. Brick: 'no' only where a source read gives wood, log or metal walls (Joslin House, Oddfellows Hall, Machine Shop, Pump House, dredges, Rainey-Skarland Cabin, Gakona, McCarthy, Kansky's); '?' for the rest.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| George C. Thomas Memorial Library | Fairbanks (64.84962, -147.73105) | Register no. 72001542, log library of 1909-1915; a picture on Commons shows a red log building with a hip roof | Whether it stands as the Atlas wants it and who runs it now |
| Old City Hall (Fairbanks Distilling) | Fairbanks (64.84194, -147.72118) | Register no. 02000561; 1935 reinforced-concrete Art Deco building by Henry Bittman, a distillery since 2014 | Hours from the distillery's own page; style question (Art Deco, concrete) |
| Masonic Temple | Fairbanks, near First Avenue | Appears on Commons next to the Oddfellows Hall | Register status and history, not looked up |
| Fort McGilvray, Caines Head | Seward (59.98667, -149.39028) | Wikipedia: World War II fort, concrete buildings found intact in the 1970s, Caines Head State Recreation Area | Alaska State Parks page for the trail and tide timing: the old address gives 404 |
| Gakona Historic District, Kennecott, Chisana, Cape Hinchinbrook | Copper River | Register listings not on the map | Not read |
| Pioneer Park buildings (Wickersham House, Nenana, Harding car) | Fairbanks (64.8385, -147.7714) | Register nos. 79003757, 72001581, 78003423; Wickersham House is a museum run by the Tanana-Yukon Historical Society | Park hours from the park's own page |

## Tips
- tools/page.py cannot read the old dnr.alaska.gov/parks/units address for Caines Head (404, no archive copy); the state's parks site has moved.
- tools/gaps.py gave an off-position point for Oddfellows House (about 2.9 km from where its address geocodes); check Register points for Fairbanks buildings against the address with tools/nom.py.
- photo_find.py offers Mapillary street panoramas for many Alaska places; they are usually a road seen from 100 m and not worth choosing.

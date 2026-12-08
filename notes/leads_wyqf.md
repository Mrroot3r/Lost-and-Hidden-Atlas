# leads_wyqf: Leads finished: Old Bennington, Manhattan (Kansas), Lancaster, Mormon Flat and Eunice
state: Kansas, Louisiana, Pennsylvania, Utah, Vermont
region: ks, la, pae, ut, vt
date: 2026-12-08
places: 5
file: data_leads_wyqf.py

## What this batch is
A scheduled leads session (`leadq.py next 16`). All sixteen leads were settled: 5 added, 1 on the map already, 4 gone, 2 dropped, 4 nosource, 0 later, none left untouched. Added: the Walloomsac Inn in Old Bennington (Bennington Museum fact sheet, VTDigger 2025); the old YMCA / St. Mary's Hospital in Manhattan, Kansas (the 2004 and 2020 Manhattan surveys for the Kansas Historical Society, the city's sheet); the Lancaster Crematorium in Greenwood Cemetery (Wikipedia, Register record 83002253, Uncharted Lancaster, Atlas Obscura); the Mormon Flat Breastworks (NPS article and the NPS 2010 Utah auto tour guide, Utah State Parks fee page); and the Midland Branch Railroad Depot, now the Eunice Depot Museum (Register record 83000538, Clio, the parish tourist commission). On the map already: Bad Heart Straw Church. Gone: Springfield, Ohio's first federal building (razed 1970, Springfield News-Sun read through the web fetch tool after page.py got a 429), the Rhode Island Normal School (razed late 1990s for Providence Place), the 1895 exposition's Southern Railway Building in Atlanta, and Kansas State's physical science hall (Denison Hall, burned 1934). Dropped: the Enchanted Forest at Hope Valley (1971 kiddie park, private, razed 2014) and Cliffs Plantation (private, 600 m from any mapped road, no visiting source). Nosource: Buffalo's "old telephone building" and Quincy's "second YMCA" (which building is meant cannot be told), Zanesville's present post office (no source describes it) and the Conant Thread / Coats & Clark mills (no source says which mills survived the 2020 fire).
Not checked: hours on the managers' own pages for the crematorium (the cemetery's page answered 403), Mormon Flat (no hours on the park's pages) and the Eunice museum (the city's page reset the connection; Clio and the tourist commission give three different sets, so `hours='?'`). Brick is '?' for the inn and the YMCA. The Eunice pin was moved 75 m from the Register point, which fell on a grass lot, onto the long narrow building by the old rail bed next to OpenStreetMap's museum point; it is `site`, not `exact`. The Mormon Flat pin is the Register list point on the bluff (`site`); the breastworks themselves do not show on the satellite.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Echo Canyon Breastworks | Echo Canyon east of Echo, Summit County, UT | Register 88001942 (address restricted). The NPS 2010 Utah auto tour guide (stop A-4) says the 1857 breastworks are seen from a roadside turnout at odometer mile 7.3 of its Echo Canyon drive, with a large wooden sign, and more from the roadside to the north | A coordinate for the turnout: the guide gives only odometer miles. The lead's key was closed with Mormon Flat, which shared it |
| Conant Thread / Coats & Clark mills | Pawtucket and Central Falls, RI (41.88117, -71.39695) | Wikipedia: mills of 1870-82 and 1917-23, all brick; at least eight buildings destroyed by fire on March 14, 2020 | Which mills stand now and who owns them; a news story naming the burned buildings |

## Tips
- Springfield News-Sun pages answer 429 to page.py; the web fetch tool read the same address at once.
- A lead's position from the National Register can be off the building: the Eunice depot's Register point is 75 m north of it, on an empty lot. OpenStreetMap's tourism layer (`osmnear.py ... -g museum`) found the museum point.
- `leadq.py done ... gone --lost` writes the year into the row; once a lead is closed the tool will not take a correction ("closed already"), so get the `--lost` right the first time.

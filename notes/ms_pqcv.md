# ms_pqcv: Mississippi: Chickasaw County
state: Mississippi
region: ms
date: 2026-12-27
places: 22
file: data_ms_pqcv.py

## What this batch is
Twenty-two places in Chickasaw County: Okolona (the abandoned Okolona College, houses, churches, the courthouse, the downtown),
Houston, Houlka and one country church. Sources: the state inventory (map layer Hosted/Architecture, county code 017, 481 records;
record pages and survey photographs), the National Register forms for the Houston (dist/232), Okolona (dist/165) and Okolona College
(dist/173) districts, the Mississippi Heritage Trust's 10 Most Endangered list of 2007 and the Historical Marker Database. Pins were
looked at on Esri satellite pictures, the doubtful ones on USDA aerials of 2023 and 2025. NOT checked: anything on the ground, hours,
interiors, parking, present owners, whether the college campus can be seen from a public street, and what has been repaired at the
Chandler House since 2007. Red brick is unsettled (brick='?') for most Okolona buildings: no free photograph.

## Leads
Places read about and not added.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Witch Dance lookout tower, 1936 | south of Witch Dance on the Trace (33.95959, -88.91767) | State record 3465; aerials of 2021 and 2023 show the tower | The 2025 aerial shows machinery at its foot and no clear tower: may have been taken down |
| Houlka Creek bridge (#133), 1917 | 33.92955, -88.99218 | State record 3455; a long bridge stands there on the 2025 aerial | Whether it is the 1917 bridge or a later one |
| Houlka Masonic Hall | 200 Walker Street South, Houlka (34.03742, -89.02268) | State record 41679: cornerstone says dedicated 1911, building looks older | A photograph |
| James M. Brownlee House, 1848 | Sparta, Woodland vicinity (33.77762, -88.94919) | Greek Revival cottage with a recessed loggia, state record 3498; roof whole in 2025 | Whether it can be seen from a public road |
| Van Vleet Methodist Church | 1546 County Road 164 (33.98099, -88.90131) | State record 3466 dates it 1847; a church stands there | Whether this is the 1847 building |
| Craig House, about 1837 | 33.93442, -89.00550 | State record 3463 | No building visible on the aerial |
| Marby-Hodges House, 1910 | 109 South Gatlin Street, Okolona (34.00223, -88.74714) | Two-story, paired Ionic columns, district form | Hidden by trees; a photograph |
| Cottage of about 1850 | 209 North School Street, Okolona (34.00868, -88.75259) | Greek Revival, district form, record 3489 | Hidden by trees |
| St. Theresa's Catholic Church, about 1922 | 208 West Monroe Street, Okolona (34.00176, -88.74836) | Brick Gothic with a front tower, district form | A photograph |
| W. E. Scott Sr. House, about 1895 | 327 North Jackson Street, Houston (33.89871, -89.00048) | District form | Remodeled; plainer than Harmon Hall |
| Bynum Mounds | Natchez Trace Parkway, south of Houston | National Register 89000783 | Not researched: Native American category |

## Tips
- The state record server (www.apps.mdah.ms.gov) answered 403 after about 60 record pages in one sitting; it was left alone from then
  on. Read the map layer first and pick before opening records.
- tools/gaps.py could not count Mississippi (the Park Service map service answered 502); wiki_raw.py --rows gave the county's ten
  Register listings.
- State inventory records ending -X are gone buildings. Merchants and Farmers Bank (Okolona), Abbott Hall (the college) are among them.
- Commons holds "Main Street. Okolona, Miss." pictures that tools/oldview.py did not offer for downtown-okolona: a job for old views.

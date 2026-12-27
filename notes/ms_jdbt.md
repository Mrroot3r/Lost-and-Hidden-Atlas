# ms_jdbt: Mississippi: Prentiss County
state: Mississippi
region: ms
date: 2026-12-27
places: 17
file: data_ms_jdbt.py

## What this batch is
17 places in Prentiss County: downtown Booneville's brick stores, post office, depot, theatre and two churches, the
Cunningham House, the Burton schoolhouse, the Little Blackland church and two houses in the county's part of Baldwyn. Read
from the Mississippi historic resources inventory (record pages and survey photographs), the Downtown Booneville National
Register district form, the Historical Marker Database and MSGenWeb. Three have a Commons picture. Every pin was looked at
on the aerial. The courthouse and Masonic Hall were already on the map.
NOT checked: nothing on the ground; museum hours; whether the Von Theatre has been finished; present condition of the
storefronts (survey photographs are from 2009 to 2016); owners; the county's National Register count with tools/gaps.py
(the Park Service map service answered 502).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Pisgah School | near Jumpertown, MS (34.74388, -88.63700) | 1937 school in the state inventory; dated satellite pictures show the building whole in March 2023 and only its floor in September 2025 | What happened to it |
| Col. Richard Berry Smith House | 200 State St, Booneville, MS (34.65559, -88.56792) | Gothic Revival house of 1867, state inventory | An empty lot at the point on the September 2025 picture: moved or gone |
| William H. Jennings House | Highway 4, Booneville, MS (34.67429, -88.59614) | House of 1874, state inventory | The point is on US 45; whether it stands anywhere |
| George W. Patrick Sr. House | 507 Washington St, Booneville, MS (34.65788, -88.56838) | House of 1873, state inventory | A picture: a roof under trees at the point |
| Dr. Bynum (Reynolds) House | 700 Washington St, Booneville, MS (34.65845, -88.57180) | House of 1913, state inventory; a large house stands there | A picture or description |
| Former service station | Second and Church Streets, Booneville, MS (34.65655, -88.56658) | About 1930, state inventory; maybe the old Sinclair station in a 2017 Preservation in Mississippi article | A source that ties the article to this corner, a picture |
| Booneville Hardware Warehouse | 106 First St, Booneville, MS (34.65589, -88.56441) | Red brick, about 1923, district form, pictures in the state record | Not written up this time |
| Cross, Milton, Stanley and Price houses | Booneville, MS | Inventory records 2145902601, 25701, 25703, 25683; houses stand at the points | Pictures or descriptions |
| Jumpertown High School and New Site School | Jumpertown and New Site, MS | Built 1931 and 1923, inventory records 25729 and 25749 | Which building on each present campus is the old one |
| Marietta Springs | Marietta, MS (34.50281, -88.46051) | A Mississippi Landmark | A description of what is there |

## Tips
- Export PYTHONPATH for the clean-request helper in every shell call. One inventory record (the non-extant old Wheeler
  School) answered 403 to a request sent without it, and was not asked for again.
- The state inventory's downtown points in Booneville fall on the right buildings; several rural and house points are on
  lots that are now empty. Look at the newest dated picture before writing a house up from a name and a date.

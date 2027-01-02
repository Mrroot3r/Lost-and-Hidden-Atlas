# scott_ky_wxmj: Kentucky: Scott County
state: Kentucky
region: ky
date: 2027-01-02
places: 24
file: data_scott_ky_wxmj.py

## What this batch is
24 places in Scott County (Georgetown, Great Crossing, White Sulphur, Oxford, Sadieville and the Elkhorn farms), chosen from
the National Register listings the Atlas did not have (76 at the start). Facts come from the Park Service forms (tools/form.py),
Wikipedia, the Scott County Arts & Cultural Center's page, the Northern Kentucky Tribune and Preservation magazine. The Kentucky
survey layer was used only to find positions. Pins were checked on the state's 3-inch leaf-off aerial. 12 places have a
Commons photograph. Not checked: anything on the ground, interiors, museum and shop hours, whether the rural houses can be seen
from their roads, and whether the Lindsay-Trotter house was restored after 1978. Newton Craig's pin is on the house; the prisoners'
pen was not picked out. Weisenberger Mill stands on the Woodford County line.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Oxford Presbyterian Church | Oxford, KY (about 38.2701, -84.4966) | Brick church of 1892 by E. G. Muddiman (form 79001031) | Which building it is: a ground photo |
| Sadieville Rosenwald School | 714 Pike St, Sadieville (about 38.3912, -84.5337) | One-room frame school behind Mount Pleasant Baptist Church (form 13000566) | Which of the buildings there is the school |
| St. John's Catholic Church | East Main St, Georgetown (about 38.2096, -84.5555) | Brick late Gothic church of 1893 (form 78001396) | No church found at the survey point on the aerial |
| Longview; Julius Blackburn House | west of Georgetown | Listings 73000839 and 77000641; Longview 1819, Blackburn a 1799 stone house | Register and survey points are on open field and a pond |
| William Campbell House; Merritt Williams House | 38.2616, -84.6654; 38.1629, -84.6424 | Listings 84000415 and 79003551 | Open field at the point on the aerial: perhaps gone |
| Clifton (Leonidas Johnson), Dr. H. C. Herndon, Elkwood, Flournoy-Nutter, John M. Garth | Survey points match standing houses | Typed forms read | Left for a second batch |
| Johnston-Jacobs, Cantrill, McFarland, Stone-Grant houses | Georgetown | Typed forms; Commons photos of the first three | Left for a second batch |
| Thomson's Mill warehouse, Suggett farm district, New Zion district, Lane's Run and Miller's Run districts | around Georgetown | Forms read in part | Second batch |
| Stone quarters and houses of the 1983 listings (83002863 to 83002872, 83003818) | county | Short survey sheets, mostly scans | A readable description and a pin |

## Tips
- source/tools/setup.sh and so resync.sh fail on main at the topo copy ("Argument list too long"): copy topo with find, and data/lines.json and data/leads.json by hand.
- The Kentucky survey layer's points (SiteNo LIKE 'SC%') are far better than many Register points here.
- Kentucky's 3-inch leaf-off imagery: kygisserver.ky.gov/arcgis/rest/services/WGS84WM_Services/Ky_Imagery_Phase3_3IN_WGS84WM/MapServer/export (not wired into pincheck).

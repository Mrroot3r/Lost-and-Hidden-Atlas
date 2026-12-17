# warren_jvgx: Warren County, New York
state: New York
region: adk, wash
date: 2026-12-17
places: 12
file: data_warren_jvgx.py

## What this batch is
Twelve places in Warren County, New York, that the Atlas did not have: two Lake George wrecks in the state's underwater preserves (the 1758 radeau Land Tortoise and the 1906 motor launch Forward), Bloody Pond and the Colonel Ephraim Williams monument from the Battle of Lake George (1755), the head of the Glens Falls Feeder Canal at the Feeder Dam in Queensbury, three Glens Falls buildings (the Joubert and White buckboard works, St. Mary's Academy by Ralph Adams Cram, the Home for Aged Women), Edward Eggleston's Owl's Nest, Earl Woodward's stone house at Lake Luzerne, and the Church of St. Sacrement and the Gates Homestead at Bolton. Read from Wikipedia, the National Register records (form.py) and the Woodward Hall form, HMdb (with the web fetch tool), the Town of Queensbury's park and monument pages, the American Canal Society's Glens Falls Feeder sheet, the Feeder Canal Alliance, the Episcopal Diocese of Albany, Warren County's Bolton markers map and the History News Network. Not checked: the Department of Environmental Conservation's own preserve and diving-rule pages (the shell is refused and the web fetch tool is barred by the site's robots rules), so dive rules and season for the two wrecks are not given; Owl's Nest's present state and owner (the Register form is photographs only); service times at St. Sacrement; whether the Joubert and White, St. Mary's and Home for Aged Women brick is red (brick left '?'); which side of US 9 the Williams monument plot is on (HMdb gives both).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hague Baptist Church | Hague, NY 43.7466,-73.5003 (Register list point) | Listed 2020 (100005709) | No record, form or description could be read; the Park Service record and the state's copy were not found by number |
| Wiawaka bateaux (Sunken Fleet of 1758) | Lake George off Wiawaka, Register address restricted | Seven British and colonial bateaux scuttled 1758, found 1963-64, listed 1992 (Wikipedia) | Whether divers may visit and where, from the DEC preserve page |
| Cadet shipwreck | Lake George off Bolton | 1893 steam launch, 48 ft, in about 50 ft of water, found 1997, listed 2002 (Wikipedia, Warren County Bolton markers map) | Whether it is open to divers; position |
| Villa Marie Antoinette gate house | Huddle Bay, Bolton | Dr. William Gerard Beckers bought almost 100 acres in 1917 and built a villa and gate house; the gate house, stone retaining walls and other remnants remain (Warren County Bolton markers map) | Position, owner, a second source |
| Mohican Point | Bolton Landing 43.5510,-73.6569 | Listed 2025 (100012102) | Any description; no record by number |
| Liddle Warehouse | Glens Falls 43.3119,-73.6370 (Register list point, likely 1 km off like the other Glens Falls 1984 points) | Listed 2025 (100013065) | Any description |
| Glens Falls High School | 421-433 Glen Street, Glens Falls | 1905, architect Ephraim B. Potter (Register record 84003335) | Present use and state; a description |
| The Lake George Club | Diamond Point | Listed 2025 (100013266) | Any description; address restricted on the list |

## Tips
- Every Glens Falls point in Wikipedia's Register list for Warren County from the 1984 multiple listing is about a kilometre east of the real building (Joubert and White, St. Mary's, the Home for Aged Women); OpenStreetMap (nom.py) and the ArcGIS geocoder found the right buildings. The Ferguson Office and the armory already on the Atlas were pinned the same way.
- Register listings from 2020 on (reference numbers beginning 1000) have no Park Service record by number in form.py yet, and parks.ny.gov, livingplaces.com and dec.ny.gov are refused by the shell here; the web fetch tool is refused by dec.ny.gov's robots rules. HMdb, queensburyny.gov, americancanalsociety.org and feedercanal.org read only with the web fetch tool.
- form.py takes only a reference number here: `form.py NY "<name>"` answers "No Register list for ny".
- Cunningham House (84003258) is already inside the Hyde Collection entry (the Pruyn sisters' houses); do not add it again.

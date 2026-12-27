# ms_bfkp: Mississippi: Sharkey and Issaquena Counties
state: Mississippi
region: ms
date: 2026-12-27
places: 17
file: data_ms_bfkp.py

## What this batch is
Seventeen places in Sharkey and Issaquena Counties (Rolling Fork, Anguilla, Cary, Nitta Yuma, Onward, Mayersville and the country around them). Candidates came from the state inventory (MDAH map layer, county report and record pages) and National Register forms, with a few facts from HMdb, the Onward Store's own site and local history pages. Every pin was looked at on the June 2025 USDA aerial, which is after the March 2023 Rolling Fork tornado. The workspace smoke test passed on the build.

NOT checked: nothing was visited on the ground; owners; church service hours; whether Mont Helena's tours run now; parking (no place has a trailhead point). Goodman Memorial Methodist and Grace Methodist have no ground photograph, only the aerial. The McKinney store's roof looks patchy on the aerial. LiDAR tiles failed for the Onward Store, McKinney house, Front Street frame store and Graft Dairy silos, so those four pins rest on the aerial alone.

Mont Helena has no picture yet: Wikimedia Commons refused the preview of the one candidate ("Mont Helena mound.jpg", 1926) twice, so it is left for the pictures job.

Gone, so left out: Chapel of the Cross (destroyed in the March 2023 tornado), Marvin P. Moore House, Scott's Ice Plant, the former Panther Burn church, the Sago commissary, the old store near St. Paul's, the old Issaquena courthouse and jail, the McGraw & White store, and the Mayersville commercial buildings. Left out as post-war or modern: the 1957 Issaquena courthouse, the 1949 hospital and c. 1950 health center, and Union Chapel MB Church.

## Leads
Places read about or seen in the inventory and not added.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Montgomery House | Issaquena County, MS (32.75334, -90.93769) | State inventory: Mission style house | A view of it (hidden in trees), a date |
| Commercial building, 99 First Street North | Rolling Fork, MS (32.90718, -90.87946) | State inventory: c. 1904, came through the 2023 tornado, front remodeled | A ground photo of what old work shows |
| Cary cotton gin | Cary, MS (32.80879, -90.92327) | A long metal building on the aerial | A date, a ground photo |
| Mayersville Methodist Church (Holy Cross Episcopal) | Mayersville, MS | State inventory: 1887 | A position, whether it stands |
| St. Paul's Church | Issaquena County, MS (33.00402, -91.11011) | In a grove on the aerial | A view of the building |
| Octagonal barn | Issaquena County, MS | State inventory; its point (32.73246, -91.03539) falls on a road | A position, whether it stands |
| Richey Depot | MS (33.02997, -90.73294) | State inventory; the point is in woods | A view showing it stands |
| Esperanza | Issaquena County, MS (32.99788, -91.05160) | State inventory: c. 1830, remodeled 1980; a house stands there | A ground photo |
| Green Briar | Issaquena County, MS (32.98218, -91.07094) | State inventory: c. 1890 | A view of it |
| Riverdale | Issaquena County, MS | State inventory: c. 1870; the pin is in a field | A position, whether it stands |
| Woodland MB Church | Issaquena County, MS | State inventory | A date, a ground photo |
| Cary and Anguilla school buildings | Cary and Anguilla, MS | State inventory | Dates for the main buildings |
| Church beside Mont Helena | Rolling Fork, MS | A church there was mentioned as standing in 2011; Wikimedia Commons "Delta Church.jpg" (2010) shows a small white frame church with a cupola, titled "The Church at Mont Helena" | Not visible on the 2025 aerial: whether it still stands, a position, a date |
| Panther Burn elevator, section house and service station; Vickland gin | Sharkey and Issaquena Counties, MS | State inventory | Not checked at all |

## Tips
- MDAH record pages loaded normally. The county report (rpt.aspx, publicPropSearch, County=Sharkey or Issaquena) gives record ids and shades the gone ones.
- State inventory points can be well off: the Valley Park section house's Register position is about 180 m out, and the Anguilla Methodist point falls in the creek.
- HMdb's county search needs "Sharkey County", not "Sharkey".
- tools/choose.py holds one claim per workspace; claiming a second county needs the first .claim file moved aside and released afterwards.
- tools/gaps.py has no National Register list for Mississippi.

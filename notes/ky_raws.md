# ky_raws: Kentucky: Harrison County
state: Kentucky
region: ky
date: 2027-01-02
places: 17
file: data_ky_raws.py

## What this batch is
Seventeen places in Harrison County, mostly Cynthiana and the stone houses around Lair and Shawhan. Facts come from the
National Register records and forms (form.py; the 1982 stone house forms are handwritten scans, read as page images), the
parish history, Gardens to Gables, Cinema Treasures, LINK nky and Wikipedia. Pins start from the state survey points and
address points, were moved onto roofs on the state's bare-tree aerial, and were checked for standing on the newest dated
satellite pictures (2022 to October 2025). Eleven places have no picture. Not checked: anything on the ground, parking,
hours apart from the church's Sunday service, present owners, and whether the inside or outbuildings the 1970s and 1980s
forms describe survive. Wikipedia answered "too many requests" to the shell once, and its county list was read with the
web fetch tool instead.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| John Williams House | Cynthiana, KY (38.37196, -84.25975) | 1820s stone house, National Register 83002795; the 1982 form calls it the most complete Federal stone house in the state, empty then. The state aerial shows a rusty roof | Satellite pictures of 2023 to 2025 show only trees, so it may have fallen. Needs a ground look |
| Haviland House | off US 62 north of Cynthiana (38.42579, -84.26476) | Stone house, 83002787, used to store hay in 1982, stone kitchen already in ruins | Only newer buildings seen at the survey point |
| Stone House on Indian Creek | 38.41837, -84.27168 | Brick house of about 1810 with stone wings of about 1830, 83002794, empty in 1982 | Nothing but trees and a barn at the point |
| Samuel McMillan House | west of US 62 at KY 353 (38.33707, -84.36048) | Stone house of about 1790, 83002791, badly vandalised in 1982 | A bare field at the survey point |
| Confederate Monument | Battle Grove Cemetery, Cynthiana | Marble obelisk of 1869 among 47 graves, National Register 97000695; three pictures on Commons | Which spot in the cemetery it stands on |
| Old Cynthiana post office | Cynthiana | A Commons picture says built 1915, later a real estate office | Address, and a second source |
| Lewis Hunter Distillery ruins | Lair, KY | T. J. Megibben's distillery, closed 1973; abandonedonline.net says it can be seen from the road; new owners in 2023 | Where exactly it stands and what is left |
| Downtown churches, county jail, L&N depot; Leesburg's old main street | Cynthiana; Leesburg (38.295, -84.418) | State survey points only | A second source for each |

## Tips
- tools/ortho.py has no Kentucky imagery. The state's bare-tree service is kyraster.ky.gov/arcgis/rest/services/ImageServices/Ky_KYAPED_Imagery_WGS84WM/ImageServer/exportImage and it is very sharp, but older than the satellite pictures.
- Two houses (Smith, Handy) were still on the bare-tree aerial and gone by 2025: always run standing.py as well.
- Kentucky Register points for the Harrison County stone houses are often a kilometre or more off; the state survey (SiteNo LIKE 'HR%') is right.

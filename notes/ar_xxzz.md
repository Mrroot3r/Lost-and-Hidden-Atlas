# ar_xxzz: Arkansas: Conway and Perry Counties (Morrilton, Petit Jean, Perryville)
state: Arkansas
region: ar
date: 2026-12-28
places: 21
file: data_ar_xxzz.py

## What this batch is
21 places: 11 in Perry County and 10 in Conway County (not the city of Conway). Sources: National Register forms and records (tools/form.py), Encyclopedia of Arkansas, the Wikipedia county lists, the state's historic bridge list, the federal bridge inventory and the Petit Jean park brochure. Pins were put on buildings seen on dated aerials of 2022 to 2025. 17 have a picture. NOT checked: anything on the ground; opening days and hours (Morrilton museum, Perryville Legion building, Hollis store); parking except at the Cedar Falls trailhead; how to reach the Old Cherokee Road bridge and the 1909 Fourche bridge or who owns their banks; whether the Camp Ouachita grounds can be entered. Four have no picture: the Point Remove, Old Cherokee Road and 1909 Fourche bridges and the Elmwood mausoleum. The 1909 Fourche bridge and the Old Cherokee Road bridge rest mainly on the state bridge list and an aerial.

LEADS.md's row "Petit Jean State Park CCC works beyond the lodge" is kept: cabins and the Cedar Falls steps are added here, the rest of the CCC work is not.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bigelow Methodist Church | Bigelow, AR (34.99917, -92.63028) | Register listing | No building seen at the Register point; may be gone |
| Haydon Creek pony truss, 1910 | 2nd St, Perry, AR (35.04775, -92.79341) | State bridge list; seen standing | A picture and a second account |
| Perry Rock Island depot | Perry, AR (35.04904, -92.79413) | NR 100006027; Commons picture; building seen | No readable form; dates |
| Plumerville town jail | Plumerville, AR | A Commons file name says built about 1880 | A position and a source |
| Petit Jean water treatment building | Petit Jean State Park (near 35.12554, -92.92263) | 1992 Register form says abandoned | Which structure it is on the ground |
| Lake Bailey CCC shelter and bathhouse | Petit Jean State Park | CCC work | Not located |
| Chapel of the Transfiguration | Camp Mitchell, near 35.129, -92.856 | NR 100007356 | No form |
| Sims Hotel | Conway County, AR | NR 75000379 | Record has no text |
| Morrilton Male and Female College | Morrilton, AR | NR 79000436 | No form |
| Cypress Creek Bridge | Conway County, AR | NR 90000537 | Not located |
| Old Wire Road segment | near 35.2137, -92.8486 | Register listing | What there is to see |

## Tips
- The state preservation web map's bridge features (arcgis item e9040629adab4162bd21b7dde5a5702d) carry `geometry.points` in web mercator: that places unlisted and abandoned trusses.
- Register grid points here are mostly 1927 datum: add about 210 m north.
- The Petit Jean park brochure PDF (on arkansas.com) reads with tools/page.py and gives trail lengths.
- form.py's "removal" warnings for these counties were false (an unticked box).

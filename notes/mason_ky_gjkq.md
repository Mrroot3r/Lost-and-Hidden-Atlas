# mason_ky_gjkq: Kentucky: Mason County
state: Kentucky
region: ky
date: 2027-01-02
places: 21
file: data_mason_ky_gjkq.py

## What this batch is
Twenty-one places in Mason County, Kentucky: downtown Maysville (courthouse, churches, two theatres, the Cox Building, houses and rows, the 1931 bridge, the depot) and Minerva, Mays Lick, Helena and Dover. Sources: the National Register's records and forms (tools/form.py), the pages linked in each entry, and Wikimedia Commons for pictures (18 of the 21 have one; none for First Baptist, the Mays Lick Negro School or the Helena church). The Kentucky survey's map layer was used only to find points. Not checked: anything on the ground, most hours, owners and parking today, and whether the Helena church and the two Mays Lick schools are still in the use their forms describe. Wikipedia answered 429 to the shell, so its articles are linked but were not read. The downtown Maysville pins were then checked on Kentucky's 3-inch leaf-off aerial (kyraster.ky.gov, Ky_KYAPED_Phase3_3IN_WGS84WM) and against street addresses; Mechanics' Row moved onto its houses.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Stone Barn on Lee's Creek | Mays Lick, KY (38.532126, -83.829746) | About 1800, dry-stone, 45 feet square (Register 87000200) | Which roof on the aerial is the barn |
| Springhouse in Mays Lick | Mays Lick, KY (38.517902, -83.840956) | About 1800, stone (Register 87002052); a Commons picture exists | The pin: the survey shows two springhouses close together |
| Spring House at Flat Fork | KY 161 (38.496319, -83.829216) | Two-story stone springhouse (Register 87002051) | A roof that can be told apart |
| Woodlawn | KY 11 south of Maysville (38.589089, -83.765359) | About 1853, brick, Gothic bargeboards (Register 78001385); a roof shows in trees | A picture, and what can be seen from the road |
| Rust House | 7736 KY 11 (38.531701, -83.749994) | 1835, brick, L-shaped (Register 78001384); standing on a 2022 aerial | A picture |
| Richard Durrett House | 804 Clarks Run Road (38.622071, -83.826138) | About 1801, two front doors (Register 100002158) | The house under the trees |
| Tom Forman House | Washington (38.608052, -83.81638) | Stone, 1790 to 1800 (Register 87000170) | The house on the aerial |
| Point Au View | 721 Hillcrest Road, Maysville (38.647648, -83.776917) | 1855 (Register 85000015) | The house on the aerial |
| Newdigate-Reed, Richeson, Peers, Pogue houses | Maysville | Register 75000804, 94000733, 98001486, 05001322 | Pins and pictures |
| Milton Mills (Pelham), Ben Moran, Poague houses | rural Mason County | Register 87000148, 87000161, 87000210 | Standing check |
| West Fourth Street and West Second Street districts | Maysville | Register 74000896, 100001425; Commons shows a towered red brick house on West Second | Which houses, with names |
| Doctors' Row | West Third Street, Maysville | Eight houses across from Mechanics' Row (Register 75000803) | A pin and a picture |

## Tips
- Nominatim answered 629 to a script of one-a-second queries; tools/geo.py worked for every downtown Maysville address.
- The Kentucky survey layer (SiteNo LIKE 'MS%') gave far better points than the Register for Mason County.
- source/tools/setup.sh stops with "Argument list too long" at its copy of topo/*.webp; a patched copy outside the clone finished it.

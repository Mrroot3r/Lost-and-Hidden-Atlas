# obrien_ia_vswt: Iowa: O'Brien County
state: Iowa
region: ia
date: 2027-01-01
places: 13
file: data_obrien_ia_vswt.py

## What this batch is
Thirteen places in a county whose two National Register listings were already on the map: churches, a depot, two libraries,
a Carnegie library that was missing, two theatres, a cemetery chapel, downtown Sheldon and three steel truss bridges.
Sources: Iowa's survey of old buildings (INV_ID 71-), the county genealogy site (iagenweb.org/obrien, with the 1914 history),
church, city and theatre pages, the Carnegie Libraries in Iowa Project and the federal bridge inventory. Not checked: anything
on the ground, interiors, owners, parking apart from Covey Church. No free photograph was found for any place, so the stars
(all 2) rest on descriptions and the aerial, not on a look at each building.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hills Park WPA shelters | Sheldon, IA (43.19294, -95.85263) | Survey: stone, 1938 | Could not tell which structure on the aerial is the stone shelter |
| O'Brien County Jail | Primghar, IA, 240 1st St SE | Survey: brick, 1927 | Which building it is, and whether it still stands |
| Paullina Public Library (Frothingham Free) | Paullina, IA, 127 S Main | Survey: 1907; 1914 history: Fred Frothingham bequest | Library is now on Mickley St; whether the old building stands |
| Sheldon Bank Building | Sheldon, IA, 9th St | Survey: stone, 1888 | Which downtown front it is |
| Sanborn Masonic Temple | Sanborn, IA, Main and 3rd | Town history: built 1925-26 | Which corner, and whether it stands |
| Sanborn Opera House | Sanborn, IA | Town history: 1905, stucco front 1932 | Address and whether it stands |
| Calumet town hall | Calumet, IA, north side of Main | 1914 history: built 1889-90, $4,000 | Whether it stands |
| Murray Creek bridge 258680 | 42.95877, -95.46663 | Inventory and survey: 1907 truss | No truss visible on the aerial |
| Trestle Park | 2950 Tanager Ave, near Hartley | County development page: a picnic park recalling rail days | What there is old |
| Friends (Quaker) community, Mapleside | near 4468 Silver Ave, Paullina | County site: school closed 1923 | Whether an old meetinghouse stands |

## Tips
- tools/choose.py refuses a county with no Register gaps (the Register spells it "O Brien"); the claim line was added to the claims branch by hand.
- Survey points in Paullina and Sanborn can be 250 m off; tools/geo.py address points and OpenStreetMap names hit.
- Germantown's church is the dark roof north of 480th Street, not the white building at its mailing address.
- nwestiowa.com answered 429 and belltimescourier.com 403 (both left alone); iowabackroads.com answered 500.

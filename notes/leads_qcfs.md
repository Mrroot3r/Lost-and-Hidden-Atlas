# leads_qcfs: Leads settled: a Cades Cove church, a potato museum depot, a Wisconsin mill, a round barn ruin and a canal lock
state: Idaho, Kansas, Ohio, Tennessee, Wisconsin
region: id, ks, oh, tn, wi
date: 2026-12-24
places: 5
file: data_leads_qcfs.py

## What this batch is
A scheduled leads run: 16 leads handed out by `tools/leadq.py next 16`, all 16 settled or put back. Outcomes: 5 added, 0 on the map already, 3 gone, 2 dropped, 5 nosource, 1 later, 0 not reached.

Added: the Primitive Baptist Church of 1887 in Cades Cove (National Park Service place page, the park's Cades Cove page, the Cades Cove Historic District form 77000111); the Blackfoot Railway Depot of 1912-13, now the Idaho Potato Museum (form 74000731, Wikipedia); the J. & C. Wipf Mills at Iola, Wisconsin (form 87002108); the roofless ring of the Thompson-Wohlschlegel Round Barn near Harper, Kansas (form 85000315, Wikipedia, and the 2024 Kansas state aerial, which shows the ring and its two silos without a roof; delisted in 2020); and Miami and Erie Canal Lock 17 with the 1895 canal superintendent's office in Carillon Historical Park, Dayton (HMdb markers 173744 and 173746). Every pin was looked at on the aerial; the barn pin was moved onto the ruin.

Not checked: the Great Smoky Mountains parking-tag page (503); the Idaho Potato Museum's hours (its site answered 403, so `hours='?'`); Carillon Historical Park's hours and admission (Dayton History's pages are drawn by script and read as 83 characters, so `hours='?'`); whether the Wipf mill still opens as a museum (it did in 1987; the Iola Historical Society's site lists only its depot museum); how much of the Harper barn ruin shows from County Road 1485 (it is on a private farm, about 110 m from the road, `acc='view'`). The Blackfoot depot's dates (begun October 1912, completed for use August 15, 1913, from the form) come out "Seems impossible" at Pocatello; the form's sentence was read twice and both dates are this building's.

Closed without a place: Galveston North Jetty light (gone: the Lighthouse Directory says nothing remains); Belle Hall Covered Bridge (gone: collapsed under snow January 1999, Wikipedia); Gray Towers at Woodbury (gone: burned May 21, 1968, Preserve Woodbury part three); Keswick round building (dropped: a private plantation, no source read says it can be seen); the 1901 Northport school cut into three houses (dropped: ordinary houses); Hannah Ward Bridge (nosource: no position anywhere); Dr. Gulley's office at Furman (nosource: one line in the 1999 district form, no position, the village is on the map as `furman-village-al`); the Newbern town bell (nosource: the 1964 marker places it only "500 feet south"); the Centre Theatre in West Huntsville (nosource: a two-line inventory entry with two street numbers, nothing on its present use); the Gadsden churches (nosource: four congregation names with no building). Later: Daniel Pratt's farm gin (prattvilleal.gov answered 403).

Hesitations: the Harper barn is a ruin on a private farm that may show little from the road; it was kept because the aerial plainly shows the ring and the Register form is full. The Centre Theatre was closed as nosource rather than added: it is about 1945, plain Art Deco, and nothing says what it is now.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Cades Cove Methodist Church, Missionary Baptist Church, John Oliver Cabin, Cable Mill | Cades Cove, Great Smoky Mountains NP | Described in the Cades Cove Historic District form (77000111); the Atlas had nothing in the cove before this batch | A session to write them up from the form and the Park Service's place pages |

## Tips
- `tools/leadq.py done` refuses any reason with "500" in it (read as an HTTP 500), even "500 feet": write the number out.
- The Park Service's `nps.gov/places/<name>.htm` pages read well with `page.py` when the park's own `planyourvisit` pages answer 503.

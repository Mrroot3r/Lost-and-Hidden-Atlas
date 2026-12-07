# leads_xsea: Leads: West Yellowstone, Andrewsville, Ancho
state: Delaware, Montana, New Mexico
region: de, mt, nm
date: 2026-12-07
places: 3
file: data_leads_xsea.py

## What this batch is
A scheduled leads session from the queue (`leadq.py next 16`). Sixteen leads were handed out; the count is below. Added: the Union Pacific water tower at West Yellowstone (Destination Yellowstone's industrial-buildings page, the Museum of the Yellowstone's district page, Wikipedia's district article), Bethel Methodist Protestant Church at Andrewsville, Delaware (Wikipedia and the National Register record 98001093; the form itself is a scan with no readable text), and the ghost town of Ancho, New Mexico (Wikipedia, New Mexico Tourism, Legends of America; their dates for the brick plant differ, both given, conf mixed). Pages were read with `page.py`, `wiki_raw.py` and `form.py`. Not checked: anything on the ground, who owns the water tower, whether Bethel still holds services, hours (none of the three is open to go into). Three pins mark only an area: the water tower pin is the district's Wikipedia point (the tower could not be picked out on the aerial; Commons photos of it are taken about 220 m from the pin); the Bethel pin was moved from a wood lot to the three-way junction the Register names, where the church could not be told among the buildings; the Ancho pin is the hamlet's Wikipedia point. Brick: the tower is a steel tank (no brick, from the Commons photograph); the other two not checked.

Count of the 16: added 3, onmap 2 (Souris Swinging Bridge, Poste de traite du Lac-aux-Allumettes), gone 6 (Hotel Baltimore in Kansas City, razed 1939; Portland's Pantages, demolished 1929; Bath Avenue School in Galveston, site now a supermarket; Green Island railroad shops, burned 2011; Bridgeport's First Congregational (North) Church, demolished after the 1916 merger, successor already on the map), dropped 1 (Cooper's Cave, a natural feature), nosource 3 (Kalamazoo College, no building named; Somerlid Elementary, Pueblo, no history found; Bloomingdale Asylum at White Plains, nothing says which 1894 buildings stand), later 2 (Father Mathew building in Lynn: the Massachusetts Historical Commission's Lynn town report answered 404; Morton Street School in Newark: the district's history page answered 403). None left untouched.

Where I hesitated: Bridgeport's First Congregational was closed as gone with "c1916" for the loss: the source says the old North Church was demolished when the merged church planned to rebuild on its site, without a year. Morton Street School is probably worth adding once a second source shows it still stands (a 2020 aerial shows a large building with a broken roof at 75 Morton Street). Moving the Bethel pin 285 m rests on the Register's "junction of DE 61, DE 114 and DE 304".

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Morton Street School | 75 Morton Street, Newark, NJ (40.73281, -74.18535, address point) | A 2019 blog (tfpnj.blogspot.com): rebuilt 1898, 1908 addition by Ernest Guilbert built by E. M. Waldron Co., closed, 2018 appraisal advised demolition; district facilities database lists it Offline, 99,902 sq ft | A second source and whether it still stands; npshpc.org answered 403 |

## Tips
- page.py on npshpc.org (Newark Public Schools history) answers 403 with no readable archived copy.
- The Massachusetts Historical Commission town reports at sec.state.ma.us/divisions/mhc/preservation/survey/town-reports/ answered 404 for Lynn (lyn.pdf); they may have moved.
- photo_find.py's candidate list prints how far each Commons photo was taken from the pin: for a structure the aerial cannot show (a water tower), that distance hints where it is, though it is the camera's place, not the tower's.

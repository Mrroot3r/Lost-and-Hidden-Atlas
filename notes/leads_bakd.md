# leads_bakd: Leads finished: Paducah, Louisville, Billings, Derby VT, Oneida Lake NY and Denali
state: Alaska, Kentucky, Montana, New York, Vermont
region: ak, cny, ky, mt, vtn
date: 2026-12-04
places: 6
file: data_leads_bakd.py

## What this batch is
A scheduled leads session (`leadq.py next 12`). Of the twelve leads: 6 added, 0 onmap, 1 gone, 0 dropped, 4 nosource, 1 later. Added: the 1938 Federal Building and U.S. Courthouse in Paducah (GSA's 2023 prospectus), the Fort Nelson Building in Louisville, now Michter's distillery (1974 West Main Street Register form, OnMilwaukee, the Filson Historical Society), the Kate Fratt Memorial Parochial School in Billings, now condominiums (Historic Montana, KTVQ), Derby Academy's 1840 Old North Hall, the Derby Historical Society museum (the town's page, Clio, HMdb), the 1824 Oneida Lake Congregational Church (Park Service record for the address, Wikipedia), and Sanctuary River Patrol Cabin No. 31 in Denali (Wikipedia, the park's visiting page). Gone: the Burns Theatre, Colorado Springs (razed 1973, Colorado Springs Pioneers Museum). Nosource: the Galveston Elks Club, Atlantic City Hospital, "The Van Winkle" in Parkersburg (no source says which building the videos meant, or what of the 1907 hospital is left) and the Morning Mine compressor foundations at Mullan, Idaho (no written source or owner). Later: the Crandall Marine Railway (the steamboat company's dry-dock page answered 530). Pins are address points or Wikipedia's coordinate, each looked at on the aerial; none checked on the ground. Hours not checked for the Oneida Lake church (no page of its own found) or Michter's (its Fort Nelson page answered 404), so both are view-only. Red brick for the Paducah courthouse from a Library of Congress photograph. Where I hesitated: Fort Nelson's date (the Register form says 1890, others the 1870s or 1880s; both given, `conf='mixed'`); Derby Academy (the 1990 marker says the early building was replaced by a brick one in 1957, while Clio and the society say the museum is the 1840 hall; the entry says both); the Fratt lead named two listings, and only the school was added (the Fratt-Link House is a private home on Clark Avenue with no number found); the Denali lead covered sixteen cabins, and only Sanctuary River, on the park road, was added; whether the buses stop there was not checked.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fratt-Link House | Clark Avenue, Billings, MT (Register list 45.7801, -108.5201; listing 100005777) | Historic Montana: 1899 Queen Anne house of David and Kate Fratt, moved in 1922 by the architect John G. Link to its present Westside lot; private home | The street number, and whether a private house belongs on the map |

## Tips
- The Park Service record that `form.py` prints often has the street address when Wikipedia's list has no coordinate ("no coordinates" for the Oneida Lake church was not address-restricted): `geo.py` on that address placed it at once.
- Denali patrol cabins: Wikipedia's Denali Borough Register list gives a coordinate for each of the sixteen; Igloo Creek No. 25 and Upper/Lower Toklat sit by the park road too, if a later session wants more.

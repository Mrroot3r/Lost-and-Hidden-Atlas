# stl_gjim: St. Lawrence County, New York
state: New York
region: nny
date: 2026-12-17
places: 14
file: data_stl_gjim.py

## What this batch is
Fourteen National Register places in St. Lawrence County that the Atlas did not have. Ogdensburg: Isaac Perry's 1898 sandstone armory on Elizabeth Street, Horatio Nelson White's 1858 Gothic Revival Arsenal on Lafayette Street, the 1868 limestone Oswegatchie pumping station with its four corner towers, Mullett's 1867-1870 post office and courthouse (called the oldest working post office in the state), the public library in the old Rosseel mansion in Library Park, the marble-fronted Acker and Evans office (the Ogdensburg Bank of about 1830) and the blue-limestone Judge John Fine house. Heuvelton: Pickens Hall, the 1858 stone general store with a restored opera house upstairs. Canton: the Silas Wright House (St. Lawrence County Historical Association museum, hours from its own page) and Richardson Hall, St. Lawrence University's first building. Potsdam: Bayside Cemetery and its 1901 red sandstone gatehouse, the 1901 Clarkson office building, the Market Street district. Lisbon: the 1889 barn-like town hall. Sources: Wikipedia through `wiki_raw.py`, the Park Service records through `form.py` (every form was a placeholder; the 2018 and 2024 listings have no record), the Historical Marker Database lists round Ogdensburg, Canton, Potsdam and Heuvelton (read with the web fetch tool; the shell is refused) and the historical association's pages. Not checked: nothing on the ground; brick colour and interiors for most; hours for the library, the post office and Pickens Hall; the present use of both Ogdensburg armories (Wikipedia's Arsenal article says a Guard battalion occupies it, which may belong to the newer armory, so that entry is marked mixed). Pins for the Acker and Evans office, the Arsenal and the Clarkson office building did not land on a building that could be told for certain (pin notes).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| First Baptist Church of Ogdensburg Complex | Ogdensburg, NY | Register listing SG100002466: stone church built over 50 years in the 19th century, the city's oldest congregation (Wikipedia list note) | No Park Service record; state's copy not reachable; position and description |
| St. Lawrence County Government Complex (courthouse) | Canton, NY | Register listing 100010267 (2024), list point 44.5991, -75.1697 | No record or form read; dates, architect, what is in the complex |
| Brick Chapel Church and Cemetery | Canton, NY | 1858 brick Methodist church on an ashlar limestone base, square bell tower, cemetery from 1809 (Wikipedia, Register 05001461) | Position: the Wikipedia point (44.56, -75.11611) is in woods; OpenStreetMap has no match |
| Jonathan Wallace House | Potsdam, NY | 1828 Federal house of red Potsdam sandstone laid slab-and-binder, rear wing about 1846, private (Wikipedia, Register 03000028) | Position: the Wikipedia point falls on a commercial building |
| Canton Town Hall and opera house | Canton, NY | HMdb marker: built 1878-1879, opera house upstairs, destroyed by fire in 1962 | Gone; only a marker |
| Ogdensburg Armory and Arsenal, present use | Ogdensburg, NY | Both standing on the aerial | Which one the Guard uses now |

## Tips
- The shell is refused by hmdb.org (403), slcha.org, heuveltonhistory.org, livingplaces.com and parks.ny.gov here; the web fetch tool read HMdb nearby lists and slcha.org. The HMdb nearby list round Ogdensburg mixes in Prescott, Ontario markers across the river.
- Nominatim began refusing (HTTP 629) after two names when three helpers ran side by side; a 20-second pause let three more through.
- The Register list's Wikipedia point for Pickens Hall is about 200 m north of the building; OpenStreetMap has it at 83 North State Street.

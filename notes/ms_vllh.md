# ms_vllh: Walthall County, Mississippi
state: Mississippi
region: ms
date: 2026-12-27
places: 10
file: data_ms_vllh.py

## What this batch is
Ten places around Tylertown: China Grove Methodist Church, the Collins House, the depot, Mt. Moriah School, the Walthall
County Training School, the Simmons House at Mesa, the old Walthall Hotel, the post office and its 1941 mural, the
Methodist church and Founders Cemetery. A thin county: the state inventory holds only 109 records, many of them gone.
Read: the state inventory record pages, five Register nomination forms, HMdb marker pages and their photographs, the
Walthall County Chamber of Commerce pages and 2026 town guide, and the 2025 USDA aerial. Three places have a Commons
picture. NOT checked: nothing was visited; owners, hours and service times; whether the café in the town guide is inside
the depot; the Methodist church has no ground photograph and its date rests on the state record alone. The Park
Service's Register map answered 502, so tools/gaps.py could not count the county (the Register list on Wikipedia has six
rows, all of them on the Atlas with this batch).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Former Baptist church | Tyler and Broad streets, Tylertown, MS (31.1197, -90.1404) | State inventory 20861: "(Old) Baptist Church", c. 1920, Neoclassical | A ground view: several buildings stand on that corner and none could be picked out from the air |
| C. W. Hinson House | 720 Tyler Avenue, Tylertown, MS (31.12515, -90.14391) | State inventory 102250: c. 1904, Colonial Revival, one story; a house shows from the air | A ground photograph or a second source |
| House, 711 Church Street | Tylertown, MS (31.12142, -90.13851) | State inventory 20859: c. 1890, Queen Anne | Trees hide the building from the air; a ground view |
| Lampton Brothers Warehouse | 110 Franklinton Street, Tylertown, MS | State inventory 20867: c. 1903 | Which building it is: the inventory point is on a house and the address lookup is downtown |
| Honea Motor Company Building | Beulah Avenue, Tylertown, MS | State inventory 37626, no date | A date, an address and a picture |
| House, 210 New Zion Road | near New Zion, Walthall County, MS | State inventory 35303: c. 1880 | The record's point is in woods; a house about 70 m northwest of the address point is not confirmed to be it |
| Aiken Luter House | Akin Luter Road, Walthall County, MS (31.21471, -90.1635) | State inventory 21343, no date | Only woods at the point |
| Tylertown school gymnasium | 705 Broad Street, Tylertown, MS (31.11915, -90.13856) | State inventory 35261: 1938; standing from the air | Plain school building; needs a picture that shows something to see |
| Fernwood, Columbia and Gulf depot | beside the Tylertown depot, MS | The depot plaque says "next door, 1906"; MDAH holds a 1976 postcard of it | Whether it still stands, and which building it is |

## Tips
- For this county the Chamber of Commerce site (walthallchamber.com) has the only pictures of the old hotel.
- The state inventory's points here are often 100 to 600 m off; the street-address lookup was closer for houses.
- tools/photo_find.py found Commons pictures under its login while plain Commons API calls were refused (429).

# wy_shqn: Wyoming: Sheridan County
state: Wyoming
region: wy
date: 2026-12-01
places: 11
file: data_wy_shqn.py

## What this batch is
Eleven places in Sheridan County, Wyoming, taken by `choose.py --thinnest` (Wyoming had 99 places before, 110 after): two Sheridan churches (St. Peter's Episcopal with its Connick glass, First Congregational), the Mount View house, Big Horn's Johnson Street false fronts and Odd Fellows Hall, the Clearmont jail, Dayton's Mercantile and WPA Community Hall, the Quarter Circle A Ranch (Brinton Museum), the Big Red ranch house at Ucross, and two early truss bridges (Arvada, Kooi). Sources read: the Park Service records and registration forms (`form.py`; the 2023 listings have only a placeholder at the Park Service, so First Congregational was read from the state's copy on wyoshpo.wyo.gov), Wikipedia raw text, SAH Archipedia, WyoFile, Historic Wyoming. Hours for the Brinton Museum and Ucross came from search-result text quoting the managers' pages, not from the pages (they would not open); the Dayton Mercantile's hours were not found on its own page, so `hours='?'`. Not checked: interiors, whether the two bridges still carry traffic, who owns Mount View now, ordinary Sunday service times of the two churches. Three pins were moved (Mount View 80 m, Quarter Circle A 600 m, Big Red 60 m); St. Peter's pin is on its block, not picked out on the roof. Brick colour was not settled for St. Peter's and the two ranches (`'?'`).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sheridan Flouring Mills | Sheridan, WY (44.7742, -106.9417) | Register 97001533, mill built 1920-21, now an inn complex | The form is a scan with no text, no other source read |
| Stephen George Homestead | Sheridan, WY | Register 100008514, 1881 log cabin, English barn | 2023 listing; form is a placeholder; no article |
| The Stone House | Wyarno, WY (44.7915, -106.6906) | Register 100008015, 1898 ranch house | Same: no readable form |
| Sheridan County Fairgrounds Historic District | Sheridan, WY (44.8031, -106.9812) | Register 11000533, six buildings 1923-1950 | Form read but not written up |
| Schunk Lodge | Big Horn vicinity, WY | Register 100001955, 1910 dude-ranch cabin on national forest | Form read, location restricted |
| Fort Mackenzie | Sheridan, WY (44.8283, -106.9838) | Register 81000612, 1898 army post, now a VA campus | Public access not checked |

## Tips
- Wikipedia's coordinates for ranch complexes can be hundreds of metres off (Quarter Circle A fell in a field 600 m away); `nom.py "<museum name>"` and `geo.py "<street address>"` gave the right point at once.
- `gaps.py` listed a wrong coordinate for First Congregational Church (it was 10 km off); Wikipedia's was right.
- The Commons "by name only" distance for pictures can be off by kilometres when the photo was geotagged badly (Dayton hall, Arvada bridge); the pin sheet decided it.

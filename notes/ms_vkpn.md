# ms_vkpn: Mississippi: Natchez houses, a stone schoolhouse, Brandon and Starkville
state: Mississippi
region: ms
date: 2026-11-30
places: 5
file: data_ms_vkpn.py

## What this batch is
Five places in Mississippi (87 before, 92 after), claimed with `choose.py --thinnest`: Auburn and Linden in Natchez, Temple B'nai Israel in Natchez, the Rankin County Courthouse in Brandon and the Hotel Chester (Stark Hotel) in Starkville. Sources: Wikipedia as raw text, National Register records and forms, and a web search for visiting details. Not checked: hours (none read from the managing bodies' own pages; Auburn, Linden and the Temple say to call), what survives inside Linden and the Hotel Chester, present use and ownership of the Hotel Chester, and parking for all five. Auburn's pin was moved onto the large white house beside the Register point on the aerial. The batch is small: two pins did not survive the aerial check (below), and the session ended early.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Monmouth | Natchez, Adams County (Wikipedia 31.5533,-91.38684; Register 31.56072,-91.38623) | 1818 brick house, stuccoed and given a Greek Revival portico by John Quitman in 1853; National Historic Landmark 1988; now an inn (Wikipedia: tours daily at 10 a.m. and 2 p.m.) | Both published points fall on ordinary houses or woods, and the geocoder's address hit for 36 Melrose-Montebello Parkway fell on a road in woods; a pin on the real house |
| Hebron Academy (Rock Hill School) | south of Brandon on MS 18, Rankin County (Wikipedia 32.23028,-89.94333) | 1860-61 one-room coursed-rubble stone school by John Yost, NR 1978 (form read in full); WPA made it a recreation building in 1934 | The point is in woods with nothing visible on aerial or LiDAR; current owner and whether it still stands |
| John M. Stone Cotton Mill | Gillespie St., Starkville (33.45734,-88.80255) | 1902 mill, later the university's physical plant, reopened in 2015 as an event centre (Wikipedia) | A source on what survives and on access |
| Starkville Register listings | Oktibbeha County: Montgomery Hall, Lampkin-Owens House, Magruder-Newsom House, The Cedars, Greensboro Street district | Listed on the Register | No form read |
| Natchez houses | Adams County: Texada Tavern, D'Evereux, Monteigne, Routhland, Cliffs and the rest of the 87 listings | Listed on the Register | No form read |

## Tips
- The workspace tools folder went stale after `resync.sh` ("kept 42 files" were older copies from `setup.sh`), and `all.sh` then failed with "N() got an unexpected keyword argument 'arch'". Back up your own data and pics files, re-run `setup.sh`, copy them back.
- `tools/app_smoke.js` is the Android app's test and needs `android-app/www` served on port 8772; the web build's smoke test is `tools/smoke.js` (serve `dist/web`).
- The ArcGIS geocoder gave a plausible-looking StreetAddress hit for Auburn and Monmouth that was wrong by a field or a road; look at the aerial before trusting it.

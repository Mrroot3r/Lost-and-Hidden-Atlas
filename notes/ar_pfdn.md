# ar_pfdn: Arkansas: Yellville, Marshall and Jonesboro, a first scatter
state: Arkansas
region: ar
date: 2026-11-30
places: 14
file: data_ar_pfdn.py

## What this batch is
Fourteen standing places in three counties, drawn because Arkansas had the fewest places on the map: Marion County (Yellville: the Cowdrey House, Layton Building, J. C. Berry's store and the American Legion log hut; the Pyatt railroad tunnel), Searcy County (the 1889 courthouse and 1902 jail at Marshall, the Henley Hotel at St. Joe, Mays General Store at Gilbert, the Willmering tourist cabins at Silver Hill, the stone depot at Leslie) and Craighead County (Frierson House and Bell House at Jonesboro, the First National Bank at Monette). Sources were the Park Service's records and nomination forms (tools/form.py) and Wikipedia (tools/wiki_raw.py); Searcy County listings mostly have no article, so several entries rest on the Wikipedia summary alone. Not checked: any hours, owners, present use or interiors, and parking on the ground. Pins: nine sit on a building on the aerial; the jail, the Henley Hotel, the Willmering cabins, the Monette bank and the Pyatt tunnel are marked as area pins, with the reason in each pin note. Brick is '?' for Mays, the Leslie depot, and the Monette bank, because no source gave the colour. The Pyatt tunnel is on a railroad that still runs freight at the Cotter tunnel; whether Pyatt does too was not checked. A fifteenth place, the Home Ice Company at Jonesboro, was dropped: Wikipedia says it was demolished in 2021 and delisted in 2022.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Marion County Courthouse | Yellville, AR (36.22579, -92.68216) | Art Deco courthouse of 1943-44, listed 1994 (94000471), architect Tom Eads per the Park Service | Left out as mid-century style; add if the owner wants it |
| Cotter Tunnel | Cotter, AR (36.27539, -92.54650) | 1,034 ft rail tunnel of 1903-04 on the active line (Wikipedia) | A pin check and a public viewing point |
| St. Joe Missouri and North Arkansas Depot | St. Joe, AR (36.02977, -92.80260) | Wood-frame depot, Plain Traditional, listed 1993 (93000988) | Its build date was not found in the form text read |
| Leslie Commercial Historic District | Leslie, AR (35.82925, -92.56005) | 18 buildings, 1905 to 1967 (100001257) | Choose the best buildings and read the form |
| Snowball Gymnasium and Oak Hill School House | Snowball and Marshall, AR | Searcy County listings of 2017-2019 | Sources and exact positions not read |

## Tips
- The Searcy County Register points for the jail and the Henley Hotel disagree with Wikipedia and the address lookup by 30 to 300 m; a session that goes back should check them on the ground or with a street-level picture.
- A scan of the Register's own forms is slow for old listings with a messy text layer; the Park Service record plus Wikipedia is enough for a thin entry, and Wikipedia's article for a listing says at once if it has been demolished (the Home Ice Company had been).
- After resync.sh, the workspace kept stale copies of other sessions' data files (data_b.py without the arch field) and all.sh failed; copying every changed file from the clone's source/ over the workspace's fixed it.

# Batch mt_bkdw: Montana (Billings, Missoula, Kalispell, lookout country)

## What this batch is
Eleven places from the National Register of Historic Places lists for Yellowstone, Missoula and Flathead counties, none of them on the map before: three railroad depots, a Missoula church, three Billings buildings, a one-room brick school, a Forest Service remount depot, a log stage station and a log fire lookout. Facts come from the Park Service records and nomination forms (opened with tools/form.py), Wikipedia (read with wiki_raw.py), the Forest Service's Ninemile page and web-search results quoting a city walking tour. Pins were checked on the aerial; the Northern Pacific depot (60 m) and the Ninemile compound (100 m) were moved onto the buildings. Pictures were chosen with photo_find.py. Not checked: whether the Antelope Stage Station still stands (the form dates from 1983), current use and hours of the Billings library museum, the Yegen house, Fire House No. 2, both Missoula depots, St. Francis Xavier's Mass times, the Kalispell depot's hours, and how to reach Hornet Lookout and how to book it. St. Francis Xavier, the Milwaukee depot's brick colour is from a Commons photograph; Missoula's Northern Pacific depot colour is from Wikipedia ("beige").

## Leads not finished
| Place | Where | What is missing |
|---|---|---|
| Hotel Norden | Kalispell (94000892) | Form is 1990s; current use (it was a hospital/hotel) not found |
| Kalispell Flour Mill concrete tanks | Kalispell (94000896) | Whether the six 1909 concrete tanks still stand |
| St. Richard's Church | near Columbia Falls (80002414) | 1980 form says brick Gothic church with coloured glass, being converted to an office; current state not found |
| Missoula downtown listings (Brunswick, Florence, Wilma etc.) | Missoula | Not started; many left in the county |

## Tips for the next session
- Montana still has Flathead (139 listings left, Kalispell's historic district houses) and Missoula's downtown blocks; Yellowstone's Billings downtown has many.
- Several Register forms from the 1980s are only photo sheets; Wikipedia pages exist for some, and web search gives the manager's page.
- After tools/resync.sh a workspace kept 42 stale tool files and the build then failed with "N() got an unexpected keyword argument 'arch'"; the fix was a fresh setup.sh and copying back only the new data and pics files. The first publish.sh had already staged those stale files in the clone, so a reset of the clone was needed.

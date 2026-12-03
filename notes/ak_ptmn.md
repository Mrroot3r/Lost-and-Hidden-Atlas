# ak_ptmn: Alaska: Ketchikan to Akutan
state: Alaska
region: ak
date: 2026-12-03
places: 16
file: data_ak_ptmn.py

## What this batch is
Sixteen National Register listings the Atlas did not have, spread across Alaska (the thinnest region, 108 places before): Ketchikan and Saxman (Totem Bight, Saxman Totem Park, Chief Kashakes House, Guard Island Light), Cordova (Cape Hinchinbrook Light, St. Michael the Archangel Church), Seward (Fort McGilvray), the Matanuska valley (Palmer and Wasilla depots, Knik Museum), Fairbanks (Wickersham House, SS Nenana, the Harding railroad car in Pioneer Park), the Yukon (Woodchopper Roadhouse) and the Aleutians (Belkofski church, Akutan chapel). Facts come from the Park Service records and forms (tools/form.py), Wikipedia (tools/wiki_raw.py) and the Alaska State Parks pages for Totem Bight and Caines Head. Not checked: hours for almost every place (the managing pages for Knik, Pioneer Park, Saxman and the Cordova church were not read), owners of the remote sites, what stands at Belkofski, and any condition on the ground. Eight pins mark only an area (aerial showed no building, cloud or forest): Totem Bight, Saxman Totem Park, Cape Hinchinbrook, Woodchopper Roadhouse, Belkofski, Fort McGilvray, Wickersham House. Cape St. Elias Light turned out to be on the Atlas already (batch ak_zhvm) although tools/gaps.py still listed it.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sts. Peter and Paul Church | St. Paul Island, AK (57.1209, -170.2809) | Register 80000744, built 1907, form says condition excellent | The map bounds stop short of the Pribilofs, so check.py refuses the pin; needs maxBounds widened in app.js |
| Dutch Harbor Naval Operating Base and Fort Mears | Unalaska, AK (53.8985, -166.5307, Register 85002733) | No Wikipedia article under that title | Source read; bounds may also exclude it |
| Bettles Lodge, Sourdough Inn site, Old Mission House | Bettles and Fort Yukon, AK | Register 97000401, 97001585, 78000539 | Sources beyond Wikipedia; Sourdough Inn may be gone |
| Palmer colony farms (Puhl, Herried, Berry, Campbell houses) | Palmer, AK | Register 91000777 to 91000779, 13000129 | Not read |

## Tips
- tools/gaps.py listed Cape St. Elias Light although ak_zhvm had it: grep the data files for each name before writing.
- check.py stops on pins outside the map bounds: the Pribilof and far western Aleutian listings need an app change first.
- The Register list point for Cape Hinchinbrook is 30 km off; trust Wikipedia's coordinates there.
- Alaska State Parks pages are at dnr.alaska.gov/parks/aspunits/<region>/<name>.htm; guessed names often 404, a web search finds the right one.

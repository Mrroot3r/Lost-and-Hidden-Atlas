# nv_cvfk: Nevada: a courthouse, schools, a dam, depots, a roadside store and a Strip chapel
state: Nevada
region: nv
date: 2026-12-02
places: 9
file: data_nv_cvfk.py

## What this batch is
Nine places spread over seven counties (Churchill, Nye, Elko, Clark, Washoe, Lincoln, White Pine) taken from National Register listings the Atlas lacked (`tools/gaps.py nv`): the Churchill County Courthouse and the Hazen Store and Lahontan Dam near Fallon, the Manhattan School, the Midas Schoolhouse, the Little Church of the West on the Las Vegas Strip, Greystone Castle in Reno, the McGill Depot and the Smith-Cornelius Hotel at Caliente. Each was read from its Park Service record and form (`tools/form.py`) and Wikipedia; access and hours come from web search results quoting the managing bodies' pages, which were not opened. Hours were not found for the courthouse, the Manhattan library, Midas or the two railroad-town buildings. Pins were looked at on the aerial; the Hazen Store and Smith Hotel could not be picked out and are `area`. Two other places chosen (the Pershing County Courthouse and Thunderbird Lodge) turned out to be on the map already under other ids and were dropped.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Boulder City Hospital (82003211) | Boulder City, NV (35.979, -114.831) | 1931 Six Companies hospital, stucco-covered brick, later a retreat house; owner announced demolition plans in 2015 | Whether it still stands |
| Johnson Lake Mine Historic District (95001225) | near Baker, NV (38.943, -114.295) | Register form read (long); mining district in the Snake Range | What remains, access |
| Pioche 1938 Lincoln County Courthouse (02000820) | Pioche, NV | Concrete Art Deco with Streamline Moderne banding by the form | Left out as near the modernist rule; owner may decide |
| Marlette Lake Water System (92001162) | Washoe/Carson City, NV | Flume, tunnel and dams of the Comstock water supply, by Herman Schussler | Pin and public access in Lake Tahoe Nevada State Park |

## Tips
- `tools/gaps.py` does not know every place already on the map: two of my first nine (Pershing County Courthouse, Thunderbird Lodge) were already there under other ids, found only by `tools/dupes.py` after building. Run `dupes.py` early.
- The Register and Wikipedia coordinates for the Pershing County Courthouse fell in desert 5 km from Lovelock; the address lookup was right. The Register point for the Whittell Estate falls in forest inland of the lodge.
- The managing bodies' pages (nnry.com, parks.nv.gov) were not read directly; search-result text was the only way to hours.

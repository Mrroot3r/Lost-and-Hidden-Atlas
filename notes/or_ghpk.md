# or_ghpk: Oregon, a fifth scatter
state: Oregon
region: or
date: 2026-12-03
places: 10
file: data_or_ghpk.py

## What this batch is
Ten places in nine counties, chosen from the National Register listings the Atlas lacked (tools/gaps.py): Cape Meares and Cape Arago lighthouses, Rogue River Ranch, the Stone Bridge causeway in Lake County, Winchester Dam, Petersen Rock Garden, Grave Creek covered bridge, Butte Creek Mill, the Baldwin Hotel in Klamath Falls and the Sinnott Memorial at Crater Lake. Facts come from the Park Service record (and the form where it had a text layer), Wikipedia read with wiki_raw.py, and web search results that quote the managing body's page. No managing page was opened directly except the Butte Creek Mill history page; hours for Cape Meares, Rogue River Ranch, Butte Creek Mill, the Baldwin Hotel and Sinnott are from search-result text or Wikipedia and are marked so. Not checked: parking at most places, the road to Rogue River Ranch, what shows of the Stone Bridge, whether the Baldwin Hotel's dates (1905, 1906, 1907 and 1911 appear) can be settled. Pins were looked at on the aerial; three were moved (Winchester Dam, Baldwin Hotel, Sinnott). The LiDAR sheet was made only for the first run. Pictures were chosen for three places that had no Wikipedia picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sheep Ranch Fortified House | Arock, OR (42.9199, -117.54714) | National Register 1974; built about 1863 as a ranch house, stage stop and fort; Basque family owned since 1914 (Wikipedia) | A description of what stands and whether it can be seen from a public road |
| Wasco Warehouse & Milling Company Hydroelectric District | Maupin, OR (45.24276, -121.09629) | National Register listing 100009054 | Any source describing it and its access |
| Elgin City Hall and Opera House | Elgin, OR (45.56568, -117.91752) | National Register 1980; Wikipedia has only a stub | A description and whether it is in use |
| Lake County Round Sale Barn | Lakeview, OR (42.19531, -120.36122) | National Register 2003 | A source describing it and its hours |

## Tips
- tools/parking.py found nothing within 600 m of a covered bridge and a rock garden; the roadside has to be read on the aerial.
- Wikipedia's old Oregon State Parks addresses (park_181.php) now load the wrong park through page.py (parkId=181 is Umpqua Wayside); a web search result quoting the right page was the only way to read Cape Meares hours.
- wiki_raw.py on a redirect to a section (Butte Creek Mill) prints nothing useful; read the target's raw file with grep.

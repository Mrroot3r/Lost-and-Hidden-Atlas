# mb_rwtc: More of Manitoba: churches, stations and old Winnipeg
state: Manitoba
region: mb
date: 2026-11-29
places: 10
file: data_mb_rwtc.py

## What this batch is
Ten places in Manitoba, taken from Wikipedia's list of national historic sites of Canada in Manitoba that the Atlas lacked: a Red River-era stone school house, a 1889 railway station, the Brandon Dominion Exhibition hall, three Winnipeg theatres and halls, Holy Trinity church, Roslyn Court, the Souris swinging bridge and the Wawanesa fur-trade plaque. Each was read on the Manitoba Historical Society's Historic Sites page (mhs.mb.ca, read with tools/page.py; it gives a site coordinate); dates and architects are the Society's. Pins were looked at on the aerial: a building stands at each (Wawanesa is a plaque in a park; Souris is the bridge span). Pictures came from Commons by tools/photo_find.py. Not checked: hours and parking for nearly every place (museum and parish pages did not open or conflicted), owners, interiors, and whether the Metropolitan and Labour Temple admit visitors. Brick is `?` for the Walker, Metropolitan and Labour Temple (no source says the colour). Two candidates (Old St. Michael's at Gardenton and the Grey Nuns' Convent) turned out already on the Atlas under other ids and were dropped.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Manitoba Legislative Building | Winnipeg (450 Broadway) | Provincial site No. 40, built 1913-20 of Tyndall stone (gov.mb.ca) | visitor tour hours from the Legislature's page, which would not read |
| Maison Gabrielle-Roy | Winnipeg (St. Boniface) | National historic site (2008), wood-frame house | a source on access and a coordinate |
| Ralph Connor House | Winnipeg (Wolseley) | National historic site (2009), brick and stone house of 1914 | access (likely private) |
| Brockinton and Linear Mounds | near Melita | national archaeological sites | whether the public may visit |
| Former Portage la Prairie Indian Residential School | Long Plain First Nation | national historic site 2020 | a decision on whether to list; access is the First Nation's |

## Tips
- tools/start.py cannot find Manitoba places by region code in a list; the earlier mb batches carry places the regex search on `N('id','name','town','mb'` misses, so run tools/dupes.py on every new id before building.
- Guessed Wikipedia titles failed for every Manitoba church; search the web for "mhs.mb.ca <name>" to get the Society's page address, which always carries a coordinate.
- Museum pages (msbm.mb.ca) gave conflicting hours; a web search quoting them is not a source for hours.

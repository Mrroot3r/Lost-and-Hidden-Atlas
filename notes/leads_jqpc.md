# leads_jqpc: Leads settled: a one-room school, a lumberman's house museum, an Odd Fellows hall and a Tacoma grocery
state: New York, Washington, West Virginia
region: adk, cat, wa, wv
date: 2026-12-22
places: 4
file: data_leads_jqpc.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads handed out: 4 added, 0 onmap, 1 gone, 1 dropped, 7 nosource, 1 later, 2 not got to (left in the queue with no record).

Added: the Ferndale School (District 6) in Sullivan County, NY (Wikipedia and the Park Service's National Register record; present use and owner not checked, view only); the Waddell House at Wevertown, now the Johnsburg Historical Society's museum (Stories from Open Space and the Town of Johnsburg's visitor page; `hours='?'` because the society's own page with days and times was not found; the opening article says it aimed for Fridays and Saturdays through Columbus Day, put in the access note as that; build year 1870 in the article, about 1869 on the marker per the lead row, both given); Sharon Lodge No. 28 IOOF in Parkersburg, WV (Wikipedia, SAH Archipedia node 22848 and the 2023 Downtown Parkersburg Historic District form; buff brick front, so `brick='no'`, `bcol='buff'`); the West Coast Grocery (Tacoma Grocery Company) building on the UW Tacoma campus (Prairie Line Trail page, City of Tacoma 2019 district inventory, UW campus historic resources report; the sources disagree on the date, 1906 in the city's inventory against a first tenant that failed in 1893 on the trail page, so `conf='mixed'`; red brick from the Commons picture chosen for it). All pins looked at on the aerial: each falls on its building. Facts recorded in `facts_pvmf.py`. Smoke test run on the workspace build and passed.

Hesitations:
- Tacoma: the video said "tacoma grocery company" just after "young love grocery" (the Love, Johnson Co., in the McDonald Smith Building). The city inventory names 1732-38 Pacific Avenue "West Coast Grocery/Tacoma Grocery Co." and "Tacoma Grocery Co./Love Johnson Co.", so this building was taken to be the one meant.
- Waddell House: added as `open` on the strength of the museum opening; no page of the society's own was read.
- Brate's Hotel (Berne): albanyhilltowns.com says parts of it can still be seen in the woods, but there are no dates, no owner and no public way in; closed as nosource rather than added.
- Old Plauche Place (Natchez, LA): only the marker text could be read (Waymarking copy); which house, and whether it can be seen from the road, could not be told. Nosource.
- The Philadelphia, Brooklyn, Providence, Traverse City and Louisville video names were closed as nosource because the building meant, or whether it stands, could not be told from what was read.

Not got to (no record, still in the queue): Mount St. Mary motherhouse, Wichita (`Ld7e39997ce`): the diocese wrote in May 2024 that deconstruction might begin at the end of that summer; the 2024 Kansas aerial still shows the buildings, and no later news was found, so whether it stands is open. Cortland County Poor Farm (`L55c435abf9`): the 2024 Voices article is a ghost story that places the buildings off Lorings Crossing Road past the asphalt plant and the creek; they were not found on a 700 m aerial around the Register point.

Page that failed: alabamamosaic.org (connection reset), the only source for the Windsor Hotel in Mobile; recorded as later.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- SAH Archipedia answered `page.py` at `https://sah-archipedia.org/node/<n>` this time (the `buildings/WV-...` form of address gave 404).
- The Downtown Parkersburg Historic District form (wvculture.org, 2023) reads in full with `page.py` and describes each building by address.

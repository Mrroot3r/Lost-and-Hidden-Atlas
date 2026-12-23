# leads_gdbt: Leads settled: East Navidad River Bridge (Schulenburg), Powell Library (UCLA)
state: California, Texas
region: ca, tx
date: 2026-12-23
places: 2
file: data_leads_gdbt.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads handed out: 2 added, 1 onmap, 5 gone, 1 dropped, 5 nosource, 1 later, 1 not reached.

Added: the East Navidad River Bridge near Schulenburg, Texas (the 2014 National Register form, read in full by `form.py`; HAER photographs on Commons, taken 15 m from the pin, show the bridge) and Powell Library at UCLA (Wikipedia and UCLA Library's own page; a 2019 Commons photograph shows the red brick). Onmap: the first Shadow Lawn, told in `shadow-lawn-great-hall-west-long-branch`. Gone: the 1754 York County courthouse (Wikipedia, York: demolished 1841), Snellenburg's store at 12th and Market in Philadelphia (Wikipedia: demolished 2015), the Lafayette Theatre in Buffalo (Cinema Treasures: closed 1962, soon demolished, now a parking lot), the old downtown YMCA in Portland, Oregon (a Commons file page: razed 1977, SW 6th and Taylor) and the Sacramento County Hospital (UC Davis Health history and UC Davis's 2015 evaluation form: old buildings demolished in stages to 1934). Dropped: the Cedar Crossing Bridge in Portland (left out on purpose for its 1982 date). Nosource: the Tallahatchee Covered Bridge (private land since 1975, nothing known since), the 1898 Cheboygan courthouse (Courthouses.co does not say what became of it), the Chandler Estate ruins at Mount Sinai (TBR News gives no years, owner or parking), the Walker mansion in Salt Lake City (several Walker houses; the video does not say which) and the Spokane water works (two water works, the video does not say which). Later: the Hotel Brewster, San Diego. Not reached: the LiDAR pit in Beaver Meadow State Forest (it needs a look on the ground, which nobody here can give).

Pages that failed: sandiegohistory.org (403), digital.sdsu.edu items (401), bridgehunter.com's Tallahatchee page (404), two Michigan DNR marker PDFs (404), library.ucla.edu's visitors page (404), www.ucdmc.ucdavis.edu (would not connect). Commons answered 429 once to a direct picture request; `photo_find.py` worked a minute later.

Not checked: whether visitors who are not students may go into Powell Library, and its hours (UCLA Library's page links "All Library Hours" but gives none); campus parking fees; a place to stop near the East Navidad bridge (the road has no shoulders and no lot is mapped).

Hesitations:
- East Navidad River Bridge: the Register form's latitude and longitude fall on FM 1579 1.6 km west of the river, where no bridge is mapped. The pin is where OpenStreetMap maps the FM 1579 bridge, which matches the form's "about 3.4 miles east of Schulenburg", and the HAER pictures on Commons were taken 15 m from it.
- Powell Library: the build dates are recorded as "begun 1926, completed 1929" from Wikipedia's "constructed from 1926 to 1929"; no exact day was read.
- The old Portland YMCA: closed as gone on the downtown YMCA at SW 6th and Taylor; the video says only "the old YMCA", and no source read rules out another.
- Sacramento County Hospital: the 1929 administration building was built into a 1951 wing that stands, but as part of a modern wing it is not something to see; closed as gone.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Spokane's first water works, foundation traces | Canada Island (Snxw meneɁ), Spokane River, Spokane, WA | The Spokesman-Review, Then and Now, November 28, 2021: traces of the foundation of the 1884 water plant by Rolla A. Jones still cling to the island | A position, who manages the island and how to see the traces |

## Tips
- For a Register bridge, check the form's latitude and longitude against OpenStreetMap's bridge (`osmnear.py <lat> <lon> 300 -g 'bridge'`): the East Navidad form's point was 1.6 km off on the same road.
- `photo_find.py new` and `look` take longer than two minutes even for two places: start them with `nohup ... &` from the first try.

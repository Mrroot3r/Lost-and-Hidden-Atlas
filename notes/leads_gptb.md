# leads_gptb: Leads finished: Des Moines, Sioux City, Minneapolis, Ann Arbor, Brooklyn, Moroni, Cambridge (Vermont)
state: Iowa, Michigan, Minnesota, New York, Utah, Vermont
region: ia, mi, mn, nyc, ut, vtc
date: 2026-12-22
places: 7
file: data_leads_gptb.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads were handed out and all sixteen settled: 7 added, 1 onmap (Fort Baldwin, `fort-baldwin`), 4 gone (Bancroft Mills, Heinz Pier, the Rialto in Louisville, Cheyenne's 1905 federal building), 2 dropped (San Haven, tribal land with no invitation and little left; the Charles Gay House on Kauai, a private frame house at the end of an unpaved road), 2 nosource (the Overland Park Wilson-Weldon and Voights buildings: the HMdb markers give a name and a year only; First Christian Church, Hot Springs: nothing but a directory address), 0 later, 0 not reached. Added: the Southwest Fifth Street Bridge in Des Moines (Iowa DOT, the Register form, Wikipedia, BikeIowa), the Insurance Exchange (Grain Exchange of 1916) in Sioux City (Wikipedia, the Sioux City Public Museum's Pierce Street walking tour), the Washburn-Fair Oaks park and mansion district in Minneapolis (Wikipedia), West Hall (West Engineering) and its arch in Ann Arbor (Wikipedia, Ann Arbor LocalWiki, a university history page), St. Francis Xavier Church in Park Slope (Historic Districts Council, Brownstoner), the Jabez Faux House in Moroni (Wikipedia, the Register record) and the Gates Farm Covered Bridge in Cambridge, Vermont (Wikipedia, coveredbridges.net, the Vermont Covered Bridge Society, a foliage writer's visit). Pages were read with `page.py`, `wiki_raw.py` and `form.py`; candidates were found with web search. Not checked: anything on the ground, parking, Mass times at St. Francis Xavier, park and museum hours in Minneapolis, red brick at Sioux City, Minneapolis and Moroni.

Where I hesitated:
- **Washburn house, Minneapolis**: the video did not say which Washburn house. I took the likeliest, William D. Washburn's Fair Oaks (demolished 1924), whose grounds are now Washburn-Fair Oaks Park, and wrote up the park and the mansion district round it, which has standing houses to see.
- **West Engineering, Ann Arbor**: the video record says it was not settled which engineering building he showed; the lead named West Engineering, so that is what was added.
- **Cheyenne post office and courthouse "of about 1913"**: closed as gone on the reasoning that the federal building standing in 1913 was the Public Building of 1905, razed about 1966 (Wikipedia's list of federal courthouses in Wyoming). If the video in fact showed the 1932 Federal Office Building at 308 West 21st Street, that one stands and is not on the map.
- **Southwest Fifth Street Bridge**: Wikipedia says it closed to traffic in 1993; the 1998 Register form says it still carried vehicles. Both are given and the entry is `conf='mixed'`. A parking point was tried and left out: the mapped lot's point fell on a path on the aerial.
- **Gates Farm Covered Bridge**: on a private farm, seen from Route 15 only. The Vermont Covered Bridge Society has a page whose address says "replacement" (`lamoille_county_gates_farm_replacement.shtml`) that answered 404; the aerial shows a covered bridge in place, but whether it is the 1897 bridge is not confirmed, so the entry is `conf='mixed'`.
- **Rialto Theater, Louisville**: closed as gone (demolished 1969); a civil-rights marker on Fourth Street (HMdb 178902) names it and could carry a marker entry later.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Federal Office Building (1932, expanded 1937) | Cheyenne, WY, 308 West 21st Street (41.1368, -104.8199) | Register 00001191, William Dubois; federal court 1933 to 1965 (Wikipedia list of federal courthouses in Wyoming) | A read of the form and a pin check |
| Sit-in demonstration sites: Rialto and Mary Anderson theaters | Louisville, KY, 610 and 616 South Fourth Street | HMdb 178902: the theatres were the scene of the 1961 Nothing New for Easter sit-ins; the Rialto was demolished in 1969 | Whether the Mary Anderson Theater building stands |

## Tips
- HMdb marker pages (`m.asp?m=`) answered through `page.py` on December 22, 2026, after weeks of 403s noted in GUIDE.md section 3.
- University of Michigan pages (bentley.umich.edu, tour.umich.edu, sites.lsa.umich.edu, public.websites.umich.edu) answer 403 to `page.py`; Ann Arbor LocalWiki and umich-hist-399.github.io read.

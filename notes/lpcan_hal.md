# lpcan_hal: National Historic Sites of Canada, Halifax
state: Nova Scotia
region: ns
date: 2026-12-23
places: 20
file: data_lpcan_hal.py

## What this batch is
Twenty places in Halifax, Nova Scotia, for 19 of the 21 rows of Wikipedia's list of National Historic Sites of Canada in the city (Melville Island and Deadman's Island are one designation and two entries, a private yacht club and a public park). Sources: the Wikipedia articles, the Canadian Register of Historic Places, Parks Canada's Directory of Federal Heritage Designations, and the pages of the Naval Museum, the armoury project (National Defence), the Lieutenant Governor, Pier 21, St. Paul's, St. Mary's and the Friends of the Public Gardens. Every pin was looked at on the aerial. Not checked: parking anywhere; hours of the Henry House restaurant; visiting rules at City Hall and the Court House; whether Admiralty House and the old parts of the dockyard show from the street; the way in to Deadman's Island Park; red brick (left "?" where a source says brick without a colour).

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Fernwood | Halifax, Nova Scotia | Gothic Revival villa of about 1860 on a large landscaped lot, a National Historic Site (Register id 7603, Parks Canada directory id 276); about 44.627, -63.582, by Fernwood Lane | Both official pages would not open after repeated tries; which roof it is, and whether it can be seen from a public street |

## Tips
- WebFetch answers ROBOTS_UNREACHABLE for historicplaces.ca pages off and on. The same site usually has a page in Parks Canada's directory (`https://www.pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=<n>`, found by a web search limited to pc.gc.ca), with the address, dates, materials and interior; it opened for four of the five Halifax sites tried.
- The Naval Museum of Halifax (Admiralty House) is closed from April 2, 2026 until spring 2028; its entry should be `open` again after that.
- Halifax WWII Coastal Defences (1994) is a theme and not one place: the list's point is York Redoubt, already on the Atlas.
- Wikipedia's list says Akins House was built for Thomas Beamish Akins; Parks Canada says he lived there from 1858, long after it was built.

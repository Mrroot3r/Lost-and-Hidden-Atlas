# leads_rzsb: Leads: Finn's Point, Star Island, the Goshen Turnpike and Marion
state: Alabama, New Hampshire, New Jersey, New York
region: al, midh, nhl, njs
date: 2026-12-24
places: 4
file: data_leads_rzsb.py

## What this batch is
A scheduled leads run. It was handed 16 leads from the queue (`leadq.py next 16`) and settled all 16: 4 added, 2 already on the map, 3 gone, 2 dropped, 1 nosource, 4 later. None was left unreached.

Added: Finn's Point National Cemetery (Pennsville Township, NJ; Wikipedia and the VA's page, which gives the hours); Star Island and the Isles of Shoals (one town entry for Gosport village on Star Island; Wikipedia on the islands and on Star Island, and the Star Island Corporation's visit page for day visits; boat schedules not checked); the John Tears Inn (Wallkill, NY; Wikipedia and the Register record; a private home, view from the road); the King-Sledge House (Marion, AL; the West Marion Historic District form, entry 65, which gives about 1835; the other date of 1819 in the lead was not found in any source read, so only the form's date is given). Every pin was looked at on the aerial and the LiDAR: all four fall on what they name (Star Island's on the village, not one building). Nothing was seen on the ground and no interior was checked.

Finn's Point had been held back because the state outlines put the cemetery in Delaware. `check.py` now lets a pin within 3 km of its own state's line through with a warning, and the aerial shows the walled cemetery on the New Jersey shore, so the warning stands and was not recorded as accepted.

Outcomes:
- onmap: Grand Forks County Courthouse (`grand-forks-county-courthouse-grand-forks`); Hasbrouck House, Woodbourne (`hasbrouck-stone-house-fallsburg`, found by `dupes.py` after it had been written up again).
- gone: Gilmer County Courthouse (demolished January 7, 2008); Libbey Castle (Woodcliff), cleared with the Billings estate for Fort Tryon Park; Risser's Mill Covered Bridge (burned 2002; no source read says the planned copy was built or that the abutments show).
- dropped: Buzzard Roost Spring (left out on purpose before: only a spring is there); Crossett Experimental Forest buildings 2, 6 and 8 (plain CCC service buildings in daily use at a working Forest Service complex; nothing read says visitors may see them).
- nosource: Sacred Heart Academy, Springfield, IL (nothing read dates the buildings).
- later: the 1891 log courthouse at Hot Sulphur Springs (grandcountyhistory.org shows a robot check on every page; the Courthouses.co page answers 404); the Old Brick Store at Fife (no source could be found, web search rate-limited); the Pryor Field hangars (HMdb 403, web search rate-limited); Bethel Cemetery, Pintlala (the two 2014 newsletters were read, but the only position, a geocoder point, falls in woods where the aerial shows no cemetery, and the church's cemetery page would not connect).

Where I hesitated: the King-Sledge House is an ordinary-sized private frame house, kept because the batch it came from adds Marion's old houses one by one. The Isles of Shoals lead named the whole Register district; I wrote one entry for Star Island, the island visitors can land on, and left Appledore, Smuttynose and the rest inside the text.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- WebSearch answered 429 (rate limited) on every try for the whole run; four leads went to "later" partly because of it.
- The Pintlala Historical Association's newsletter index links PDFs on cloud-1de12d.b-cdn.net that page.py reads; the April 2014 issue (b914b766…pdf) has the history of Bethel Baptist Church, and the July 2014 issue (fe52607b…pdf) "You Can Visit Now: Bethel Cemetery". What Bethel Cemetery still needs is a position somebody can see.
- grandcountyhistory.org puts a robot check in front of every page.

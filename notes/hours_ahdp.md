# hours_ahdp: hours for the last 5 waiting churches and 20 other places that take visitors
state: North Dakota
region: nd
date: 2026-12-01
places: 0
file: hours_ahdp.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed five places of worship waiting anywhere (four in North Dakota, one in Florida); all five were looked up. With no church left, the session went on to other places that take visitors, mostly the hotels, stations and civic buildings left at the top of `hours.py list`. Every page was read in the session (`hours.py page`, or the web fetch tool where the shell was refused) and its street address or town checked against the place.

Twenty-five places are in `hours_ahdp.py`: eleven with hours, fourteen recorded `?`.
- Hours: St. Stanislaus, Warsaw ND (the Minto/Warsaw parish's schedule page gives only confession times and points to the bulletin for Mass), five Amtrak stations from Amtrak's own Great American Stations pages (Dallas Union Station, Kalamazoo, Boston South Station, New Haven Union Station, Richmond Main Street Station; each page's address matches), Domaine Joly-De Lotbinière (2027 season), La Seigneurie des Aulnaies (for the Moulin banal), Gage Hotel (restaurant hours), Milwaukee City Hall (tour season April-October 2026; no general hours on the page).
- Recorded `?`: Methodist Church at Umatilla FL (no page of its own; firstumc.org is Lakeland's First UMC, not Umatilla's), Holy Trinity Ukrainian Orthodox Wilton, Norway Lutheran Denbigh, Liberty Baptist Kief (no page of their own found), Cottage Hotel Seligman, Durlin Hotel Oatman, Eloise (eloiseasylum.com answered 511), Frog Hollow Stone Mill (403, and the web fetch tool was not allowed it), Hassayampa Inn (own page nearly empty; dining page gives no times), La Posada (no times on its pages), Weatherford Hotel (own page says only that the basement pub is "open evenings"), Trumbull County Law Library (only a legal-aid directory gives hours, Mon-Fri 8:30-4:30; not the library's own page), Musto Cultural Center (only a tourism directory), Dickinson Carnegie Library (library site would not connect), Huguenot Cemetery (Memorial Presbyterian's page tells its history but gives no opening).

**Closed or sold churches:** none found.

**Pages that would not open:** stonemillvt.com (403), gagehotel.com (403 from the shell; read with the web fetch tool), eloiseasylum.com (511), dickinsonpubliclibrary.org (no connection), city.milwaukee.gov (403 from the shell; read with the web fetch tool), amtrak.com/stations/* (403), rankincounty.org (403). The USPS location pages (tools.usps.com/locations/details/…) are drawn by script and show a template with no address, so post-office lobby hours cannot be checked from here.

Not checked: nothing was seen on the ground and no telephone call was made.

## Leads
| Place | Town | What | Source |
|---|---|---|---|

## Tips
- Amtrak's Great American Stations pages (greatamericanstations.com/stations/<code>) open from the shell and give each station's address and waiting-room hours day by day; amtrak.com itself answers 403.
- The USPS location finder shows a template to a fetch (no address, the same hours for every office); do not record post-office hours from it.

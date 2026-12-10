# leads_zxtb: Leads settled: a Sheridan flour mill, a Dakota hotel, a New Orleans church, two Kansas City buildings and the Penn Quad
state: Louisiana, Missouri, North Dakota, Pennsylvania, Wyoming
region: kcmo, la, nd, pae, wy
date: 2026-12-10
places: 6
file: data_leads_zxtb.py

## What this batch is
A scheduled leads run (December 10, 2026): sixteen leads from `leadq.py next 16`. Outcomes: 6 added, 1 on the map, 1 gone, 7 nosource, 1 later; none left untouched. Added: the Sheridan Flouring Mills (Mill Inn), Sheridan, Wyoming (Wikipedia, the Register record, the Wyoming SHPO page, the motel's history page); the Carroll House Hotel, Fullerton, North Dakota (the Register nomination, read whole for what it says); Holy Name of Jesus Church, New Orleans (the parish's own history page through the web fetch tool; Wikipedia on Loyola); the Kelley-Reppert Motor Company Building, Kansas City (Missouri's copy of the 2004 nomination, through `form.py`); the Progress Club, Kansas City (KC Yesterday and a Kansas City Public Library photograph record; two thin sources, both saying it stands); the Quadrangle dormitories with the Provosts Tower at Penn (Wikipedia). Pins are address points or OpenStreetMap points, each looked at on the aerial. Red brick: from the Register form for Kelley-Reppert and Carroll House (wood), from Commons pictures for Holy Name and the Quad. Build dates recorded for Holy Name (work begun July 1913, the page also says 1914; dedicated December 9, 1918) and Carroll House (ground December 1888, opened June 1, 1889; walls wood, so no cold-weather mark). NOT checked: hours anywhere (the Carroll House's own page and the Holy Name parish's Mass page could not be opened; directory listings gave times but were not used), whether the Progress Club is in use and by whom, the Quad's courtyards for visitors, anything on the ground.

Where I hesitated: Grove Farm Company Locomotives closed as on the map at `grove-farm-museum`: they are the museum's collection, shown at the Lihue mill site and run about once a month (Wikipedia); the museum's own train page gave 404. Klock's Church and Fort Corchaug closed as nosource, not dropped: the first has no position or owner for the graves, the second no Town of Southold page inviting visitors (the rule for Native American sites). Carpenter Paper Company (Omaha): taken to be the 1906 building at 815 Harney in Jobbers' Canyon, demolished 1988 to 1989; the video's own building was not seen. Kalamazoo YMCA put back with `later`: the library's building pages answered 403.

## Leads
None new: the two nosource leads that might be worth another look (the Utica Orphan Asylum's 1860 building at Genesee and Pleasant streets; the Klotter and Sons brewery on Klotter Street, Cincinnati) are closed in `tools/lead_zxtb.py` with what was read.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The web fetch tool opened ecatholic.com parish pages that `page.py` gets 403 from, when the address came from a web search result.
- A web fetch of an address not first returned by a search waits for an approval that never comes in a scheduled run (fullertonnd.com); search for it first.

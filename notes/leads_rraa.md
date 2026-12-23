# leads_rraa: Leads settled: Byrdcliffe arts colony, Woodstock
state: New York
region: cat
date: 2026-12-23
places: 1
file: data_leads_rraa.py

## What this batch is
A scheduled leads run (`tools/leadq.py next 16`). Sixteen leads handed out: 1 added, 2 on the map, 6 gone, 3 dropped, 2 nosource, 2 later, 0 not reached. Added: the Byrdcliffe Arts Colony at Woodstock, New York (`byrdcliffe-colony-woodstock`, one `town` entry), from Wikipedia, the National Register record (79001643; the form is not digitized), Ulster County Tourism's page for the Woodstock Byrdcliffe Guild and Hudson Valley One. The guild's own site (woodstockguild.org) reset the shell's connection, so the season, hours and rules for the self-guided walking tours are not checked (`hours='?'`, `acc='open'`, said in the access note). The pin is the geocoder's address point for White Pines, 454 Upper Byrdcliffe Road, marked `area`; the aerial shows a large house in the woods there. Parking not given: the one lot OpenStreetMap maps nearby sits beside houses on the aerial. Red brick not checked (`'?'`). Facts recorded in `facts_hsgf.py` (style, built as, now). Outcomes in `lead_rraa.py`: on the map, Clay's Covered Bridge and the Marquette County jail (inside the courthouse entry); gone, Macauley's Theatre (razed 1925), the Korn leather factory in Salem (1914 fire), Quincy's 1877 Adams County Courthouse (1945 tornado), Hotel Spokane (torn down about 1961), the Elgin YWCA (1963 fire; its successor is modern); dropped, Callawassie Sugar Works (gated private island), the Athelstan Club (the 1875 building remodelled beyond recognition, the 1902 clubhouse wrecked in 1970, today's is a modern 1971 building), the Mount Noble fire tower (Qualla Boundary, no tribal page inviting visitors); nosource, "Lewis Hall" at St. Ambrose, the "modern day Oddfellows Hall" at Walla Walla and a Santa Fe depot at Wichita (no source says which building is meant); later, the Schulenburg Cotton Compress and the Boardman and Gray Piano Company.

Hesitations: the Schulenburg compress, where the Texas copy of the 1979 form was read but nothing says whether the press stands today, and the aerial at the list point shows cleared ground; it went to "later" because the Park Service record answered 504. Boardman and Gray: the Governor's 2022 announcement describes it (four storeys, 1853, rebuilt after an 1860 fire, being made into housing) but no address was found, and the Register list point falls on row houses, so it was not pinned. Mount Noble was dropped on the rule for reservation land; a hiking site's page that might have said more answered 403.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- woodstockguild.org resets the shell's connection (page.py): Byrdcliffe's hours need a session that may use the web fetch tool or the owner's Chrome.
- The Governor's Register announcements (governor.ny.gov, "nominations to the State and National Registers") read in full with page.py and give a one-paragraph description of each new New York listing, useful where the Park Service has no record page.
- leadq.py refuses `done ... nosource` when the reason names an HTTP error, even when that page was not the one that mattered; such a lead goes to `later`.

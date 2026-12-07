# leads_sfbb: Leads: Cook's Mill, Raton Armory, Fort Stanton cemetery and others
state: New Hampshire, New Mexico, New York, West Virginia
region: cny, nhs, nm, wv
date: 2026-12-07
places: 5
file: data_leads_sfbb.py

## What this batch is
A scheduled leads session (`leadq.py next 12`). Eight of the twelve leads were settled: 5 added, 1 onmap, 0 gone, 1 dropped, 1 nosource, 0 later; 4 were not reached and stay in the queue (Sacred Heart Sanitarium in Milwaukee, Chattanooga Business College, Arlington Heights High School in Fort Worth, and the Dease-Martineau House in Pembina County: Wikipedia had no article under the first two titles tried; the last was not started). Added: Cook's Mill at Greenville, West Virginia (Wikipedia, the National Register record, the owners' own page on Travel Monroe, West Virginia Explorer); the Raton Armory (the 1996 Register form, read in full for the description); the Fort Stanton Merchant Marine Cemetery and State Veterans Cemetery (Fort Stanton Inc.'s cemeteries page, the state Department of Veterans Services list, HMdb 102809); Hunt-Wood Terrace in Concord (entry 48 of the 2000 Downtown Concord district form); and Washingtonian Hall at Endwell (Wikipedia and the Register record). Onmap: the Excelsior Springs Commercial East buildings, already named in `hall-of-waters-east-district-excelsior-springs-mo`. Dropped: the 1971 Central Branch YMCA in Cedar Rapids (SAH Archipedia: a modern brick box by Crites and McConnell). Nosource: the Concord railroad roundhouse (the Concord Monitor tells the shops' history, but nothing read says whether the roundhouse stands). Pages that failed: thepulseofnh.com (403 to page.py; the web fetch tool read it: it is about the signal tower, razed in 2025), the 2001 New Hampshire railroad context statement on mm.nh.gov (403, archived copy not reachable). Not checked: hours for Cook's Mill (the owners give none), the cemetery and the armory; the armory's present use beyond a Commons picture captioned "Raton Convention Center (present)"; red brick for Cook's Mill, Hunt-Wood Terrace and Washingtonian Hall. The cemetery pin marks the area of the fenced state cemetery by the HMdb marker: the lead's OpenStreetMap point fell on bare scrub 1 km west, and whether the old seamen's rows lie inside the fenced ground could not be told from the aerial. No Commons picture fits Hunt-Wood Terrace.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kearny School, Columbian School, Longfellow School, Raton Junior-Senior High School | Raton, NM (800 S. 3rd St.; 700 N. 2nd St.; 700 E. 4th St.; 500 S. 3rd St.) | Register 96000259, 96000261 to 96000263 (1996): Kearny is PWA Art Deco of 1936; the other three are Moderne of 1939 by William C. Kruger (Park Service records) | Forms not read; whether each still stands and is used as a school |

## Tips
- `leadq.py next` printed no "on the map already?" lines until `build_sites.py` had been run once: run it before `next`.
- A Register lead that names several listings closes on one place id; the rest have to go back into the note as a new lead row.

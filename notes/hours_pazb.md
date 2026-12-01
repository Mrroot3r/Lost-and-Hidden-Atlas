# hours_pazb: hours looked up for the last waiting churches and 21 other places
state: several (Kentucky, South Carolina, New York, Missouri, Kansas, Montana, Idaho, Washington, Rhode Island)
region: several
date: 2026-12-01
places: 0
file: hours_pazb.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only four places of worship still waiting anywhere (two in Kentucky, two in South Carolina); all four were looked up. The rest came from `tools/hours.py list` without `--kind worship`, starting with New York, Missouri and Kansas. Twenty-five places were recorded: two with times from the page of whoever runs them, twenty-three as `?`.

Hours recorded (address on each page checked against the place):
- Kingston Presbyterian Church, Conway SC: its own site, kingstonpc.org (800 Third Avenue, Conway). Sunday School 9:30, worship 10:30. Open.
- Narragansett Pier Life-Saving Station (Coast Guard House), Narragansett RI: the restaurant's own site (40 Ocean Road). Restaurant hours. Open.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Cane Ridge Meeting House, KY | caneridge.org | https refused; the http copy has no times in its text; the web fetch tool's approval went unanswered |
| Cooper's Run Baptist Church, KY | searches only | No page of the congregation's own found |
| Catholic Presbyterian Church, Chester County SC | searches only | No page of the congregation's own found |
| Post offices: Saratoga Springs, Whitehall, Gouverneur, Troy (NY), Port Townsend (WA), Topeka (KS) | tools.usps.com location pages | The USPS locator is drawn by script; the shell gets a template with sample hours (a Washington DC office), never this office's. For Topeka no office page was found at all. A browser could read them |
| Hotel Syracuse, DeWitt Clinton (Albany) | marriott.com hotel pages | 403 |
| Hotel Utica | hilton.com hotel page | Timed out |
| Grand Union Hotel, Fort Benton MT | grandunionhotel.com | Read; no lobby or desk hours given |
| The Beast (John Deere building), KC | fullmoonprod.com | Seasonal haunted house; no dates or times on the page in December |
| Macabre Cinema (Advance-Rumely building), KC | macabrecinema.com | Drawn by script. A KCTV5 report of October 23, 2026 says Macabre Cinema is temporarily closed: worth a look |
| Peppard House, KC | the Flatland article | A short-term rental; no visiting hours exist |
| Wabash Station No. 2 ("The Dairy"), Excelsior Springs | searches; Elms dining page | No page of the restaurant's own found; it may no longer trade under that name |
| Paola Community Center (Ursuline Academy auditorium), KS | cityofpaola.com facility page | Only City Hall's office hours on the page |
| Conser Building, Overland Park | downtownop.org food and drink | Lists Dragon Inn at 7500 W 80th St, but no site of its own with hours |
| Shawnee State Savings Bank (District Pour House), KS | searches | Only delivery and map listings |
| Abbott's Hall, De Soto KS | searches | No museum page found |
| Sandpoint depot, ID | amtrak.com/stations/spt | 403 |
| Chesterfield townsite, ID | ensignpeakfoundation.org | Not the operator's page; no hours |

## Closed or sold
No church was found closed or sold. Macabre Cinema is reported temporarily closed (above).

## Leads not finished
Missouri's West Bottoms buildings (Parlin and Orendorff, Studebaker/Stowe Hardware, B. F. Avery/Holsum Studios, Peppard Seed/Doc's Caboose) and the Mutual Ice Company building in Westport were not looked up: they are shop buildings with several tenants, and no one operator's hours would be the building's.

## Tips for the next session
- Places of worship are done everywhere; what waits now is mostly post offices, hotels, restaurants and shop buildings, where pages are drawn by script or refused. Post office hours need a browser.
- The waiting museums and libraries are few; check the list for Carnegie libraries (Ballard, Havre, Miles City) and depots first.

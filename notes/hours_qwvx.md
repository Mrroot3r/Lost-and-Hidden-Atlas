# hours_qwvx: hours for the last five waiting churches, then museums and other open places
state: several (Louisiana, District of Columbia, Oregon, Utah, Maryland, South Carolina, Rhode Island, Massachusetts and others)
region: several
date: 2026-12-01
places: 0
file: hours_qwvx.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only five places of worship were still waiting anywhere (two in New Iberia, Louisiana, three in Washington, D.C.); all five were looked up. After that the session took museums and house museums from `tools/hours.py list`, then a few other open places. Twenty-three were looked up: eight got hours from the page of whoever runs the place, read in the session; fifteen are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Mount Zion United Methodist, Georgetown: its own site (1334 29th Street NW on the page). Sundays 10 a.m. Open.
- Metropolitan AME, Washington: its own site (1518 M St. NW on the page). "Service begins at 10 AM"; the page names no day, and the row says so. Open.
- Baker Heritage Museum (Baker Municipal Natatorium): the museum's own contact page (2480 Grove Street). Reopens mid-March, daily 9 to 4; the page is old and gives no year or closing month, and the row says so.
- Historic Wendover Airfield: its own Visit page (352 East Airport Way), read through the web fetch tool because the shell got 403.
- Oakland B&O station: Town of Oakland's museum page (says the 1884 station is the Oakland B&O Museum). Every day 10 to 3.
- Cowpens Depot: Town of Cowpens page. By appointment and during special events and holidays.
- Brown & Hopkins Country Store: its own site (1179 Putnam Pike on the page).
- Worcester Union Station: Amtrak's Great American Stations page (2 Washington Square); waiting room hours.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Episcopal Church of the Epiphany, New Iberia | searches; epiphanynewiberia.org | No site of its own found; only directories (churcheslist, Episcopal asset map) |
| First Methodist, New Iberia | searches; fumcnewiberia.org | No site of its own found. A 2023 KPEL story says two Iberia Parish churches left the United Methodist Church; not checked whether this is one of them |
| St. Aloysius, Washington | gonzaga.org sacramental life page | Daily Mass is in Gonzaga's Chapel of Our Lady, not the church; no public hours for the church. Catholicmasstime lists the parish as closed (a directory, not a source) |
| Old Beaver County Courthouse, Utah | isdup.org satellite museum directory | Page returned 404 |
| Verandah-Curlee House, Corinth | corinth.net museums page; battlefields.org | Describes the house, gives no hours |
| Mead Museum, Yankton | searches; meadmuseum.org | Only state tourism listings found |
| Easton Roller Mill | searches; monhistory.org | Only state news and directories |
| Sydney and Louisburg Railway station | historicplacesdays.ca | A listing, not the society's own page (it says 9 to 5 daily in season) |
| Old Stone House, Pennsboro | wvtourism.com | A listing, no hours |
| Fort Petrie | novascotia.com listing | A listing (says daily 9 to 5, off season by appointment); not the society's page |
| Colorado State Hospital museum | cdhs.colorado.gov/CMHHIP | The hospital page gives no museum hours |
| South Stone School House, Isle La Motte | islelamotte.us historical society page | Asks for Saturday docents in July and August; gives no opening hours |
| Swallowtail Lighthouse | swallowtaillighthouse.com | Own site, no hours |
| Clayton Store, Idaho | challischamber.com listing | Note: claytonhistory.org is Clayton, California, not this place |
| Raymond Depot, New Hampshire | raymondhistoricalsociety.org | Own site, no hours |

Closed or sold: none found among these, except that St. Aloysius is no longer a parish church (Gonzaga's).

## Left waiting, worth another try
- Falls of Schuylkill Library, Philadelphia; Frog Hollow Stone Mill (stonemillvt.com); Former Corry library (library16407.com): the shell is refused and the web fetch tool asks for an approval an unattended run cannot give. Not recorded, so they stay waiting.
- Scranton Cultural Center: its building-tour page is a 404 now; only box office hours (weekdays 10 to 5, Saturday 10 to 2) were seen, which are not visiting hours.

## Tips for the next session
- No church waits anywhere now: hours sessions are on museums and other open places. Many of the museums left are small volunteer-run ones with no site of their own; tourism listings turn up first and are not a source.
- Guessed web addresses mostly fail in the shell (no such host); the search tool with `allowed_domains` set to a likely own domain found Wendover's and Baker's pages quickly.

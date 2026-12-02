# hours_sqkf: hours for 32 places (libraries in their Carnegie buildings, theatres, a few museums)
state: several (North Dakota, Colorado, Wisconsin, Minnesota, Georgia, Alberta, Iowa, Oklahoma, Rhode Island, Michigan, Louisiana, Indiana, Massachusetts, New Jersey, British Columbia, South Dakota, Utah, Delaware, Kentucky, South Carolina, Arkansas, Florida, Quebec)
region: several
date: 2026-12-01
places: 0
file: hours_sqkf.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed no place of worship waiting anywhere, so the list was taken without `--kind worship`: working libraries in Carnegie buildings, theatres and a few museums. 32 places were looked up: 17 got hours from the page of whoever runs them, read in the session, and 15 are recorded `?`.

Hours recorded (address on each page checked against the place):
- Libraries: Valley City (vcbclibrary.org hours page, 410 N Central Ave.), Trinidad (City of Trinidad library page, 202 N. Animas), Barron (City of Barron library page, 10 N. 3rd St.), Glenwood MN (City of Glenwood page, 108 SE First Ave.), Ortonville (the library's own site, 412 NW 2nd St.; the same front page still carries an old grab-and-go notice, the hours box was taken as current), Boston GA (Thomas County Public Library System locations and hours table, "Boston Carnegie Library").
- Theatres, each from the venue's or operator's own page, recorded as "opens for performances" with box-office times: Bailey Theatre (Camrose), Adler Theatre (Davenport; the place is Hotel Mississippi and Adler Theatre, the hours are the theatre's), Pollard Theatre (Guthrie), Hill Auditorium (UMS), Orpheum (New Orleans), Indiana Theatre (Indiana Repertory Theatre, 140 W. Washington St.), Lowell Memorial Auditorium, Newark Symphony Hall, Orpheum (Vancouver Civic Theatres; it has no box office of its own, and runs public tours on set dates).
- Majestic Theatre / Trinity Rep, Providence: Trinity Rep's page says its in-person ticket office is closed during construction work; worth a look at what is going on in the building (its Christmas Carol is at PPAC this year).

Not checked: nothing seen on the ground and no telephone calls.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Bayfield Carnegie Library | bayfieldlibrary.org | 403 to the shell; the web fetch tool read the front page, which gives no hours |
| Neillsville Carnegie Library | neillsvillepubliclibrary.org | 403 to the shell and to the web fetch tool |
| Mapleton Carnegie Library | mapletonmn.com/library | shell cannot connect (an earlier session got a 404) |
| Idaho Springs Carnegie Library | idahospringsco.com | 403; web fetch approval not answered |
| Beaver Carnegie Library UT | beaverutah.net | drawn by script, no text |
| Wessington Springs, Lake Andes, Tyndall (SD) | searches | Only directories (dakotaathome.sd.gov, librarytechnology.org) and newspapers; no page of the library's own |
| Milbank Carnegie (Grant County Museum) | searches | Only state tourism and directory listings |
| Sumter Carnegie Public Library | sumtermuseum.org/visit | The Sumter Museum's visit page lists its other sites and hours but not the Carnegie building |
| Market House, Paducah | markethousemuseum.com; paducahky.gov/museums | Museum site HTTP 521; the city page says to contact the museum |
| Delaware State Museum, Dover | history.delaware.gov/museums | The Division's list of its five museums does not include the Old Presbyterian Church buildings; they may no longer open as a museum |
| Ozark Bathhouse, Hot Springs | nps.gov hours page; mysticozark.com | The park's page says the Ozark houses the Mystic Ozark museum and points to its site, which refuses (403) |
| The Casements, Ormond Beach | ormondbeach.org/754/Tour-Times | Connection reset, and the web fetch tool got an error |
| Phare de Pointe-des-Monts | pointe-des-monts.com | The site is the gîte's, which says it has **closed for good**; the lighthouse museum's hours are not given |
| Fargo Theatre | fargotheatre.org/visit | Open only to ticket holders for movies and events; no times (the tool will not take a row without times) |

## Leads not finished (left waiting, not recorded)
- Madison SD, Miles City, Dickinson, Wyoming IL, Harriman, Dell Rapids libraries: no own page found in one search each.
- Burwell School, Baker Heritage Museum, NB Railway Museum, Molokaʻi Museum, Last Chance Mining Museum, Adam Stephen House, Willow Bunch Museum, Moulin Légaré, Washoe Theater, Iao Theater, Empress (Fort Macleod): own sites either refuse the shell or give no times.

## Tips for the next session
- Searching with `allowed_domains` set to a guessed own domain (or the town's .gov) finds the hours page far faster than an open search, which returns mostly directories.
- Theatres go quickly: the venue's contact, ticket-info or FAQ page nearly always gives box-office hours.
- The web fetch tool took five minutes for five pages and read only one; not worth it in an unattended run.

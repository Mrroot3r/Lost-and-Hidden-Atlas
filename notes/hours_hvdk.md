# hours_hvdk: hours for 3 churches and 21 other places that take visitors
state: several (Hawaii, Ontario, Mississippi, Tennessee, Rhode Island, Colorado, District of Columbia, Alaska, Newfoundland and Labrador, Louisiana, Nova Scotia, New Jersey, Wisconsin, Virginia, Maine, Washington, Indiana, British Columbia)
region: several
date: 2026-12-01
places: 0
file: hours_hvdk.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only three churches were waiting anywhere (none in New York), so after them the session took other places that take visitors. Few museums or house museums are left waiting; most of what waits is hotels, shops and theatres, so theatres (box office and doors) and a few sites with tours made up most of the rest.

Hours recorded (18), each from the page of whoever runs the place, read in the session, with the address on the page checked against the place:
- Aloha Tower, Honolulu: Hawaii Department of Transportation bulletin of October 12, 2026. It gives the observation deck's hours as "dusk to dawn" daily, free; recorded as written, in quotation marks. It may well mean dawn to dusk: worth a look by a person.
- Tallahatchie County Courthouse, Sumner MS: emmett-till.org (158 North Court Street, Sumner); guided courthouse tours Tue to Sat.
- Old Post Office clock tower, Washington DC: the Waldorf Astoria's page on hilton.com (Wed to Sat 9 to 1, free). The Park Service page says the tower closed on October 1, 2025; a WTOP story of August 2026 says the hotel took it over and gives 9 to noon. The hotel's own page was used.
- Brown Palace, Denver: the hotel's booking page on exploretock.com (history tour daily, about 60 minutes; no times or price given).
- Taku Glacier Lodge, Juneau: wingsairways.com/tours/ (the seaplane tour, 3 hours, from $465 to $510; no season or times on the page).
- Chester Train Station NS: villageofchesterns.ca (20 Smith Road; visitor centre daily 10 to 4, June 15 to Labour Day).
- Theatres, box office and doors from each venue's own page: Bijou (Knoxville), Providence Performing Arts Center (Loew's State), Saenger (New Orleans), Boardwalk Hall (Atlantic City), Barrymore and Orpheum (Madison), Altria and The National (Richmond), Cumston Hall (Theater at Monmouth), Pantages (Tacoma; its page gives two different sets of box-office days, both kept), Old National Centre (Indianapolis; Live Nation's page, doors only).
- Waterfront Station, Vancouver: TransLink's SeaBus page (first and last sailings from Waterfront).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Kaumakapili Church, Honolulu | kaumakapili.org | No connection from the shell; the fetch tool's permission request timed out. A 2022 church-association list gives 766 North King Street and the site |
| Wananalua Congregational Church, Hana | searches; hanamaui.com directory | No page of its own found |
| Old Stone Church, Beaverton ON | Parks Canada and Ontario Heritage Trust pages | No page of Beaverton Presbyterian Church giving the summer services found |
| Hale Paʻi, Lahainaluna | lahainarestoration.org/halepai.html | No visiting days or hours; the page mentions footage taken just before the 2023 Lahaina fire and asks for donations to rebuild Lahaina's sites, but does not say whether Hale Paʻi is open |
| Net Loft, Rigolet NL | townofrigolet.com attractions page | No hours for the Net Loft (the hours there are the craft shop's) |
| Pugwash Train Station NS | pugwashvillage.com/tourism.html | Says the visitor information centre is in the station at 10222 Durham Street but gives no hours. Tourism Nova Scotia's list of July 2026 gives May 17 to August 31, daily 10 to 5; not the operator's page, so not recorded |

No church was found closed or sold.

## Leads
| Place | Town | What | Source |
|---|---|---|---|

## Tips
- Post offices: tools.usps.com location pages are filled in by script; the shell and `hours.py page` read the same placeholder (a DC office) for every location id, so they cannot be used from here.
- Lyric Theatre Birmingham (lyricbham.com) answers 403 to the shell, and the fetch tool's permission request timed out; harrypackermansion.com and the Providence Performing Arts Center pages answer the fetch tool only (ppacri.org did).
- What still waits outside churches is mostly working hotels; their own pages seldom give lobby hours, so they are slow to do.

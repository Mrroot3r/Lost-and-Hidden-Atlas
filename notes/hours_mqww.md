# hours_mqww: hours for 3 churches and 28 museums, libraries and historic sites
state: several (South Carolina, Ontario, Delaware, Rhode Island, California, District of Columbia, Arizona, British Columbia, Montana, Kentucky, Oregon, Florida, and others)
region: several
date: 2026-11-30
places: 0
file: hours_mqww.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only three places of worship were still waiting anywhere (one each in South Carolina, Ontario and Delaware); after them came museums, house museums and libraries from `tools/hours.py list`. New York's 25 waiting places are all post offices, hotels and a diner, so they were left. 31 were looked up: 12 got hours from the page of whoever runs them, read on November 30, 2026, and 19 are recorded `?`.

Hours recorded (address or branch name on each page checked against the place):
- Little Trinity Church, Toronto: littletrinity.org (425 King Street East). Open.
- Providence Public Library: provlib.org hours page (150 Empire Street). Open.
- John Hay Library: Brown's LibCal hours page; the Hay's own page says reading room hours are limited during the 2026 renovation. Open.
- Mission Branch Library, San Francisco: sfpl.org (3359 24th Street); a banner says 4 p.m. closing while lighting work is finished, no end date. Open.
- Carter G. Woodson Home: National Park Service plan-your-visit page. Open.
- Hopi House: National Park Service page for the building (not the shop operator's). Open.
- Irving House, New Westminster: city page (777 Columbia Street); only November and December hours shown. Open.
- Livingston Carnegie Library: the library's own Blogspot page (228 W Callender St); the page is undated. Open.
- Paris-Bourbon County Public Library: its calendar site (701 High St). Open.
- San Anselmo Library: town directory page (110 Tunstead Avenue). Open.
- Woodburn Public Library: city page (280 Garfield Street). Open.
- Mirror Lake Community Library: the St. Petersburg library system's LibCal hours page (row "Mirror Lake Community Library"; no street address on the page). Open.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Bethesda Presbyterian, McConnells SC | bethesdapresbyterianchurch.org, bethesdapresbyterian.org | Both are other churches (Camden SC; Bethesda MD); no page of its own found |
| Byrd's AME, Clayton DE | searches only | Directories only; no page of its own |
| Craigflower Schoolhouse | hallmarkheritagesociety.ca | No hours, nothing on whether it is open |
| Enoch Turner Schoolhouse | heritagetrust.on.ca property page | Opens; events and booked group tours only, no drop-in hours |
| Doak House | atlanticsalmonmuseum.com | Gives the salmon museum's hours, not Doak House's |
| Grenfell House | heritage.nf.ca (encyclopedia) | No operator page found |
| Lee Hall Mansion | leehall.org, nnva.gov/2373 | No connection; city page 404 |
| Currituck Beach Light | currituckbeachlight.com/visit/ | HTTP 503 |
| Blumenschein House | taoshistoricmuseums.org | Drawn by script, empty |
| Chief Shakes, Wrangell | wrangell.com/organization/shakes-island | No hours; phone given there is 907-874-4304 (the place note has 907-874-2381: worth checking) |
| McPherson Square Library | freelibrary.org branch page | Out of date (2024 holiday notes); says nothing of the closure in the place note |
| Bayonne Public Library | bayonnelibrary.nationbuilder.com | Two unlabelled schedules still |
| Williston Library, Mount Holyoke | lits.mtholyoke.edu/node/99 | Only today's hours, no weekly schedule |
| Rockland Public Library | rocklandlibrary.org | No connection |
| Rhinelander District Library | rhinelanderlibrary.org | HTTP 403 |
| Hutchinson Carnegie Library, MN | hutchpl.org (the page tried is Hutchinson, Kansas, not this library) | Minnesota library's own page not found |
| Germantown Historical Society, OH | ci.germantown.oh.us town tour | Season only, no days or times |
| Pierre Wibaux House | southeastmontana.com | Tourism page, no hours; no museum page found |
| Ross House Museum, Winnipeg | mhs.mb.ca site page | No hours |

## Leads not finished
Holman Homestead (Summerside), New Brunswick Railway Museum (Hillsborough) and Miscou Island Lighthouse were looked for but only directory and tourism listings were found; they were not recorded, so they still wait.

## Tips for the next session
Most museums and libraries still waiting were looked for before and are hard: their own sites refuse the shell (403) or are drawn by script. The web fetch tool reads many of them. No church or place of worship waits any more.

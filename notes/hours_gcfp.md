# hours_gcfp: the last five waiting churches, then museums, libraries and historic houses
state: several
region: several
date: 2026-11-29
places: 0
file: hours_gcfp.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only five places of worship still waiting anywhere (three in Idaho, two in West Virginia); all five were looked up, then 20 museums, libraries and historic houses from the list without `--kind worship`. New York's 25 waiting non-church places are all post offices and hotels, whose pages give the tools no hours, so they were passed over. Each page was read with `tools/hours.py page` (or the plain text of the same page), and its street address or town checked against the place.

Hours recorded (16): Old Bethany Church, Bethany WV (Disciples of Christ Historical Society: Historic Bethany tours by reservation only; recorded without "opens to visitors", because the page names the Old Meetinghouse among the landmarks near the society but does not say the tour goes inside); National Music Museum, Vermillion SD; Old Stone Mill, Delta ON; Old Guysborough Court House NS (closed for the season); Neilson Library, Smith College MA (visitors before 6 p.m.); Shelby County Public Library, Shelbyville KY (309 Eighth Street; the library's page also lists a "Carnegie Library Center" at 731 College Street, next door); Goldendale WA library; South Bend WA library (temporarily closed, see below); Fairhaven Branch, Bellingham WA (its 2027 hours, from January 19); Parkland Library, Louisville KY; Fort Sidney NE (summer, then by appointment); North Hills Museum NS (closed for the season); Canmore NWMP Barracks AB; Oaklands Mansion, Murfreesboro TN; Argyle Township Court House, Tusket NS; Creek Council House, Okmulgee OK.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Mackay Episcopal Church ID | episcopalidaho.org/idaho-churches | The diocese's list of churches has no congregation in Mackay; the older "27-churches" page answers 404 |
| Rice Meetinghouse, McCall ID | visitmccall.org (Pilgrim Cove Camp) | On a private church camp booked by groups; no open days |
| Long Valley Finnish Church, Lake Fork ID | (searches) | No page of whoever owns it found |
| Huntersville Presbyterian WV | wvpresbytery.org/churches/ | The presbytery's list would not load in the tools; only a newspaper mentions Traditions Day |
| Inverness Railway Station NS | invernessminersmuseum.com/visit | **The Miners Museum has moved** to a new home at 15932 Central Avenue (Tuesday to Saturday 10 to 5); the station is at 62 Lower Railway Street. The place's name and access note want updating by a places session |
| Mercer County Carnegie Library, Aledo IL | wvik.org (2019) | **No longer the library**: the library moved four blocks in 2019 and is now the Edwards River Public Library, 412 E Main St. The old building's present use and access want checking (`acc` may need to be `view`) |
| Donalda Creamery AB | centralmuseumsab.ca (Donalda and District Museum) | The museum's page gives its own hours but says nothing of the creamery |
| Prescott House Museum NS | prescotthouse.novascotia.ca/visit | The page redirects to the Nova Scotia Museum's general site; no hours |
| Thomas Williams House, Moncton NB | moncton.ca facility page | Booking page only: "in summer, tours and a tea room", no times |

Also looked at and left waiting (not recorded): History Museum of Mobile (museumofmobile.com does not answer the shell; the web fetch tool read it but it gives only one-day event times), Layland Museum, Cleburne (403), Lee Hall Mansion (no page of its own found), Pottawatomie County Veterans Museum (pcvm.org gives no hours), Helmcken House (royalbcmuseum.bc.ca comes back unreadable), Oil Museum of Canada (lambtonmuseums.ca redirects to a general page), Fairlawn Mansion (superiorpublicmuseums.org does not answer), Mauch Chunk Opera House (a concert venue, no building hours), Enterprise OR library (city page gives city-office hours only), Chapman-Hall House (403).

## Closed or changed
- **South Bend Timberland Library, South Bend WA**: "Temporarily closed due to health and safety concerns", book drop only (trl.org, November 29, 2026). Recorded as hours, without "opens to visitors".
- Inverness Miners Museum moved out of the railway station (above).
- Aledo's Carnegie building is no longer the library (above).

## Tips for the next session
- No church waits anywhere now; the museum list is next. `hours.py list --n 700 | grep -i museum` picks out museums quickly, and entries whose links include the museum's own site go fastest.
- Several library sites (EBSCO Stacks, CivicPlus) draw the week's hours as plain lines; `hours.py page` shows only some days, so read the whole page text for the full week.

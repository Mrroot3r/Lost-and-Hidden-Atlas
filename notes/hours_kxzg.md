# hours_kxzg: hours for 31 places (4 churches, 27 libraries and museums)
state: several (Indiana, Maryland, Pennsylvania, New York, California, Iowa)
region: several
date: 2026-11-28
places: 0
file: hours_kxzg.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only four churches were still waiting anywhere (St. Boniface Lafayette IN, Bethlehem ME Taylors Island MD, Rock ME Cambridge MD, First Reformed Lancaster PA); none had a page of its own that could be found or read, so all four are `?`. The rest were libraries and museums from `tools/hours.py list` for New York, Indiana, California and Iowa. 31 looked up: 14 got weekly hours from the page of whoever runs them, 3 are recorded as closed for now (wording in the hours row, not marked open), 14 are `?`.

Hours recorded, address or town on each page checked against the place:
- Brooklyn Public Library: Bedford (496 Franklin Ave), Macon (page showed no street line; branch page itself), Flatbush (22 Linden Blvd; parts of that page look old, 2015 notices, so the hours may be stale).
- NYPL Harlem (zip 10027 on the page; street line missing in the fetched text).
- San Francisco Public Library: Presidio (3150 Sacramento St), Golden Gate Valley (1801 Green St).
- Los Angeles Public Library: Cahuenga (4591 Santa Monica Blvd; a "closed today" banner on the day read), Lincoln Heights (2530 Workman St).
- Santa Barbara Central Library (40 E. Anapamu St); Pacific Grove Library (550 Central Ave).
- Thorntown Public Library (124 N Market St); Parke County Public Library, Rockville (106 N Market St).
- Carnegie Library Museum, Perry IA (perryia.org page; no street line read).

Closed for now (recorded as words, not `--open`):
- Arlington Library, Brooklyn: closed about two years for building work from July 24, 2026.
- 125th Street Library, Manhattan: temporarily closed for renovations.
- Woodhaven Library, Queens: the branch page marks it "currently closed" without saying why; usual hours kept in the row.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. Boniface, Lafayette IN | stbonifacelafayette.org; dol-in.org/parishes | Parish site would not connect; diocese page 403; only mass-time aggregators in search |
| Bethlehem ME, Taylors Island MD | search; bwcumc.org listing | No page of its own found |
| Rock ME, Cambridge MD | search; bwcumc.org listing | No page of its own found |
| First Reformed, Lancaster PA | search | Only directories and a donation page; no site of its own |
| Leonard Library, Brooklyn | bklynlibrary.org/locations/Leonard | Shows "Closed" with a stale August 2025 reopening notice; no schedule |
| Walt Whitman Library, Brooklyn | bklynlibrary.org/locations/walt-whitman | Shows "Closed" with no reason or schedule |
| DeKalb Library, Brooklyn | bklynlibrary.org/locations/dekalb/history | Could not be fetched |
| Poppenhusen Library, Queens | queenslibrary.org/about-us/locations/poppenhusen | Hours table drawn by script |
| Warsaw Public Library NY | warsawpubliclibrary.org | Could not be fetched |
| Orosi Branch, Tulare County CA | tularecountylibrary.org/locations-orosi | Wix page; no hours in the text |
| Tipton Public Library IA | tiptoniowa.org library page | No hours on the page |
| Union County Public Library, Liberty IN | ucplib.com/about-your-library/ | No hours on the page; home page connection reset |
| Westville-New Durham Library IN | westville.lib.in.us/?page_id=23 | No hours; old July 2025 text |
| Knightstown Public Library IN | knightstown.in attractions page | Empty page; library site connection reset |
| Main Building, Notre Dame | tour.nd.edu/on-campus-tours/ | Could not be fetched |

## Churches found closed or sold
None found.

## Tips for the next session
- No church waits anywhere now; the next hours session goes straight to museums and libraries.
- Big city library systems (sfpl.org, library.santabarbaraca.gov, parkecountylib) read fine from the shell; bklynlibrary.org, lapl.org and nypl.org refuse the shell (403 or empty) but open with the web fetch tool.
- Many small Indiana library sites reset the shell's connection.

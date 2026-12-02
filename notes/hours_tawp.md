# hours_tawp: hours for one church and 15 libraries and museums
state: several (Louisiana, Wisconsin, Colorado, Oregon, Alabama, Arizona, Texas, Washington, Mississippi, South Dakota, Georgia, Minnesota)
region: several
date: 2026-11-30
places: 0
file: hours_tawp.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only one church was still waiting anywhere (St. Landry Catholic Church, Opelousas); after it the session took museums and libraries still in use. Eighteen places were recorded: sixteen with hours read in the session from the page of whoever runs them, two as `?`.

Hours recorded:
- St. Landry Catholic Church, Opelousas: Mass and confession times from the parish's own site (stlandrycatholicchurch.com, which answers only over plain http here). The page's address, 1020 N. Main Street, is the parish office; the church in the Atlas is at 900 N. Union Street. Marked as open to visitors (Masses anyone may attend).
- Libraries: Berlin WI, Brush CO (East Morgan County Library District, 500 Clayton Street on the page), Enterprise OR, McMinnville OR (read through the web fetch tool; the copy it saw may have been some months old), Union OR (city page, 182 N. Main Street), Jefferson TX (its own site, no address on the page; title "Jefferson Carnegie Library"), Cordele GA (Lake Blackshear Regional Library front page, 115 East 11th Ave), Eatonton GA (Azalea Regional Library page for the Eatonton-Putnam County Library, 309 N. Madison Ave), Lavonia GA (Athens Regional Library page, 28 Hartwell Road), Redfield SD (city page, 5 East Fifth Avenue).
- Museums and galleries: Jemison-Carnegie Heritage Hall, Talladega (200 South Street East; a December 1-23 holiday show runs Tue-Sat 10-5, the regular Tue-Fri 10-4 was recorded), Anacortes Museum (1305 8th Street), Meridian Museum of Art (628 25th Avenue), Brookings Arts Council gallery (524 4th Street), Desert View Watchtower (Park Service's Desert View page).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Detroit Lakes Carnegie library | larl.org/detroitlakes, larl.org/hours | Lake Agassiz Regional Library draws its hours by script; neither the shell nor the web fetch tool got any |
| Pelham Carnegie Library, GA | desototrail.org/hours--locations.html | **The Carnegie building is closed for renovation**: the De Soto Trail library page gives the branch's hours at a temporary location, 308 W. Railroad St. SW, so no hours were recorded for the building |

Also worth a person's look:
- Palestine Carnegie Library, TX: the city's library page refused the shell (403), and Visit Palestine lists a "grand opening of the Palestine Public Library" in 2023, so the library may have moved out of the Carnegie building at 502 N. Queen. Not recorded.
- Luverne, MN: carnegieculturalcenter.org is the Carnegie Cultural Center in New Hampton, Iowa (Chickasaw County), not Luverne's. Not used.
- Hutchinson: hutchpl.org is Hutchinson, Kansas, not Minnesota. Not used.

No church was found closed or sold.

## Tips for the next session
- Several sites that refuse https from the shell answer over plain http (stlandrycatholicchurch.com, jeffersoncarnegielibrary.org).
- `tools/page.py --all <address>` prints the whole text; regional library systems often list every branch's hours on their front page (lbrls.org, azalealibraries.org/member-libraries, desototrail.org/hours--locations.html).
- The web fetch tool refused most small sites this session (it asked for a permission nobody was there to give); only larl.org, mcminnvilleoregon.gov and the St. Landry history page opened through it.
- libraries.ne.gov (most Nebraska town libraries) resets the shell's connection every time.

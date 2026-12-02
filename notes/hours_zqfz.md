# hours_zqfz: hours for 3 Alabama churches and 36 libraries and museums in six states
state: several (Alabama, Iowa, Kansas, Illinois, Ohio, Massachusetts)
region: several
date: 2026-11-30
places: 0
file: hours_zqfz.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. The only churches still waiting anywhere were three in Alabama; after them, libraries, museums and arts centres in Carnegie buildings (Iowa, Kansas, Illinois, Ohio, Massachusetts). Thirty-nine places were looked up: 14 got hours from the page of whoever runs them, read in the session, with the address or town on the page checked against the place; 25 are recorded `?`.

Hours recorded:
- St. John's Episcopal, Montgomery AL: the parish's own site (113 Madison Ave). Services, and the church open Mon-Thu 9-3.
- Grace Episcopal, Mount Meigs AL: the parish's own worship page (gracechurchmtmeigs.org). Sunday 8:00 in the church; the 10:30 service is in the parish hall. The page gives no street address; the site is the only Grace Church in Mount Meigs. Now marked open.
- Mount Ayr IA, Woodbine IA, Metropolis IL, Arcola IL, Lynn MA public libraries: the libraries' own sites.
- Charles City Arts Center IA, Carnegie Historical Museum Fairfield IA, Carnegie Center for the Arts Dodge City KS (winter hours only; the page gives 702 N 2nd Ave), Old Jefferson Town Oskaloosa KS (seasonal): their own sites.
- Cloud County Historical Museum, Concordia KS: Cloud County's own page for it.
- Mary Smith Fay Genealogy Library, Carmi IL: the City of Carmi's library page, which lists it at 203 N. Church apart from the main library.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| St. John's-in-the-Prairie, Forkland AL | Encyclopedia of Alabama; searches for a parish or diocese page | No page of its own found |
| Carnegie-Ellsworth, Iowa Falls IA | cityofiowafalls.com library page | **The public library is now the Robert W. Barlow Memorial Library, 921 Washington Ave**, so the old building is no longer the library; no historical society page found. Check the place text |
| Eagle Grove museum IA | eaglegrove.com (chamber) | No hours; **the chamber gives the museum's address as 210 E Broadway, not 401 W Broadway**: check whether the museum is in the Carnegie building |
| Le Mars Arts Center IA | lemarsartscenter.org, city calendar | Would not connect / sign-in |
| Carnegie Cultural Center, Ottawa KS | ottawaartscouncil.org | Refused |
| Peabody KS, Osborne KS libraries | peabodyks.com directory (404), osborne.mykansaslibrary.org | No own page read |
| Butterfield Trail Museum, Russell Springs KS | butterfieldtrailmuseum.org | Site down |
| Norwalk, Galion, Fostoria (Kaubisch), Wellsville, Bristol, Steubenville libraries OH | each library's own site | Connection reset from the shell, or hours drawn by script |
| Explore-It-Torium, Marion OH | exploreittorium.org | No connection |
| John McIntire Library, Zanesville OH | muskingumlibrary.org | Hours drawn by script; a news headline (not read) speaks of a $9M renovation, so the building may be partly shut |
| Berkley Public Library MA | townofberkleyma.gov/library | No library hours on the town page; the town has a library building committee |
| Ayer (Delavan), Flagg Township (Rochelle), Plano, Mount Carroll, Pana, Sheffield, Macomb, Marseilles libraries IL | guessed or found library domains | 403, reset or not resolving; several are probably the right sites and may read from a computer with an ordinary connection |
| Fire Barn No. 5, Elgin IL | elginfiremuseum.weebly.com | **That address (the one Wikipedia links) is now a spam games page**: do not use it as a source |

Not looked up: the 25 New York places still waiting are almost all post offices; the USPS location pages (tools.usps.com/locations/details/…) serve only a template from the shell and the web fetch tool (a Washington DC address), so their hours cannot be read from here. The Trumbull County Law Library, Warren OH: no page of its own found, left waiting.

No church was found closed or sold.

## Leads
| Place | Town | What | Source |
|---|---|---|---|

## Tips
- USPS post office pages do not render without a browser; the New York post offices need another way (or `?`).
- Many small Ohio and Illinois library sites (`*.lib.oh.us`, `*.sb10.oplin.org`, `*.lib.il.us`) reset the shell's connection; the web fetch tool only opens addresses that came up in a search.
- Kansas county government pages (cloudcountyks.org) carry museum hours where the museum has no site.

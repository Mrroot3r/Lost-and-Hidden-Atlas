# hours_wdft: hours for the last three churches waiting, then Kansas and Missouri museums and libraries
state: Kansas
region: ks
date: 2026-11-29
places: 0
file: hours_wdft.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only three places of worship were still waiting anywhere (two in Arkansas, one in Labrador), so they were done first; then museums, libraries and other open places in Kansas (the state with the most waiting) and Missouri. 22 places are recorded: 11 with hours or a plain statement of how to get in, from the page of whoever runs them, each with its address or town checked against the place; 11 are `?`.

Hours recorded:
- Arkansas: Saint Anthony's Catholic Church, Ratcliff (Diocese of Little Rock parish page, 470 N. Wilson Ave: Mass Sunday 9, Thursday 6).
- Kansas: Kingman Carnegie Library (kingman.scklslibrary.info, 455 N Main); Downs Carnegie Library (downs.mykansaslibrary.org, 504 Morgan Ave); Paola Free Library (city of Paola page, 101 E Peoria); Dietrich Cabin, Ottawa (Franklin County Historical Society, olddepotmuseum.org: summer Fridays, and the page gives two closing times, both written down); Foster House, Gardner (Gardner Historical Museum's about page: the hours do not say whether they are for this house or the Bray House, and the entry says so); Union Pacific Depot, Lawrence (city page: no public hours, rented for events; no longer reads as a visitor centre, so the place's access note may want a places session); Mueller-Schmidt House, Dodge City (Ford County Historical Society: tours and events only).
- Missouri: Belger Arts Center (belgerarts.org, 2100 Walnut: by appointment); Armour Theatre / Screenland Armour, North Kansas City (screenland.com/about, 408 Armour Rd).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times
| Place | Page tried | What happened |
|---|---|---|
| Union Church and School, Paris AR | (searches; Wikipedia only) | No page of whoever owns it found |
| Moravian Church, Nain NL | historicplaces.ca | No congregation page found |
| Big Well, Greensburg KS | bigwell.org | Drawn by script, empty to the tool; the web fetch tool refused it |
| Old Cowtown (Munger House), Wichita KS | oldcowtown.org | HTTP 403 |
| Shawnee Town 1929 KS | cityofshawnee.org/167/Shawnee-Town-1929 | City page has no hours; the museum's own hours page (shawneetown.hosted.civiclive.com) answers 404 |
| Columbus Carnegie Library KS | columbus.mykansaslibrary.org | No hours on the pages read; a "New Hours" post (?p=710) was not opened |
| Yates Center Carnegie Library KS | yatescenter.mykansaslibrary.org | Site holds only 2016–17 notices |
| Fort Scott Carnegie Library KS | fortscott.mykansaslibrary.org | Hours page not reached; the shell could not connect |
| Goodland Carnegie Arts Center KS | goodlandarts.org/?p=38 | History only, no hours |
| Lyndon Carnegie Library KS | lyndonks.gov | City office hours only |
| Mutual Musicians' Foundation, Kansas City MO | mutualmusiciansfoundation.org | Drawn by script; web fetch not answered |
| Nevada Carnegie Library (Tourism Center) MO | nevadamo.gov/187/About-Us | City hall page at another address; not used |

Looked for but left waiting (no page of their own found to try, so a later session may do better): Peabody and Osborne Carnegie libraries, Dodge City Carnegie Center for the Arts, Old Logan County Courthouse museum, Abbott's Hall (De Soto), Old Jefferson Town, Central Police Station (National Military Heritage Museum, St. Joseph), Pleasant Hill and Belton historical museums, Albany and Fayette Carnegie libraries, Dillingham-Lewis Museum.

Closed or sold: none found.

## Leads
None.

## Tips for the next session
- No church waits anywhere now except those recorded `?`; the hours job is on museums, libraries and other open places.
- Many small Kansas libraries have a site at <town>.mykansaslibrary.org (Downs worked), but the shell's network often cannot reach it, and the web fetch tool refuses an address that did not come from a search result. Search for the library's name with "mykansaslibrary" to get the address from a result first.

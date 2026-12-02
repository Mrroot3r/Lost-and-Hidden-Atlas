# hours_qckb: the last three waiting churches, and a first look at the other places that take visitors
state: several (North Carolina, Alabama, Louisiana, Indiana, Arizona, Missouri, Newfoundland and Labrador, Idaho, Tennessee)
region: several
date: 2026-12-02
places: 0
file: hours_qckb.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only three churches were still waiting anywhere (Uchee Methodist, Alabama; Ebenezer Methodist, Bells NC; Pittsboro Presbyterian, NC); all three were looked up. Then nine other places from `tools/hours.py list` (no --kind). Twelve recorded: two with times, ten `?`.

Hours recorded (address or town on each page checked against the place):
- Pittsboro Presbyterian Church: its own site, pittsboropres.org (95 East Street on the page). Sunday worship 11 a.m. Open.
- Macon County Courthouse, Tuskegee: the Circuit Clerk's site, macon.alacourt.gov (courthouse, 101 Rosa Parks Plaza). Office hours 8 a.m. to 4:30 p.m.; the page gives no days. Open.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Ebenezer Methodist, Bells NC | umc.org find-a-church id 33530 | That is Ebenezer UMC in Vale NC, another church; no page of the Bells congregation found |
| Uchee Methodist, Hatchechubbee AL | searches only | Only directories; no congregation page |
| Shreveport Municipal Memorial Auditorium | shreveportmunicipalauditorium.com | 403 to the shell; the web fetch tool would only open it from a search result, and no search gave it |
| Woody's Library Restaurant (old Carmel Carnegie Library) | woodyslibraryrestaurant.com | Would not connect; searches gave directories only |
| Crown King Saloon | crownkingsaloon.com | Connection reset; searches gave directories only |
| Doc's Caboose (Peppard Seed building), KC | docscaboose.com | Would not connect |
| Anna Templeton Centre, St. John's | annatempletoncentre.com | Page drawn by script; nothing read |
| Avery Depot, Idaho | searches only | Nothing of its own found |
| Wigwam Motel, Holbrook | searches only | Only booking sites |
| The Arcade, Nashville | searches only | No page for the building as a whole |

No church was found to be closed or sold.

## Tips for the next session
- No church waits anywhere now. Of the 86 or so other places still waiting, nearly all are working hotels, shops, bars and restaurants in old buildings, not museums or house museums. Hotel sites (Read House, Algonquin, Davenport, Park Place were tried) give check-in times, not visiting hours, and many refuse the shell. The owner may want to decide whether hotels should wait for the hours job at all (they keep `tools/waiting.py check hours` above its threshold).
- The web fetch tool opens only addresses that came from a search result in the session; a guessed address is refused.

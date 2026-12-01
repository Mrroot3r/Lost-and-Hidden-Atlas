# hours_ahwv: hours for 15 places (the last 4 churches waiting, then museums, libraries and courthouses)
state: several (Maine, Nebraska, Alabama, Tennessee, Alberta, Mississippi, Hawaii, Minnesota, Ontario)
region: several
date: 2026-12-01
places: 0
file: hours_ahwv.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only four places of worship still waiting anywhere, all in Maine; those were done first, then places from `tools/hours.py list` without `--kind`. Fifteen were looked up: four got times from the page of whoever runs them, read in the session, with the address on the page checked against the place; eleven are recorded `?`.

Hours recorded:
- Christ Episcopal Church, Gardiner: its own site (2 Dresden Avenue on the page; the place note says 1 Dresden Avenue, same church on the common). Sunday Holy Communion 7:30 and 10. Open.
- Clay Center Carnegie Library: the City of Clay Center's library page (117 W. Edgar St.). Open.
- Sumter County Courthouse, Livingston AL: the 17th Judicial Circuit's Sumter County page (115 Franklin St., "Sumter County Courthouse"). Court office hours. Open.
- Douglas County Courthouse, Omaha: the Nebraska Judicial Branch's Douglas County Court page (1701 Farnam Street, the courthouse block). Court office hours; read through the web fetch tool, whose summary called 1701 Farnam the Hall of Justice, so a person may want to confirm the offices are in the 1912 building. Open.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Readfield Union Meeting House | unionmeetinghouse.org (/events, /about) | Own site lists dated concerts and events only; "open to concerts, talks and visitors", no regular hours |
| Pond Meeting House, China ME | neym.org weekly-worship list; friendscamp.org | NEYM lists China Monthly Meeting in South China (2nd Sunday 3 p.m.) but not which building; South China Meeting House is a different listed building, so not used |
| Oak Grove Chapel, Vassalboro | townline.org (502); fgcquaker.org | Vassalboro Friends meet at 48 South Stanley Hill Road, not this chapel; no page of its own found |
| O'Neill Carnegie Library NE | libraries.ne.gov/oneill | Shell refused (connection reset); read through the web fetch tool: address, no hours |
| Ponca Carnegie Library NE | libraries.ne.gov/ponca/about-us | Same: address, no hours |
| Empress Theatre, Fort Macleod | macleodempress.com; fortmacleod.com tourism page | No box office or tour hours on either |
| Carnegie-Vincent Library, LMU | library.lmunet.edu/library/hours | Hours are drawn by script; the page text has none |
| Waverley, West Point MS | searches only | No site of its own found; only directories and the American Battlefield Trust page |
| R. W. Meyer Sugar Mill (Molokai Museum) | nps.gov/kala nearby attractions | NPS gives the museum's post-office box only; no museum site found |
| Crookston Carnegie Library (Polk County Historical Society archives) | mnhistoricnw.org | No society site found; only directories |
| Victoria Hall, Cobourg | heritagetrust.on.ca; cobourg.ca (404) | No hours on the trust page; the town's arts page has moved |

No church was found closed or sold.

## Leads
| Place | Town | What is missing | Source tried |
|---|---|---|---|

## Tips
- Only four places of worship were waiting when this session began (all in Maine, now done). The rest of the "others" list is mostly what earlier sessions could not find: working hotels, shops in private buildings, haunted houses. Libraries and courthouses with a county or court page are the best yield left.
- libraries.ne.gov resets connections from the shell; the web fetch tool opens it, but these library pages give an address and no hours.
- Garland County Courthouse (Hot Springs): garlandcounty.org opens (501 Ouachita Avenue) but its front page gives no office hours; another page of the site may. Not recorded.

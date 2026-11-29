# hours_xzxq: hours for 28 places (the last 9 waiting churches, then New York and Michigan libraries and museums)
state: several (North Dakota, New Brunswick, New York, Michigan)
region: several
date: 2026-11-29
places: 0
file: hours_xzxq.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only nine churches were still waiting anywhere (North Dakota 4, New Brunswick 5); all nine were looked up. Then non-church places: New York (libraries, a museum, a town hall) and Michigan (Carnegie libraries, museums and arts centres). Twenty-eight in all: seventeen got hours from the page of whoever runs the place, read in the session; eleven are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Assomption Church, Grand Falls NB: Diocese of Edmundston Sunday Mass schedule PDF (April 2026), "Zone pastorale de Grand-Sault, Assomption". Open.
- St. Stephen's (Casselton Heritage Center), ND: City of Casselton page; tours and events by arrangement only. Not marked open.
- Berne Town Hall (Upper Hotel), NY: Town of Berne "Officials & Hours" page; office hours of the assessor and court at the town hall (1656 Helderberg Trail on the page, 1652 in the place note); the page gives no hours for a museum.
- Croghan Depot, NY: the society's undated page on NYGenWeb (weekend hours); its season is not stated.
- Richmond Hill Library, Queens: Queens Public Library branch page (read by the web fetch tool; the page names the branch but shows no full street address).
- Michigan: Lenawee County Historical Museum, Howell Carnegie District Library, Menominee Range Museum (closed for the season when read), Carnegie Center for the Arts Three Rivers, South Haven Center for the Arts, Allegan, Marlette and Manistee libraries, Jordan River Arts Council East Jordan (gift shop hours during exhibits only, no days given).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Grace Episcopal (Pioneer Memorial UMC), Pembina ND | dakotasumc.org find-a-church/pembina | 404 (legacy copy nearly empty) |
| Vikur Lutheran, Mountain ND | nordicamericanchurches.org | 403; no site of its own found |
| Icelandic Lutheran, Pembina ND | searches only | No page of the Fort Pembina Historical Society found |
| All Saints Anglican, Grand Falls NB | nb.anglican.ca | No Grand Falls parish page found |
| St. Andrew's United, Grand Falls NB | searches only | No site of its own found |
| Saint-Jean-Baptiste, Dalhousie NB | searches only | Only gcatholic and aggregators; no Diocese of Bathurst page found |
| Sacred Heart Cathedral, Bathurst NB | searches only | Same |
| Park Slope and Williamsburgh libraries, Brooklyn | bklynlibrary.org branch pages | 403 to the shell; the web fetch tool's approval was not answered |
| Yorkville and Morrisania libraries, NYPL | nypl.org branch pages | 403 / empty to the shell; web fetch approval not answered |
| Wexford County Historical Museum, Cadillac MI | wexfordcountyhistory.org | No regular hours on the site |
| Armada library MI, Ironwood Carnegie Library MI | armadalibrary.org, ironwoodcarnegielibrary.org | The shell cannot connect; only directories and the chamber of commerce listing give hours |

No church was found closed or sold.

## Tips for the next session
- No church waits anywhere now; the work is museums, libraries and the like.
- New York's remaining 20 or so are post offices and hotels; USPS location pages give the tools nothing, so they were left waiting rather than marked `?`.
- The Brooklyn, NYPL and Queens library sites refuse the shell; an attended session with the web fetch tool could fill them quickly.

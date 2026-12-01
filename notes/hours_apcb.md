# hours_apcb: hours for 22 places (the last 5 churches waiting, then museums, libraries and theatres)
state: several (Nova Scotia, West Virginia, Nebraska, North Dakota, Illinois, Massachusetts, Utah, Texas, Maryland, Iowa, Oregon, Arizona, New Brunswick, Virginia)
region: several
date: 2026-11-30
places: 0
file: hours_apcb.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only five places of worship waiting anywhere (three in Nova Scotia, two in West Virginia; New York had none). All five were looked up and recorded `?`. With no church left, the rest came from the open-to-visitors list: museums, libraries still in their old buildings, and theatres. 17 got hours from the page of whoever runs them, read in the session; 5 are `?`. After this batch no place of worship waits anywhere.

Hours recorded (address or town on each page checked against the place):
- Ottawa House, Parrsboro: the museum's own home page (1155 Whitehall Road): seasonal, June to early October.
- Chadron Carnegie Library: City of Chadron FAQ page (library hours).
- Grafton Carnegie Library (Carnegie Regional Library): its own contact page. The page gives 630 Griggs Avenue while the place says 49 West 7th Street; the library's history page says the 1904 Carnegie building was added onto in 1970 and is still the library, so both addresses are taken to be the same corner building. Worth a look.
- Freeport Carnegie Library, now City Hall: City of Freeport directory page (314 W. Stephenson, M-F 8-5).
- Quincy Market: Faneuil Hall Marketplace's own home page (marketplace hours; single restaurants may differ).
- Birchtown School: Black Loyalist Heritage Centre visit page; the Old School House is part of that site. Hours shown were weekdays only (may be winter hours).
- Bassett Hall, Williamsburg: Colonial Williamsburg's location page shows "Closed currently", every day closed (read with the web fetch tool; page.py got 403). Not given a reason.
- Navajo County Courthouse, Holbrook: City of Holbrook page about the museum (100 E. Arizona St., Mon-Sat 9-5, free).
- L. P. Fisher Public Library, Woodstock NB: New Brunswick Public Libraries page for the branch (679 Main St.).
- Hotel Utah (Joseph Smith Memorial Building): the Church's own page for the building (15 E South Temple).
- Grand 1894 Opera House, Hippodrome (Baltimore), Lyric Baltimore, Five Flags Theater, Arlene Schnitzer Concert Hall, Orpheum (Boston), Cutler Majestic: each venue's or operator's own page; recorded as "opens for performances" with box-office hours. For the Schnitzer the box office is in Hatfield Hall next door, and for the Cutler Majestic it is at the Paramount Center; the row says so.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Holy Rosary, Ballantynes Cove NS | Diocese of Antigonish, St. George Parish page | Parish lists Ballantyne's Cove but gives only a Saturday 4 p.m. Mass at Georgeville; no Holy Rosary service found |
| Argyle Historic Church, NS | historicplaces.ca; searches | Only the Register ("tours in summer") and a tourism listing; no page of the Women's Institute |
| St. Denis Church, Minudie NS | historicplaces.ca; searches | No page of whoever runs it found |
| Sam Black Church, Smoot WV | umc.org find-a-church (id 10010) | 403 to page.py; web fetch got a generic notice naming no church |
| Mount Zion Baptist, Martinsburg WV | searches | No page of its own found; only Wikipedia and namesakes |

Also tried and left unrecorded (still waiting): Beaufort Carnegie Library (the visitors bureau's visitor centre is in the Arsenal at 713 Craven, not the Carnegie building at 701), Falls of Schuylkill Library (freelibrary.org 403, web fetch timed out), Clay Center and Arcadia libraries (libraries.ne.gov resets the connection from here), Polk County Historical Society (its page gives the museum on US 2, not the Carnegie archives), Mapleton library (city page 404), Beaver Old Courthouse (DUP directory page 404), Stone Mill Middlebury (403), PPAC and Altria Theater (406), USPS location pages (served a template with placeholder addresses, not usable).

## Tips for the next session
- No church waits now; the open-to-visitors list is mostly hotels, shops and theatres. Theatres go quickly: the venue's "box office" or "plan your visit" page nearly always gives box-office hours and when doors open.
- libraries.ne.gov, freelibrary.org, colonialwilliamsburg.org and stonemillvt.com refuse the shell; the web fetch tool took five minutes and timed out on two of four pages, so it is not worth much in an unattended run.
- tools.usps.com location pages read as a template (Washington DC address, sample hours); do not take hours from them.
- dakotaathome.sd.gov lists South Dakota town libraries with hours, but it is a state directory, not the library's own page.

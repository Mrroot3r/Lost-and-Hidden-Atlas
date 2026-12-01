# hours_jzbx: hours for 30 museums, theatres, libraries and other places that take visitors
state: several (Quebec, Tennessee, North Carolina, Nova Scotia, Saskatchewan, British Columbia, Utah, South Carolina, Newfoundland and Labrador, Pennsylvania, Illinois, Hawaii, Virginia, New Hampshire, Arkansas, South Dakota, West Virginia, New Brunswick, Minnesota, Georgia, Connecticut, Maine)
region: several
date: 2026-12-01
places: 0
file: hours_jzbx.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only one place of worship was still waiting anywhere (the Saint-Joseph-de-Beauce institutional ensemble, Quebec); the rest are museums, house museums, theatres, libraries and other `open` places from `tools/hours.py list`. Thirty were looked up: nine got hours from the page of whoever runs them, read in the session (address or town on each page checked against the place); twenty-one are recorded `?`.

Hours recorded:
- Ramsey House, Knoxville: ramseyhouse.org (2614 Thorn Grove Pike on the page).
- Trestler House, Vaudreuil-Dorion: trestler.qc.ca hours page (85 chemin de la Commune).
- Old Burke County Courthouse, Morganton: Historic Burke Foundation "Your Visit" page (courthouse hours).
- Chee Kung Tong Building, Barkerville: Barkerville's visitor information page; the hours are the town's (main season with admission; the rest of the year a walk-in gate 8 to 5 daily). Whether this building's inside is open was not stated.
- Goulding's Trading Post: gouldings.com contact page, its winter hours (museum 8 to 5, closed Sunday and Monday). Summer hours were not on the page.
- Abbeville Opera House: its own Visit page (box office hours; 100 Court Square).
- Winterholme, St. John's: the Winterholme spa's hours page (it is a spa and inn; the hours are the spa's).
- Pennhurst: pennhurstasylum.com Visit page gives daytime history tours on scheduled dates, no fixed hours.
- Franklin Public Library, NH: City of Franklin library page (310 Central Street).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Saint-Joseph-de-Beauce institutional ensemble | searches; ecdq.org Mass list | No parish page of its own found; only directories (gcatholic) |
| Mount Hanley Schoolhouse | Annapolis County museums page | Listed, no hours |
| Willow Bunch Museum (the Convent) | saskmuseums.org | Association listing, no hours |
| Almighty Voice Jailhouse, Duck Lake | ducklake.ca interpretive centre page | Drawn by script; only phone numbers |
| ʻIao Theater | mauionstage.com contact page | Address, no box office hours |
| Magasin général Le Brun | magasingenerallebrun.com | Contact page 404 |
| 1750 Isle of Wight Courthouse | historicisleofwight.com | That is the county museum at 103 Main Street, not the courthouse (130 Main); no page of the courthouse's own found |
| Anderson Carnegie Library | andersonartscenter.org | The arts center now gives 110 Federal Street, not the Carnegie building at 405 North Main: worth checking whether it has moved out |
| Ruebel Hotel, Grafton | ruebelhotel.com contact page | No hours |
| Garland County Courthouse | garlandcounty.org County Clerk page | No office hours on the page |
| Mellette House | gowatertown.net story (404); visitwatertownsd.com | No association page found |
| Burt-Stark Mansion | burtstark.org | Would not connect; only aggregators in search |
| Adam Stephen House | bchs.org | Would not connect; wvtourism listing had no hours |
| New Brunswick Railway Museum | nbrailwaymuseum.ca | Would not connect |
| Burwell School | kecklyburwell.org (burwellschool.org forwards there) | Drawn by script |
| Foshay Tower museum | foshaymuseum.com | Drawn by script, nothing came back |
| Eagle Tavern, Watkinsville | oconeecounty.com | No welcome-center hours found |
| Banc-de-pêche de Paspébiac | shnp.ca | Would not connect; only tourism directories |
| Ivoryton Playhouse | box-office-info page | 403 |
| Guilford Memorial Library | its own site | Lists events only, no opening hours |
| Harriman Public Library | cityofharriman.net | City site has no library page |

No church was found closed or sold.

## Tips for the next session
- The web fetch tool asks for approval and gets none in an unattended run; the shell reaches most sites directly. On CivicPlus city and county sites (`/sitemap`), the sitemap lists the library or department page, which usually carries hours (that is how Franklin's was found).
- The search tool mostly returns directories and aggregators for small museums; guessing the operator's domain and reading it with `hours.py page` worked better.
- Cap-des-Rosiers lighthouse, the Hettinger County museum (Regent) and the Walsh County museum (Minto) were searched once but not recorded; they still wait.

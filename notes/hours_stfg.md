# hours_stfg: hours for 24 museums, libraries and one church in fifteen states
state: several (Nevada, Illinois, Wyoming, South Carolina, Arizona, Alabama, Montana, Minnesota, Colorado, South Dakota, Wisconsin, Oregon, Washington, Georgia, Ohio)
region: several
date: 2026-11-30
places: 0
file: hours_stfg.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only one church was still waiting anywhere (Bethel AME, Reno); after it the session took museums, house museums and libraries still in use from several states. Twenty-four were looked up: twenty-two got hours from the page of whoever runs them, read in the session, with the street address or town on the page checked against the place; two are recorded `?`.

Hours recorded:
- Yellowstone: Norris Geyser Basin Museum, Fishing Bridge Museum, Madison Museum: the Park Service's "Operating Dates" page shows them closed for winter 2026-27, with summer 2027 dates "TBD". Recorded as summer only; the next hours session can fill in the dates once the Park Service sets them. Fort Yellowstone: the Albright Visitor Center (start of the walking tour) is open year-round on the same page.
- Libraries read from their systems' pages: Belleville IL (city site, 121 E. Washington), St. Johns (Multnomah County Library), Hoquiam and Centralia (Timberland Regional Library), Savannah's Bull Street and East Henry Street Carnegie libraries (Live Oak Public Libraries; times read from the LibCal hours feed the location pages show, for the week of November 30), Youngstown Main (the location page's own opening-hours data).
- Museums from their own sites: History Museum of Mobile (111 South Royal Street on the page), Rosson House (Heritage Square tour times), Hopsewee, Western Heritage Center Billings (2822 Montana Avenue), Leadville Heritage Museum (summer only; the page gives a 2026 opening date and no closing date), Camden Archives and Museum (1314 Broad Street on the page; another line gives 1000 Lyttleton Street, likely a mailing address), Two Harbors Light Station (Lake County Historical Society: closed for the season, opens spring 2027), Badger Hole (Custer State Park, Game Fish and Parks page), Black River Falls Carnegie museum (Jackson County Historical Society, 321 Main Street), Carnegie Art Center Mankato (120 South Broad Street).
- Bonelli House, Kingman: from explorekingman.com, the Kingman visitor bureau's page, not a museum site of its own. A person may want to confirm it counts as the owner's page (the City of Kingman owns the house).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Bethel AME Church, Reno | renohistorical.org; two searches | No page of the congregation's own found; bethel1.org is a Baltimore church of the same name |
| Vienna Public Library, Vienna IL | viennapubliclibrary.org | Page drawn by script; its "About" text (founded 1954 by a woman's club) did not clearly match the Carnegie building, so not used |

No church was found closed or sold.

## Tips for the next session
- Many small-town library and museum sites refuse the shell's connection (connection reset); WordPress sites drawn by script often give their pages through `/wp-json/wp/v2/pages`. LibCal sites give hours as JSON at `libcal.<domain>/api_hours_grid.php?iid=0&format=json&weeks=1`.
- Check the town on every page: norwalklibrary.org is Norwalk, Iowa, not Ohio; carnegieartscenter.com is Alliance, Nebraska, not Dodge City; ayerlibrary.org is Ayer, Massachusetts, not Delavan.
- Illinois's small Carnegie libraries mostly have no site the web search finds; Ohio's own sites (Steubenville, Bristol, Wellsville, Galion, Fostoria) refuse the shell and need the web fetch tool.
- Library system pages that draw hours by script and gave none: Lake Agassiz Regional Library (Detroit Lakes), Muskingum County (Zanesville).

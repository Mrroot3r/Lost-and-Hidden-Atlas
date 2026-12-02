# hours_jmnn: hours for 31 places that take visitors (no churches were left waiting)
state: several (Missouri, Kansas, Texas, Michigan, Pennsylvania, Iowa, Arizona, Alaska, Montana, Oregon, Idaho, New York)
region: several
date: 2026-12-01
places: 0
file: hours_jmnn.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed no church waiting anywhere, so the session took the other places that take visitors (with no `--kind`). What is left waiting is mostly working hotels, restaurants, shops and post offices; the museums appear to be done. Thirty-one were looked up: ten got hours from the page of whoever runs them, read in the session; twenty-one are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Bella Patina (Kansas City Bolt, Nut and Screw building): its own site, 1320 W 12th St (the place note gives 1324; same building). First Friday weekends.
- The Adolphus, Dallas: its own historical-tours page (tours included for registered guests).
- Scranton Cultural Center: its own site, 420 N. Washington Ave. (box office hours; shows on their dates).
- Butler Area Public Library: its own site, 218 N. McKean St.
- Cobre Valley Center for the Arts (old Gila County Courthouse), Globe: its own site, 101 N Broad St.
- Chena Pump House, Fairbanks: its own dining page, 796 Chena Pump Rd.
- Last Chance Mining Museum, Juneau: the Gastineau Channel Historical Society's page: closed all of 2026, reopens mid-May 2027.
- Linn County Courthouse: the county's Clerk of Court page (read with the web fetch tool; the shell got 403).
- Dubuque County Courthouse: the County Recorder's page; the hours are that office's in the courthouse, not the whole building's.
- Riverfront Community Center (Old Union Depot), Leavenworth: the city's page, 123 S Esplanade (read with the web fetch tool). Only fitness and office hours are given.

## Not found (recorded `?`)
- Working hotels whose own pages give no hours (lobbies open to guests): Hilton President and Hotel Phillips and Muehlebach (Marriott) in Kansas City (403 to the shell), Driskill, Eldridge, Amway Grand (Pantlind), Hotel Manning, Hotel Julien, Timberline Lodge, Radisson Lackawanna Station (brand page only).
- Falls of Schuylkill Library, Philadelphia: the Free Library's page says the branch is **temporarily closed for an HVAC upgrade**, expected to reopen in January. Look again then.
- Nenana Depot: the Friends of the Tanana Valley Railroad page gives hours for the 2021 season only; not used.
- Capitol Theatre (Kahl Building), Davenport: First Fleet Concerts' page says the box office opens at door time on show days; no set days, so `?`.
- Washoe Theater, Anaconda: its own visit page gives no box-office hours (showtimes load by script).
- Portland Union Station: Amtrak's page has an empty Hours heading.
- Corry Library Bar and Grill (library16407.com, 203 Center St): no hours given; whether 203 Center St is the old library was not checked.
- Old Lake City Carnegie Library: carnegielibrariesiowa.org says it is in commercial use with no business named; probably should be `view`, not `open`.
- Benson Museum (San Pedro Valley Arts & Historical Society; its rootsweb site would not open), West Taghkanic Diner (wtdinenyorder.com would not open), The Depot, Leavenworth (only a Toast ordering page, no hours), Blue Fox Theatre (bluefoxtheatre.com is drawn by script).

## Leads
| Place | Town | What to check | Source |
|---|---|---|---|

## Tips
- Left waiting, not looked at or not settled: Harry Packer Mansion, Cottage Hotel (Seligman), Miles City and Havre Carnegie libraries (the H. Earl Clack Museum page is a different building), Avery Depot, Old DeWitt Carnegie Library (now "The Old Library" restaurant, no site of its own found), Intermountain Institute (Snake River Heritage Center, snakeriverheritagecenter.org, has an Hours section but the connection kept dropping), and the Troy, Whitehall and Gouverneur post offices (the USPS location pages do not render the right office for the web fetch tool or the shell).
- Much of what still waits is hotels and restaurants; hotel brand pages (Hilton, Marriott) refuse the shell.

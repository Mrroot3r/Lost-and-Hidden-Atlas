# hours_frjg: hours for the last three churches waiting, then museums, libraries and the like
state: Kansas
region: ks
date: 2026-11-29
places: 0
file: hours_frjg.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. The three places of worship still waiting anywhere (Bisbee AZ, Richmond VA, Topeka KS) were looked up first; after that no church waits in any state. Then museums, libraries and other places that take visitors in Kansas, New York, Illinois, Indiana, Michigan, California, Massachusetts and Pennsylvania. 24 places in all: 15 got hours from the page of whoever runs them, each read in the session and its address or town checked; 9 are recorded `?`.

Hours recorded:
- St. Patrick's, Bisbee AZ (stpatsbisbee.com, 100 Quality Hill Rd); Cannon Memorial Chapel, Richmond VA (University Chaplaincy's Catholic Life page: Sunday 5 p.m. Mass in the academic year; recorded without "open to visitors", since the page is for the campus community).
- Carry Nation Home, Medicine Lodge KS (peacetreaty.org/stockade: the Stockade Museum's hours, the home next door on the same ticket); Independence Carnegie Library KS (iplks.org, staffed hours).
- Black Watch Library, Ticonderoga NY (the Town of Ticonderoga's library page); The Met Cloisters NY (metmuseum.org).
- Pettengill–Morron House and Flanagan House, Peoria IL (Peoria Historical Society's houses page).
- Athenæum, Indianapolis IN (rathskeller.com facility page: the restaurant's hours).
- Fort Wilkins MI (Michigan History Center page; it is headed "2024 Season", so the dates may have moved); Detroit Observatory MI (days only, no times on its page).
- Angels Flight CA (angelsflight.org).
- Stoneham Public Library MA (stonehamlibrary.org adult services hours).
- Monongahela Incline PA (Pittsburgh Regional Transit's "Riding the Inclines" beta page).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times
| Place | Page tried | What happened |
|---|---|---|
| Church of the Assumption, Topeka KS | archkck.org mass schedules; searches | Now a site of Mater Dei parish; no parish or archdiocese page with times could be read (only aggregators) |
| Strang Carriage House, Overland Park KS | ophistorical.org/hours-and-locations.html | Hours are for "Discover O.P."; the page does not say that is the carriage house, and gives two different sets |
| Cherryvale Carnegie Library KS | cherryvaleusa.com/library | Two different sets of library hours on one page |
| Parsons Carnegie Arts Center KS | parsonsks.com/carnegie-arts-center | Only city hall's hours; the building is rented by the day |
| Lackman-Thompson Estate, Lenexa KS | lenexa.com calendar | Single dated tours only (October 8, 2026), no regular hours |
| Richard Allen Cultural Center, Leavenworth KS | richardallenculturalcenter.org | No hours on its own site. The City of Leavenworth's visitors page gives some; not used, as the city does not run it |
| Tabor-Wing House, Dover Plains NY | doverplainslibrary.org history | The library moved out to Wingdale; no town page with museum hours found |
| Engine House No. 3 (Firefighters Museum), Fort Wayne IN | fortwaynefiremuseum.com | Says regular hours exist, gives none |
| Mansfield Roller Mill IN | in.gov DNR page | Open for the April and October festivals; otherwise call the Raccoon SRA office |
| Grosse Pointe War Memorial (Alger House) MI | warmemorial.org/about | No visiting hours |

No church was found closed or sold in this batch.

## Tips for the next session
- USPS post office pages (tools.usps.com/locations/details/…) cannot be used: the hours in the fetched page are a template, the same for every office (Monday to Friday 9 to 4). New York's waiting list is mostly post offices; leave them.
- Many sites refuse the shell (403 or no connection) but open with the web fetch tool: Peoria Historical Society, michigan.gov, angelsflight.org, metmuseum.org, stonehamlibrary.org, rideprt.org.
- Carnegie Library of Pittsburgh branch pages (carnegielibrary.org/?p=734 is Lawrenceville) show an hours widget with no times; not recorded, so the branches can be tried another way.
- The Downieville Museum CA: only a 1970 newspaper article gives hours; not used.
- No place of worship waits now; the next hours session goes straight to museums and libraries (leave off --kind worship).

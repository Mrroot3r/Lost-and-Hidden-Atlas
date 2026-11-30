# hours_vaed: hours for 28 museums, libraries and theatres in sixteen states and provinces
state: several (Montana, New Jersey, Oklahoma, Manitoba, Saskatchewan, Maine, Florida, California, Ontario, British Columbia, Georgia, Arizona, Vermont, Pennsylvania, West Virginia, Iowa, Ohio, Kentucky, Wisconsin, Virginia, Washington, Mississippi, Nebraska)
region: several
date: 2026-11-30
places: 0
file: hours_vaed.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed one church waiting anywhere (Methodist-Episcopal Church of Marysville, Montana). Its own note says it is a private building, so it is recorded `?`. After that the session took museums, libraries, an arts centre and theatres from `tools/hours.py list` with no `--kind`. New York's remaining 25 are all post offices, hotels and a diner, so the session went to other states. Twenty-eight places were recorded: 24 have a row from the page of whoever runs them, read in this session (one of them says the building is not open to the public), and 4 are `?`.

The address or town on each page was checked against the place's own note. Theatres are given box-office hours and "opens for shows". Where a page gave two versions, both are kept: the Barre Opera House contact page and its FAQ disagree, and so do parts of the Tacoma City Theaters page for the Rialto. Fifteen places were read with tools/hours.py and tools/page.py. Six (Vancouver Carnegie, Louisville Palace, Pabst, Carpenter, Rialto Tacoma, and the Fort Atkinson press release) were read with the web fetch tool because page.py was refused.

## For a person to look at
- **lincoln-carnegie-library-ca**: the City of Lincoln's library page says the historic Carnegie Library "is not open to the public"; the library moved to 485 Twelve Bridges Drive in 2011. It is recorded without "open", but the place itself still says `acc='open'`. It should be changed to `view`, and its note fixed.
- **shawnee-carnegie-library-ok**: the only hours on the museum's own site (pcvm.org) are "sunrise to sunset" for the outdoor memorial. They are recorded as such, saying that the museum's own hours are not given.
- **kirbys-mill-medford**: the society's page lists only the 2026 open-house Sundays (October 4 and November 1, 1 to 4 p.m.), which have already passed. Re-read it in spring.
- **miami-railway-station-museum** and **ss-sicamous-penticton**: both pages give winter or closed-season notices. Re-read them in spring for summer hours.
- **pocahontas-county-opera-house-marlinton**: the page lists events only and no box office. The hours row describes the events.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Methodist-Episcopal Church, Marysville MT | NPS record only | A private building per its note; no page of an owner |
| Watson Bank of Commerce (museum), Watson SK | townofwatson.com/recreation-tourism/watson-museum/ | Says only "open for the 2024 season"; no days or times |
| Auburn, Natchez | historicauburn.org | Refused by the shell; the web fetch tool's approval went unanswered |
| Fort Atkinson, Fort Calhoun NE | outdoornebraska.gov park page (403) and the visitor-centre press release | The release gives one living-history weekend, no regular hours |

## Tried and left waiting (not recorded, so a later session can try again)
- Last Chance Mining Museum (Juneau), Southeastern Indiana Veterans Museum (Rising Sun), Grant County Museum (Milbank), Mellette House, Burt-Stark Mansion, NB Railway Museum (Hillsborough), Old Stone House (Pennsboro), Colorado State Hospital museum, Moulin Légaré, Kymulga Mill, Wendover Airfield, Darlington Carnegie library: searches found only directories, tourism listings or aggregators.
- Lafayette County (WI) depot museum page answered 403. It is a different building from the Darlington Carnegie library in any case.
- Old Burke County Courthouse: thehistorymuseumofburke.org is the History Museum at 201 West Meeting Street, not the courthouse. The Historic Burke Foundation has no page that was found.
- 1750 Isle of Wight Courthouse: smithfieldva.gov's museum page is the County Museum at 103 Main Street, not the courthouse at 130 Main.
- Small working Carnegie libraries (Harriman, Milo, Butler, Franklin NH, Guilford, Neillsville, Barron, Glenwood, Ortonville, Mapleton, Union Springs, Wyoming IL): their own sites were missing, 404 or refused. The Maine State Library directory lists hours but is a directory.

## Tips for the next session
- Theatres and performing-arts centres are the easiest wins: their own sites nearly always state box-office hours.
- The New York list left is post offices; USPS pages give the tools nothing, as earlier notes say.
- page.py reads some Wix/GoDaddy sites that hours.py page cannot (e.g. miamirailwaystationmuseum.com).

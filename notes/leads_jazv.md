# leads_jazv: Leads: Black Rock on the Great Salt Lake, Arlington stage station, Cuthbert chapel, Marquette Hall, Tacoma YMCA and four more
state: Indiana, Iowa, Louisiana, New York, Quebec, South Dakota, Utah, Washington, Wyoming
region: albco, ia, in, la, qc, sd, ut, wa, wy
date: 2026-12-09
places: 9
file: data_leads_jazv.py

## What this batch is
A scheduled leads run: 16 leads from `leadq.py next 16`. Outcomes: 9 added, 1 on the map already (Cleveland State Hospital, `cleveland-state-hospital-oh`), 4 gone (Wyoming State Tuberculosis Sanitarium at Basin; the Deseret Gymnasium in Salt Lake City, both buildings; the Industrial Exposition Building in Minneapolis, 1940; the Drexel Building at Fifth and Chestnut in Philadelphia, 1950s), 0 dropped, 1 nosource (Fall River City Hospital: no source says which building or where), 1 later (Site archéologique des Forges-Grondin: historicplaces.ca reset the connection and the web fetch tool asked for approval). None left untouched.

Added: Black Rock and the resort foundations on the Great Salt Lake (Utah SHPO copy of the 2021 nomination, KSL, Wikipedia); Arlington / Rock Creek stage station, Wyoming (Register form, Wyoming SHPO, SAH Archipedia); Chapelle des Cuthbert, Berthierville (Canadian Register, the chapel's own site for hours, SMQ); Marquette Hall, Loyola New Orleans (Loyola's history page, Buildings of the United States read with the web fetch tool, Wikipedia); the 1908–1910 YMCA at 714 Market Street, Tacoma (Register record, PCAD, City of Tacoma register); St. Vincent Villa, Fort Wayne (Register form, Wikipedia); the former Methodist Episcopal church, 36 Church Street, Coeymans (Coeymans Landing district form); Sioux City Fire Station Number 3 (Wikipedia, Register record); Farmers State Bank of Platte (Register record only, plus Commons photographs for the look).

Not checked: nothing on the ground; parking for every place; hours for the Firehouse Bar in Sioux City (`hours='?'`) and for Black Rock; present use of St. Vincent Villa after the 2019 sale and of the Platte bank (Commons captions say a coffee and wine shop, not used as a source); the Cuthbert pin was moved onto the only small building in the park, taken to be the chapel. Arlington's pin marks the community (`prec='area'`).

Hesitations: the Tacoma video said only "YMCA"; the 1908–1910 Market Street building (the lead's own guess) was added, and the 1891 YMCA in the Eldridge Hotel on St. Helens Avenue is a separate city landmark not added. The Loyola video said "Loyola College"; Marquette Hall was taken as the building meant. The Minneapolis video lead allowed a Saint Paul hall; none was identified and the lead closed as gone on the Minneapolis building. The Wyoming sanatorium closed as gone because no source shows the promised memorial garden exists; one that did would reopen it. Platte rests on the Register record alone and is marked `conf='mixed'`; Tacoma is `conf='mixed'` because the record names two architects and the city one. Commons dates its Marquette Hall construction photographs 1916–1918, against completion in 1910 in Wikipedia and Loyola's own page and a 1913 photograph in front of the hall; the picture was used, the dates were not.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Eldridge Hotel / Y.M.C.A. Building (1891) | 747–749 St. Helens Avenue, Tacoma, WA | City of Tacoma register: landmark 2007, built 1891, Frederick A. Sexton | A description and a pin |
| Holy Name of Jesus Church | 6367 St. Charles Avenue, New Orleans, LA | Buildings of the United States: designed by Rathbone DeBuys 1913, completed 1918, beside Marquette Hall | Its own entry with service times |

## Tips
- historicplaces.ca reset the connection to `page.py` for one place (id 15241) while another (id 9816) read fine minutes earlier; the web fetch tool asked for approval on it, so it is not usable unattended.
- The web fetch tool read archipediavm.upress.virginia.edu (Buildings of the United States) without approval when the address came from a web search result; the shell cannot connect to that site.
- `facts.py set` refuses a "how" of one word ("PCAD", "Wikipedia"): give the source and what it says.

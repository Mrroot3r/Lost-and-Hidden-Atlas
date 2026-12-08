# leads_zety: Leads: a 1762 mill, a Chesapeake light, Contention City and city landmarks
state: Arizona, California, Louisiana, Maryland, Mississippi, New York, Pennsylvania
region: alb, az, ca, la, md, ms, nyc, pane, paw
date: 2026-12-08
places: 9
file: data_leads_zety.py

## What this batch is
A scheduled leads run (job 3): sixteen leads from `leadq.py next 16`, all sixteen settled. Added 9; on the map 0; gone 3; dropped 1; nosource 2; later 1; not reached 0.
Added: Coffeetown Grist Mill (1762, Williams Township PA, view only, a private house), Pooles Island Light (granite tower on Aberdeen Proving Ground, seen only by boat from the bay when the proving ground's waters are open, per 33 CFR 334.140), Contention City (ghost mill town in BLM's San Pedro Riparian NCA), Heinz Hall (Loew's Penn Theatre, Pittsburgh), the Frederick Loeser & Co. annex at 25 Elm Place (Brooklyn), the Maison Blanche Building (now the Ritz-Carlton, New Orleans), the Fresno Republican Printery (the Historical Society's Archive on Kern), Montgomery Hall at Mississippi State (from the Starkville bundle lead) and the University at Albany Downtown Campus (the State College for Teachers).
Gone: the Roxy (Stanley) Theatre and the Strand in Atlantic City; the old Saint Joseph Hospital in Denver (CPR, 2015: being demolished). Dropped: Millwood, Hale County AL (private hunting land down a dirt road, form 89000314). Nosource: the "modern court building" in Zanesville (no building named) and Reid's General Store, NL (Heritage NL says deregistered, present state unknown). Later: Beatrice State Developmental Center (dhhs.ne.gov PDF, nlcblogs.nebraska.gov and memories.nebraska.gov would not open).
Sources: Wikipedia as raw text, Register records and forms (form.py), BLM pages, the CFR text at law.cornell.edu, Lighthousefriends, Cinema Treasures, Brownstoner (2012), Untapped Cities (2014), SAH Archipedia (web fetch), the Pittsburgh Symphony's history page, the Fresno Historical Society's pages and Historic Fresno, MSU's 2004 news release.
Not checked: anything on the ground; hours for Heinz Hall and the Ritz-Carlton (hours='?'); whether 25 Elm Place stands unchanged since 2012-14 (the aerial shows a building, and an April 2026 Crain's article pictures it); the Contention walls on the aerial (pin is Wikipedia's, area precision; no BLM trail to it is named); parking everywhere. Red brick left '?' for the Loeser annex, Maison Blanche, the Fresno printery and the Albany campus.
Where I hesitated: the Strand and Saint Joseph gone rows carry no lost year (sources give none for certain). Contention is added with conf mixed because no managing page names a way in, only that day use of the NCA is free. The Starkville lead named five listings; only Montgomery Hall was added (row below for the rest).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Starkville Register listings (rest) | Oktibbeha County, MS: Lampkin-Owens House (33.465556, -88.810556), Magruder-Newsom House, The Cedars (33.475278, -88.801111), Greensboro Street district | Listed on the Register (Wikipedia list); Montgomery Hall was added from this lead | No form read for these four |

## Tips
- leadq.py done --lost writes "Lost <year> <how>" at the head of the reason; give it only when the source states the year, or edit the lead file by hand afterwards.
- The Wikipedia pageimages API refused the shell after one request; photo_find.py waits properly, so use it for pictures.

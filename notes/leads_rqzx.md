# leads_rqzx: Leads: Hendrie Hall, the Sitka observatory house, the Oliver plow works stack
state: Alaska, Connecticut, Indiana
region: ak, ctsw, in
date: 2026-12-04
places: 3
file: data_leads_rqzx.py

## What this batch is
A leads-queue session (`tools/leadq.py next 12`). Of the twelve leads: 3 added, 3 on the map already, 0 gone, 0 dropped, 6 nosource, 0 later. Added: Hendrie Hall at Yale (New Haven Building Archive and Lost New England), the Coast and Geodetic Survey house at Sitka (Wikipedia, the Register record and form read with `form.py`, HMdb listing), and the Oliver Chilled Plow Works smokestack and powerhouse in South Bend (Discover Indiana History read with the web fetch tool after `page.py` got a 403; Building South Bend at Notre Dame). On the map already: Oxford House (oxford-house-grand-forks), the Austin State Hospital Old Main (austin-state-hospital-old-main; the lead only asked for a pin move, which was not done), and the Bovina Museum (inside bovina-center-hamlet; whether it has reopened was searched for and not found). Nosource: the old Ritz-Carlton in Philadelphia (stands, per SAH Archipedia, as the Avenue of the Arts Building, but no address or corner was found to pin it), the Christian Science church at Terre Haute, Purdue's old library (now inside Stewart Center), Deering High School (which building is meant cannot be told), the Fort Edward moat (the 1927 marker says nothing of what is visible) and the reader's red-brick house on Madison Avenue in Albany. Not checked: anything on the ground, parking, present use of the Sitka house, brick of Hendrie Hall and the Sitka house (left '?'). The Oliver stack's red brick is from a 2015 Commons photograph. The Oliver pin is on a dark building with a long shadow, taken to be the powerhouse and stack; not confirmed. Hesitated: the Sitka house is a modest frame cottage, added for its observatory history and Register listing; the Ritz-Carlton could become a place with one more source giving its address.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Former Ritz-Carlton Hotel (Avenue of the Arts Building) | Philadelphia, PA, South Broad and Walnut Streets | Horace Trumbauer, 1913, enlarged 1923 by Warren and Wetmore; base restored 2002 (SAH Archipedia PA-02-PH57) | Its address or corner, and its use since the University of the Arts closed in 2024 |

## Tips
- discoverindianahistory.org answers 403 to `page.py`; the web fetch tool read it.
- `photo_find.py` wrote its choices to a pics file with the workspace's own four letters (pics_qeye.py), not the batch's; that is expected.

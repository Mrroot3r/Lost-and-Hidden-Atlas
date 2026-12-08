# leads_pyxm: Leads settled: Elgin, Louisville, Davenport, Tacoma, Chilliwack
state: British Columbia, Illinois, Iowa, Kentucky, Washington
region: bc, ia, il, ky, wa
date: 2026-12-08
places: 5
file: data_leads_pyxm.py

## What this batch is
A scheduled leads session handed sixteen leads by `tools/leadq.py next 16`; all sixteen were settled. Added 5: the Leitner Building in Elgin (Historic Elgin's heritage-plaque page), the 1925-1927 Masonic Widows and Orphans Home campus in Louisville (Wikipedia, the Park Service record and nomination form via `form.py`, Masonic Homes Kentucky's history page), Madison Elementary School in Davenport (Wikipedia, SAH Archipedia through the web fetch tool, the Davenport library's 1940 photo post), First Church of Christ, Scientist in Tacoma (Wikipedia and PCAD, which disagree on the build dates and first service: both given, `conf='mixed'`), and the Yarrow section of the Old Yale Wagon Road in Chilliwack (Canadian Register and the City of Chilliwack's 2018 trail plan). On the map already, 4: Kitwanga Fort (gitwangak-battle-hill), Wo Hing Society Hall (Lahaina), St. Ann's Academy (Victoria) and Fort Schellbourne (schellbourne-nv). Gone, 3: Temple Bar Building in Fresno (Calisphere: demolished about 1962), the Lyric Theatre in New Orleans (A Closer Walk: torn down 1928), the Academy of Music in Baltimore (Wikipedia: demolished 1927). Dropped, 2: the Hancock and Oread residential districts in Lawrence (houses), De Lamar in Idaho (what is left stands on a working open-pit mine's private land; no public view stated). Nosource, 2: the unnamed "Lutheran" church in Kalamazoo, and Second Presbyterian at Garfield Square, Pottsville (only the Tiffany Census says the building is extant). Later: 0. Not reached: 0.
Not checked: anything on the ground; hours (the Tacoma church's service times, Old Yale Wagon Road rules); whether Madison is still a school (the district's site answered 403; a 2016 Commons photo shows the school sign); parking for the Old Yale Wagon Road (OpenStreetMap maps a small lot at the Vedder Mountain Road end that the aerial did not show plainly, so no parking point was given); red brick for the Louisville campus and the Tacoma church (left `?`). The Masonic campus pin is Wikipedia's point and marks the campus, not one hall. Build dates recorded in `built_agfq.py`, facts in `facts_mmyx.py`, pictures for Elgin, Davenport and Chilliwack in `pics_ytha.py`.

Hesitations: Madison Elementary (the video said only "the old Madison"; the 1939 school at Locust and Brady is the Madison the city's sources describe, and it was taken as the one meant); Old Yale Wagon Road (thin as a sight: a trail on the line of the 1860s road, kept because the city and the Canadian Register both name it as the one near-original stretch); Second Presbyterian, Pottsville (the building may well stand, but no source read gave its date, use or address beyond "W. Market Street").

## Leads
None new: every lead handed out was closed in tools/lead_pyxm.py (Second Presbyterian, Pottsville, as nosource, with what was read).

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `photo_find.py new` and `look` take several minutes without a Commons login (11 questions took 422 s); start them in the background from the first try, not after a two-minute cut-off.
- neworleanshistorical.org resets the shell's connection; the web fetch tool read it.

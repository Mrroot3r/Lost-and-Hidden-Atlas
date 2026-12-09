# leads_xmcw: Leads: two Northfield covered bridges, a Dubuque clock building, a Lexington bank block and a Pittsburgh school for the blind
state: Iowa, Kentucky, Pennsylvania, Vermont
region: ia, ky, paw, vtc
date: 2026-12-09
places: 5
file: data_leads_xmcw.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`, all sixteen settled. Outcomes (in `tools/lead_xmcw.py`):
4 added (5 places, because the Northfield lead named two bridges; the outcome row names only the first id,
`upper-cox-brook-covered-bridge`, and `slaughter-house-covered-bridge` came from the same lead), 1 on the map already,
4 gone, 7 nosource, 0 dropped, 0 later, none left untouched. Added: the Upper Cox Brook and Slaughter House covered
bridges at Northfield, Vermont (Wikipedia); the Town Clock Building, Dubuque (National Register record and the 2001
nomination, read with `form.py`); the Northern Bank Building, Lexington, Kentucky (the 1983 Downtown Commercial District
nomination, Wikipedia's list of its buildings, Lexington History Museum's WikiLex, The Kaintuckeean); the Western
Pennsylvania School for Blind Children, Pittsburgh (Wikipedia, the Father Pitt blog, a 2026 Commons photograph).
Sources were read with `wiki_raw.py`, `page.py`, `form.py`, and once the web fetch tool (Bhamwiki answered 403 to
`page.py`). Every pin was looked at on the aerial; the Slaughter House pin was moved 24 m onto the bridge. Not checked:
anything on the ground, parking, present use of the Dubuque and Lexington buildings, and interiors. Facts (material,
style, use) are in `tools/facts_wcws.py`; pictures in `tools/pics_dsty.py`.

Outcomes, lead by lead:
- added: Upper Cox Brook and Slaughter House covered bridges; Town Clock Building (Dubuque); Northern Bank Building
  (Lexington); Western Pennsylvania School for Blind Children.
- onmap: Rigolet HBC net loft (`hbc-net-loft-rigolet`).
- gone: White Temple First Baptist Church, Walla Walla (razed November 1986); St. Vincent's College, Los Angeles (both
  campuses torn down); Pennsylvania Institution for the Instruction of the Blind, Philadelphia (the 1836 building's site is
  the Franklin Institute); Trump Oil Refinery, Manitoba (site now farmland).
- nosource: Helena Business College (a school that rented rooms, no building of its own); Louisiana Bank and Trust
  Company (no building found); First National Bank of 1896, Austin, Texas (no building found; the 1896 hits are Austin,
  Minnesota); St. Vincent's Hospital, Birmingham, first building (dates found, survival not said); Old Quarries, Union
  Springs (no position or owner of the faces); Currytown Reformed Church (marker only); Site of Beekman Furnace (see below).

Where I hesitated:
- Beekman Furnace: the town marker and a 2007 Waymarking page say a 48-foot stack of 1873 remains on Furnace Road, but the
  leaf-off aerial at that spot shows only houses, yards and trees, and nothing says who owns it or whether it can be seen
  from the road. Closed as nosource rather than pinned on someone's yard; a session with the LiDAR sheet or a visit could
  reopen it as a new lead.
- Northern Bank Building: the Commons picture chosen ("Cheapside and Short Street, Lexington, KY 01") shows a red brick
  block with a rounded corner and no tower, which fits the nomination's stripped eastern section, but no caption names
  the building. Brick is left '?' for that reason. Entry is `conf='mixed'` because its present state rests on a 2013 blog
  and the 1983 form.
- Town Clock Building: the Wikipedia link was left off on purpose, because that article's picture is of the clock tower in
  the plaza, not this building; the chosen Commons picture is titled for the building and shows the red brick front.
- Upper Cox Brook bridge: its year, 1872, rests on Wikipedia's category "Bridges completed in 1872"; the article text gives
  no year.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done <key> added` takes one place id; a lead that becomes two places records only the first. Say so in the note.
- The Wikipedia article picked up for a building can be of something else (the Town Clock article shows the tower, not the
  building it stood on): leave the W() link off and choose a picture with `photo_find.py look`.
- `photo_find.py look` on two places took about four minutes without a Commons login; run it in the background.

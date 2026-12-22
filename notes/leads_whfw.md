# leads_whfw: Leads: Kaufmann's in Pittsburgh, a Hudson foundry and an Alberta ranch house
state: Alberta, New York, Pennsylvania
region: ab, hud, paw
date: 2026-12-22
places: 3
file: data_leads_whfw.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Of the 16 leads handed out: 3 added, 2 on the map already, 3 gone, 0 later, 7 nosource, 1 dropped; none left untouched.

Added: Kaufmann's department store and clock in Pittsburgh (Wikipedia's Kaufmann's article and its list of Pittsburgh History & Landmarks Foundation landmarks; the two disagree on the building's date, 1887 against 1898 and 1913, so conf='mixed' and both are given); the Railway Steel Spring Company foundry and sand house in Hudson, NY (the Register list line, New York State Parks' nomination announcement via NYSTIA and the review board's March 2026 minutes; the nomination itself was not found online, the owner was not checked, and the pin is area only because Commons photographs suggest the list coordinate may fall on the neighbouring Basilica Hudson); and the Drewry House near Cowley, Alberta (the Canadian Register page; private farm, the pin is area only, and whether the house can be seen from a public road was not checked). Brick: Kaufmann's 'no'/'maybe' from a 1984 Commons photograph showing a pale facing; the foundry 'yes'/'red' from its 2026 Commons photograph; Drewry 'no'/'none' from the Register's "sandstone". Facts recorded in facts_ndpd.py. No build dates recorded (the sources give only "constructed in" years). Smoke test run on the workspace build: passed.

Closed: Belton/Pleasant Hill hours lead (all three places are on the map; their hours are a matter for the hours job) onmap; Binghamton cigar factories onmap as the General Cigar / Ansco building (the only cigar-factory building found that still stands; other factory buildings not checked); Mount Pleasant School, Vancouver (demolished 1972, Kingsgate Mall on its site), Spotswood Hotel, Richmond (burned 1870) and Penn National Bank, Philadelphia (Furness, demolished 1974 for the reconstructed Graff House) gone; Chapman Farmhouse dropped as an ordinary farmhouse; nosource for the Galveston Marine Hospital, Fresno's First Methodist, Wichita's 1872 Catholic church, the Boston YWCA (which one not said), the Cotner College dormitory (Essex Hall, 1928, no address), Reading Furnace (private, no form text) and Lyon's Big Barn (no location).

Where I hesitated: Binghamton cigar factories as "onmap" (the lead is plural); Penn National Bank's demolition year rests on one blog (Philaphilia), backed by Philadelphia Architects and Buildings for the address; Chapman Farmhouse dropped rather than added as a view-only farmhouse.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Essex Hall, Cotner College | Bethany, Lincoln, NE | Lost Colleges: the only surviving campus building, a 1928 dormitory, now multi-family housing | Its address and a picture |

## Tips
- `form.py` has no record for Register listings of 2026 (100013005); NYSTIA reprints New York State Parks' nomination announcements in full and `page.py` reads it.

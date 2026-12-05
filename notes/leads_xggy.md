# leads_xggy: Leads: Fort Popham, the Lynch coal camp and the Sparks mansion
state: Kentucky, Maine, Nevada
region: ky, mec, nv
date: 2026-12-05
places: 3
file: data_leads_xggy.py

## What this batch is
A scheduled leads run: twelve leads from `tools/leadq.py next 12`, all settled (`tools/lead_xggy.py`). **Added 3, onmap 0, gone 3, dropped 1, nosource 3, later 2.**

- Added: **Fort Popham**, Phippsburg ME (Wikipedia, the Register record and form 69000012, the Maine state park page for hours and parking; Wikipedia says work began 1861, the state page 1862, so `conf='mixed'` and the start is recorded as `begun` 1861 with the other in the note); **Lynch coal camp and Portal 31**, KY (Wikipedia, the Register record of the Lynch Historic District 03000086, and the mine tour's own page for hours, prices and the restored lamphouse, bathhouse and depot; the district's buildings were not checked one by one); **Alamo Ranchhouse (Sparks Mansion)**, NV (Register record and form 79001466, a PBS "House With a History" episode page and the Western Nevada Historic Photo Collection: the house was moved in December 1978 to 20205 S. Virginia St. on US 395, where it stands as a private home). The Popham Colony site is mentioned in the fort's text only: it is mostly private land and nothing is said to be visible.
- Gone: the Crowell-Collier (Farm and Fireside) works in Springfield OH (WYSO 2015, demolition; a 2025 blog visit says the site is empty); the Stanley/Roxy Theatre on the Atlantic City Boardwalk (Cinema Treasures 11706: burned 1981 or 1982, demolished); Detroit's old Masonic Temple at Lafayette and First (Historic Detroit: demolished 1935–36).
- Dropped: the Trinity Wreck, NL, left out on purpose by its row (underwater, no visiting page).
- Nosource: the Temple Theater, Fort Wayne (only an old street photograph record names the Temple Vaudeville Theatre at Wayne and Calhoun); the Philadelphia "manual training school" (the city had several; the video does not say which); Peavine Ranch, Reno (Register record, Wikipedia stub and the HMdb marker text read; nothing says which buildings stand or who owns them).
- Later: Sixth Avenue Presbyterian Church, Birmingham (Bhamwiki answered 403, no other page found); Chattanooga Medicine Company warehouse (the Tennessee Encyclopedia answered 403, and the video's "medicine company" could be any of the company's buildings).

Not checked: brick for all three new places (`?`); the Alamo interior (private); Fort Popham's interior brickwork. Pins: Fort Popham moved 37 m from the state park coordinate (on the outer wall at the water) onto the fort; Portal 31 on the OpenStreetMap adit; the Alamo on the geocoded address, which falls on a house among trees on the aerial.

Hesitations: the Peavine Ranch might be addable by someone who finds the Register form or a page on the buildings; the aerial at the address shows a few small buildings among trees south of the old road. The Chattanooga lead may stay unidentifiable even once the encyclopedia opens.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fort Baldwin | Sabino Head, Phippsburg, ME | Wikipedia (Popham Colony article): Fort Baldwin State Historic Site lies just west of the Popham Colony site, part of which is in it | A page of its own, what stands, a pin |

## Tips
- Bhamwiki (bhamwiki.com) answers 403 to `page.py`, including `action=raw`; the Tennessee Encyclopedia does too.
- HMdb marker pages give a position in their "Location." line; `page.py -g` does not print it, but the kept copy in `research/pages/` has it.
